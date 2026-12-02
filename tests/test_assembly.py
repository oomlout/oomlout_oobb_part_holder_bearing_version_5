"""Check inventory exceptions and the inverse production-print transform."""
from collections import Counter
from itertools import combinations
from pathlib import Path

import numpy as np
import pytest
import trimesh

import assembly
import catalogue


ROOT = Path(__file__).resolve().parents[1]
PARTS = {p['id']: (s, p) for s, p in catalogue.records(ROOT)}


def record(suffix):
    return PARTS['oobb_part_holder_'+suffix]


def inventory(suffix):
    folder, part = record(suffix)
    manifest, objects = assembly.inventory(part, folder)
    return {r['key']: r for r in manifest['bom']}, objects, manifest


def test_6810_main_example_has_six_recessed_12_mm_joins():
    rows, objects, data = inventory('bearing_6810_bearing_size_7_width_5_height_15_depth')
    assert rows['frame']['quantity'] == rows['hub']['quantity'] == 2
    assert rows['bearing']['quantity'] == 1
    assert rows['joining_12_False']['quantity'] == rows['joining_nuts']['quantity'] == 6
    screws = [o['mesh'] for o in objects if o['role'] == 'screw']
    assert len(screws) == 6
    for mesh in screws:
        np.testing.assert_allclose(mesh.bounds[:, 2], [-6, 6], atol=1e-7)
    assert catalogue.config()['example_id'] == data['id']


@pytest.mark.parametrize('suffix', [
    'bearing_6810_bearing_size_7_width_5_height_15_depth',
    'bearing_6704_bearing_size_8_width_3_height_9_depth_double',
    'bearing_6705_bearing_size_3_width_3_height_12_depth_motor_servo_standard_01_horn_adapter_screws',
    'bearing_6709_bearing_size_5_width_5_height_12_depth_motor_building_block_large_01',
])
def test_inverse_transform_recovers_every_printed_triangle(suffix):
    folder, part = record(suffix)
    detail = part['oobb_details']
    original = trimesh.load_mesh(folder/'3dpr.stl')
    restored = assembly.restore_print_mesh(folder/'3dpr.stl', detail)
    assert sum(len(m.faces) for m, _, _ in restored) == len(original.faces)
    assert sum(m.volume for m, _, _ in restored) == pytest.approx(original.volume, rel=1e-8)
    combined = trimesh.util.concatenate([m for m, _, _ in restored])
    np.testing.assert_allclose(combined.bounds[:, 2], [-detail['depth']/2, detail['depth']/2], atol=1e-5)
    if detail.get('split', True):
        split_z = detail.get('split_z', 0)
        lower = [m for m,_,shift in restored if shift[2] < 0]
        upper = [m for m,_,shift in restored if shift[2] > 0]
        assert max(m.bounds[1,2] for m in lower) == pytest.approx(split_z, abs=1e-5)
        assert min(m.bounds[0,2] for m in upper) == pytest.approx(split_z, abs=1e-5)


def test_double_holder_has_two_bearings_and_four_hub_pieces():
    rows, _, _ = inventory('bearing_6704_bearing_size_8_width_3_height_9_depth_double')
    assert rows['bearing']['quantity'] == 2
    assert rows['hub']['quantity'] == 4
    assert rows['frame']['quantity'] == 2
    assert rows['joining_nuts']['quantity'] == 8


def test_nested_plate_inventory_follows_both_races():
    rows, objects, _ = inventory('bearing_6810_bearing_size_7_width_5_height_15_depth_nested_6704')
    assert Counter(o['role'] for o in objects) == {
        'frame': 2, 'carrier': 2, 'hub': 2, 'bearing': 2, 'screw': 8, 'nut': 8}
    for key, size in [('bearing', '6810'), ('bearing_6704', '6704')]:
        assert rows[key]['quantity'] == 1
        assert f'_{size}_size_' in rows[key]['github']
    assert rows['joining_12_False']['quantity'] == rows['joining_nuts']['quantity'] == 8


def test_nested_printed_halves_clear_nominal_bearings_through_rotation():
    folder, part = record('bearing_6810_bearing_size_7_width_5_height_15_depth_nested_6704')
    pieces = assembly.restore_print_mesh(folder/'3dpr.stl', part['oobb_details'])
    bearings = [('6810', assembly.ring(25, 32.5, 7, 360)), ('6704', assembly.ring(10, 13.5, 4, 360))]
    turns = {'frame': 0, 'carrier': 1, 'hub': 2}
    for angle in np.linspace(0, 2*np.pi, 17, endpoint=False):
        posed = [(role, assembly.transform(mesh, axis=(0, 0, 1), angle=angle * turns[role]))
                 for mesh, role, _ in pieces]
        for (role, mesh), (other_role, other_mesh) in combinations(posed + bearings, 2):
            if role != other_role:
                overlap = trimesh.boolean.intersection([mesh, other_mesh], engine='manifold')
                assert not len(overlap.faces) or abs(overlap.volume) < 1e-5


