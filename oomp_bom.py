"""Retain a portable, reviewed subset of local OOMP records for assembly BOMs.

Refresh explicitly with --refresh --projects-root C:/gh. Normal documentation
builds use the checked-in snapshot and do not require the sibling catalogues.
"""
import argparse
from functools import lru_cache
import hashlib
import json
from pathlib import Path
import subprocess

import yaml

ROOT = Path(__file__).resolve().parent
SNAPSHOT = ROOT/'source_file/assembly_oomp.json'
SIZES = ('606','608','6704','6705','6709','6803','6804','6808','6810')
SCREWS = 'oomp_hardware_screw_version_5'
BOLTS = 'oomp_hardware_bolt_version_5'


def screw_id(length, style='countersunk', thread='m3'):
    return f'hardware_screw_{style}_hex_head_black_{thread}_diameter_{length:g}_mm_length'


def requirements():
    result = [(SCREWS, screw_id(n)) for n in (8,12)]
    result += [(SCREWS, screw_id(n, 'socket_cap')) for n in (10,25,30)]
    result += [(BOLTS, f'hardware_{kind}_{thread}') for kind in ('nut','washer') for thread in ('m3','m6')]
    result += [(BOLTS, 'hardware_set_screw_m6_45_mm_length')]
    result += [('oomp_mechanical_version_5', 'mechanical_coupler_flange_name_5_mm_bore')]
    return result


def repository_url(folder):
    remote = subprocess.check_output(['git','remote','get-url','origin'], cwd=folder, text=True).strip()
    if remote.startswith('git@github.com:'):
        remote = 'https://github.com/'+remote.split(':',1)[1]
    remote = remote.removesuffix('.git').rstrip('/')
    if not remote.startswith('https://github.com/'):
        raise ValueError(f'Expected a GitHub origin: {folder}')
    return remote


def refresh(projects_root):
    projects_root = Path(projects_root)
    previous = json.loads(SNAPSHOT.read_text(encoding='utf-8')) if SNAPSHOT.exists() else {}
    old = previous.get('records', {})
    selected = requirements()
    for size in SIZES:
        matches = list((projects_root/'oomp_bearing_version_5/parts').glob(f'*_{size}_size_*/working.yaml'))
        if len(matches) != 1:
            raise ValueError(f'Expected one bearing record for {size}, got {len(matches)}')
        selected.append(('oomp_bearing_version_5', matches[0].parent.name))
    records = {}
    for repo, identity in selected:
        path = projects_root/repo/'parts'/identity/'working.yaml'
        raw = path.read_bytes(); data = yaml.safe_load(raw)
        if data['id'] != identity:
            raise ValueError(f'OOMP identity mismatch: {path}')
        params = data.get('three_d_model_details', {}).get('parameters', {})
        # Retain nominal technical fields only, not supplier prices or prompts.
        dimensions = {k:v for k,v in params.items() if isinstance(v,(int,float,str)) and
                      (k.endswith('_mm') or k in ('specification','finish','thread_mode','head_style'))}
        dimensions.update(data.get('dimensions_mm', {}))
        if repo == 'oomp_mechanical_version_5':
            dimensions.update({k:data[k] for k in ('bore','diameter_baseplate','flange_thickness','count_screw_hole','diameter_screw_hole','distance_diagonal_screw_hole')})
        normalized = raw.replace(b'\r\n', b'\n')
        git_blob = hashlib.sha1(f'blob {len(normalized)}\0'.encode()+normalized).hexdigest()
        url = repository_url(projects_root/repo)+'/tree/main/parts/'+identity
        record = dict(id=identity, name=data.get('name_proper') or data.get('name') or identity,
                      display_name=data.get('label_drawer', {}).get('description') or data.get('name_proper') or identity,
                      alpha=data.get('md5_6_alpha',''), github=url, repository=repo,
                      source=f'{repo}/parts/{identity}/working.yaml', source_sha256=hashlib.sha256(raw).hexdigest(),
                      git_blob_sha=git_blob, dimensions=dimensions,
                      status='local_catalogue')
        if repo == 'oomp_bearing_version_5':
            if data.get('link_github') != url:
                raise ValueError(f'Bearing link differs from its repository origin: {identity}')
            record['bearing_size'] = str(data['size'])
        previous_record = old.get(identity, {})
        if previous_record.get('git_blob_sha') == git_blob and 'remote_check' in previous_record:
            record['remote_check'] = previous_record['remote_check']
        records[identity] = record
    evidence_path = ROOT/'source_file/assembly_oomp_remote_checks.json'
    evidence = json.loads(evidence_path.read_text(encoding='utf-8')) if evidence_path.exists() else {}
    for identity, check in evidence.items():
        if identity in records and check['sha'] == records[identity]['git_blob_sha']:
            records[identity]['remote_check'] = check
    # The two original 12 mm gears are retired from the active gear catalogue.
    # Their OOMP identities and technical values survive in the corner layouts.
    # Link that retained part page, never a geometrically different current gear.
    for size in ('6704','6810'):
        path = ROOT/'examples'/f'corner_{size}'/'layout.json'
        raw = path.read_bytes(); layout = json.loads(raw)
        identity = layout['gear_id']
        records[identity] = dict(id=identity, name=f"{layout['gear_teeth']}-tooth backed bevel gear, 12 mm depth",
            display_name=f"{layout['gear_teeth']}-tooth backed bevel gear, 12 mm depth", alpha='',
            github=repository_url(ROOT)+f'/tree/main/examples/corner_{size}', repository=ROOT.name,
            source=path.relative_to(ROOT).as_posix(), source_sha256=hashlib.sha256(raw).hexdigest(),
            dimensions={k:layout[k] for k in ('gear_teeth','gear_depth','gear_module','gear_face_width')}, status='retained_oomp_identity')
    SNAPSHOT.parent.mkdir(parents=True, exist_ok=True)
    SNAPSHOT.write_text(json.dumps(dict(schema=1, records=records), indent=2)+'\n', encoding='utf-8')
    load.cache_clear()
    print(f'Retained {len(records)} OOMP records: {SNAPSHOT}')