def test_captive_counts_come_from_fitted_pockets_not_variant_name():
    rows, _, _ = inventory('bearing_6704_bearing_size_3_width_3_height_12_depth_inside_embedded_m3_nuts')
    assert 'embedded_m3' not in rows
    assert rows['joining_nuts']['quantity'] == 6
    assert rows['joining_10_True']['quantity'] == 2
    rows, _, _ = inventory('bearing_6810_bearing_size_7_width_5_height_12_depth_inside_embedded_m6_nuts')
    assert rows['embedded_m6']['quantity'] == 4
    assert rows['embedded_m3']['quantity'] == 2


def test_extension_and_coupler_have_additional_hardware():
    rows, _, _ = inventory('90_degree_bearing_606_bearing_size_3_width_3_height_12_depth_basic')
    assert rows['joining_nuts']['quantity'] == 4
    assert rows['extension_nuts']['quantity'] == 3
    rows, _, _ = inventory('bearing_6709_bearing_size_5_width_5_height_12_depth_inside_mechanical_coupler_flange_name_5_mm_bore')
    assert rows['coupler_nuts']['quantity'] == rows['coupler_screws']['quantity'] == 4


def test_unsplit_motor_adapter_has_one_hub_and_no_invented_frame_or_joins():
    rows, objects, _ = inventory('bearing_6704_bearing_size_3_width_3_height_12_depth_motor_building_block_large_01')
    assert rows['hub']['quantity'] == 1
    assert 'frame' not in rows and 'joining_nuts' not in rows
    assert Counter(o['role'] for o in objects) == {'hub': 1, 'bearing': 1}


@pytest.mark.parametrize('size,width,height,depth,teeth', [('6810',7,5,12,50), ('6704',5,3,9,30)])
def test_corners_use_two_bearings_six_holder_pieces_and_two_gears(size,width,height,depth,teeth):
    rows, objects, _ = inventory(f'90_degree_bearing_{size}_bearing_size_{width}_width_{height}_height_{depth}_depth_corner_bevel_{teeth}_teeth')
    assert rows['frame']['quantity'] == rows['bearing']['quantity'] == rows['gear']['quantity'] == 2
    assert rows['hub']['quantity'] == 4
    assert Counter(o['role'] for o in objects) == {'frame':2, 'hub':4, 'bearing':2, 'gear':2}


def test_every_holder_manifest_has_exact_identity_and_source_mesh():
    for folder, part in PARTS.values():
        data = __import__('json').loads((folder/'assembly.json').read_text())
        assert data['id'] == part['id']
        assert data['sources'][f"parts/{part['id']}/3dpr.stl"] == catalogue.sha(folder/'3dpr.stl')
        assert all(isinstance(row['quantity'], int) and row['quantity'] > 0 for row in data['bom'])
        readme = (folder/'README.md').read_text(encoding='utf-8')
        assert '(assembly.png)' in readme
        assert '| Part | Quantity | OOMP code | Details / use |' in readme
    leaves = list((ROOT/'navigation_oobb').rglob('oomp_id.txt'))
    assert len(leaves) == len(PARTS)
    for leaf in leaves:
        readme = leaf.with_name('README.md').read_text(encoding='utf-8')
        assert '/assembly.png)' in readme
        assert '| Part | Quantity | OOMP code | Details / use |' in readme


@pytest.mark.parametrize('identity', [identity for identity, (_, p) in PARTS.items() if p['oobb_details']['depth'] == 9])
def test_every_9_mm_holder_uses_8_mm_axial_joining_screws(identity):
    folder, part = PARTS[identity]
    data, objects = assembly.inventory(part, folder)
    rows = {r['key']:r for r in data['bom']}
    if 'corner' in part['oobb_details']:
        assert rows['hub_screws']['oomp_id'].endswith('_8_mm_length')
        assert rows['seam']['oomp_id'].endswith('_25_mm_length')
        assert rows['gear_screws']['oomp_id'].endswith('_30_mm_length')
    else:
        assert rows['joining_8_False']['oomp_id'].endswith('_8_mm_length')
        for obj in objects:
            if obj['role'] == 'screw':
                assert obj['mesh'].extents[2] == pytest.approx(8)
                assert sorted(abs(obj['mesh'].bounds[:,2])) == pytest.approx([3.5,4.5])


def test_oomp_specs_and_pending_bearing_links():
    import oomp_bom
    records = oomp_bom.load()
    for r in records.values():
        if r['status'] == 'local_catalogue':
            assert r['remote_check']['sha'] == r['git_blob_sha']
    for size in oomp_bom.SIZES:
        record = oomp_bom.bearing(size)
        assert record['status'] == 'github_verified'
        assert record['github'] == 'https://github.com/oomlout/oomp_bearing_version_5/tree/main/parts/'+record['id']
    rows, _, _ = inventory('bearing_6810_bearing_size_7_width_5_height_15_depth')
    assert rows['bearing']['oomp_code'] == '7xku1'
    assert rows['joining_nuts']['oomp_code'] == '3vb5b'
    assert rows['joining_12_False']['oomp_id'].endswith('_12_mm_length')
    assert all(r['github'] for r in rows.values())


def test_every_bom_row_links_to_a_known_record_or_is_explicitly_application_specific():
    import oomp_bom
    for folder, part in PARTS.values():
        data, _ = assembly.inventory(part, folder)
        for row in data['bom']:
            if not row['github']:
                assert row['source_status'] == 'application_specific'
                assert row['kind'] == 'Interface'
            else:
                assert row['oomp_id'] in oomp_bom.load() or row['oomp_id'] == part['id']