@lru_cache(maxsize=1)
def load():
    return json.loads(SNAPSHOT.read_text(encoding='utf-8'))['records']


def bearing(size):
    return next(r for r in load().values() if r.get('bearing_size') == str(size))


def specs(record):
    d = record['dimensions']; identity = record['id']
    if 'bearing_size' in record:
        return f"{d['bore']:g} × {d['outside']:g} × {d['width']:g} mm (ID × OD × width)"
    if identity.startswith('hardware_screw_'):
        return f"M{d['diameter_mm']:g} × {d['length_mm']:g} mm; {d['pitch_mm']:g} mm pitch; {d['hex_key_mm']:g} mm hex key; black finish"
    if identity.startswith('hardware_nut_'):
        return f"{d['across_flats_mm']:g} mm across flats × {d['height_mm']:g} mm thick; {d['pitch_mm']:g} mm pitch"
    if identity.startswith('hardware_washer_'):
        return f"{d['hole_diameter_mm']:g} × {d['outer_diameter_mm']:g} × {d['height_mm']:g} mm (ID × OD × thickness)"
    if identity.startswith('hardware_set_screw_'):
        return 'M6 × 45 mm; fully threaded hex-head screw (not a grub screw)'
    if identity.startswith('mechanical_coupler_'):
        return f"{d['bore']:g} mm bore; {d['diameter_baseplate']:g} mm flange; {d['flange_thickness']:g} mm flange thickness; four M3 holes on a {d['distance_diagonal_screw_hole']:g} mm bolt circle"
    return 'Retained backed-tooth companion; use the local corner example mesh, not a replacement from the newer gear family'


def enrich(rows, part):
    """Resolve only specified parts; do not guess motor models or screw lengths."""
    records = load()
    size = str(part['oobb_details']['bearing_size'])
    for row in rows:
        key = row['key']; identity = None
        row['diagram_label'] = row['part']
        if key == 'bearing':
            identity = bearing(size)['id']
        elif key.startswith('bearing_'):
            identity = bearing(key.removeprefix('bearing_'))['id']
        elif key.startswith('joining_') and key != 'joining_nuts':
            _, length, socket = key.split('_')
            identity = screw_id(int(length), 'socket_cap' if socket == 'True' else 'countersunk')
        elif key in ('joining_nuts','seam_nuts','hub_nuts','coupler_nuts'):
            identity = 'hardware_nut_m3'
        elif key.startswith('embedded_'):
            identity = 'hardware_nut_'+key.removeprefix('embedded_')
        elif key == 'extension_nuts':
            identity = 'hardware_nut_m6'
        elif key == 'seam':
            identity = screw_id(25, 'socket_cap')
        elif key == 'hub_screws':
            identity = screw_id(8 if part['oobb_details']['depth'] == 9 else 12)
        elif key == 'gear_screws':
            identity = screw_id(30, 'socket_cap') if size == '6704' else 'hardware_set_screw_m6_45_mm_length'
        elif key in ('gear_nuts','gear_washers'):
            identity = f"hardware_{'nut' if key == 'gear_nuts' else 'washer'}_{'m3' if size == '6704' else 'm6'}"
        elif key == 'coupler':
            identity = 'mechanical_coupler_flange_name_5_mm_bore'
        elif key == 'gear':
            identity = next(k for k in records if k.startswith('oobb_part_gear_') and f"_{30 if size == '6704' else 50}_teeth_" in k)
        if identity:
            r = records[identity]
            row.update(oomp_id=identity, oomp_name=r['name'], oomp_code=r['alpha'], github=r['github'],
                       catalogue_details=specs(r), source_status=r['status'])
            if row['kind'] != 'Print':
                row['part'] = r['display_name']
        elif row['kind'] == 'Print':
            # Both complementary pieces belong to the canonical holder record.
            row.update(oomp_id=part['id'], oomp_name=part.get('name_proper',part['id']),
                       oomp_code=part.get('md5_6_alpha',''),
                       github='https://github.com/oomlout/oomlout_oobb_part_holder_bearing_version_5/tree/main/parts/'+part['id'],
                       catalogue_details='Component of the linked holder print layout', source_status='local_project')
        else:
            row.update(oomp_id='', oomp_name='', oomp_code='', github='', catalogue_details='', source_status='application_specific')
    return rows


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--refresh', action='store_true', required=True)
    parser.add_argument('--projects-root', type=Path, default=ROOT.parent)
    args = parser.parse_args()
    refresh(args.projects_root)
