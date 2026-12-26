"""Build illustrated bearing-holder books from the existing assembly inventory.

The first supported recipe is the 608 holder. Other variants must gain an explicit
sequence before publication; do not infer fit or hardware placement from a name.
"""
import argparse
import csv
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys

import assembly
import catalogue

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "components"))
from bearing_book import assembly_booklet, assembly_viewer

TOOLS = ROOT / "components/bearing_book"
CACHE = ROOT / "build/bearing_books"
REPO = "https://github.com/oomlout/oomlout_oobb_part_holder_bearing_version_5"
PILOT = "oobb_part_holder_bearing_608_bearing_size_3_width_3_height_12_depth"


def prepare_regular(folder, part):
    """Author the split or single-adapter sequence from modelled physical items."""
    import math
    import numpy as np
    detail = part["oobb_details"]
    if "corner" in detail:
        raise ValueError(f"A separate checked sequence is required: {folder.name}")
    manifest, objects = assembly.inventory(part, folder)
    rows = {row["key"]: row for row in manifest["bom"]}
    # Existing assembly diagrams omit these captive nuts. Their positions come
    # from the actual negative pockets in working_scad.py, not a visual guess.
    if "extension_nuts" in rows:
        dims = assembly.oomp_bom.load()["hardware_nut_m6"]["dimensions"]
        for index in range(detail["width"]):
            x = -(detail["width"] - 1) * 15 / 2 + index * 15
            mesh = assembly.ring(3, dims["across_flats_mm"]/math.sqrt(3), dims["height_mm"], 6)
            if detail.get("extra") == "basic":
                # The open slot is transverse to the mounting bore and runs
                # through the split; the nut's axis follows that bore.
                import oobb
                mesh = assembly.transform(mesh, axis=(0, 0, 1), angle=math.pi/6)
                mesh = assembly.transform(mesh, axis=(1, 0, 0), angle=math.pi/2)
                mesh = assembly.transform(mesh, (x, -19.5 - oobb.gv("nut_depth_loose_m6", "3dpr") / 2, 0))
            else:
                # The saved hex pocket extrudes downward from z=0.
                mesh = assembly.transform(mesh, (x, -19.5, -dims["height_mm"]/2))
            objects.append(dict(mesh=mesh, role="nut", explode=[0, 0, 0], book_key="extension_nuts"))
    if "coupler_nuts" in rows:
        dims = assembly.oomp_bom.load()["hardware_nut_m3"]["dimensions"]
        radius = detail["coupler_bolt_circle_diameter"] / 2
        for index in range(detail["coupler_mount_count"]):
            angle = math.radians(detail.get("coupler_mount_rotation", 0) + index * 360 / detail["coupler_mount_count"])
            mesh = assembly.ring(1.5, dims["across_flats_mm"]/math.sqrt(3), dims["height_mm"], 6)
            mesh = assembly.transform(mesh, (radius * math.cos(angle), radius * math.sin(angle), detail.get("split_z", 0)))
            objects.append(dict(mesh=mesh, role="nut", explode=[0, 0, 0], book_key="coupler_nuts"))
        source = ROOT / "source_file/assembly/flange_coupler.stl"
        expected_hash = json.loads((ROOT / "source_file/assembly/flange_coupler.json").read_bytes())["sha256"]
        if hashlib.sha256(source.read_bytes()).hexdigest() != expected_hash:
            raise ValueError("Flange coupler illustration differs from its recorded source")
        mesh = assembly.transform(assembly.trimesh.load_mesh(source), (0, 0, detail["depth"] / 2))
        objects.append(dict(mesh=mesh, role="hardware", explode=[0, 0, 20], book_key="coupler"))
    selected = {k: row for k, row in rows.items() if row["kind"] in ("Print", "Hardware") or k == "coupler"}
    assignments = {}
    keys_by_role = {"frame": "frame", "hub": "hub", "carrier": "carrier"}
    bearing_keys = [k for k in selected if k == "bearing" or k.startswith("bearing_")]
    for index, obj in enumerate(objects):
        role, mesh = obj["role"], obj["mesh"]
        if obj.get("book_key"):
            key = obj["book_key"]
        elif role in keys_by_role:
            key = keys_by_role[role]
        elif role == "bearing":
            width = max(mesh.extents[:2])
            candidates = [(abs(width - assembly.nominal_bearing(dict(bearing_size=(str(detail["bearing_size"]) if k == "bearing" else k.removeprefix("bearing_"))))[1]), k) for k in bearing_keys]
            error, key = min(candidates)
            if error > .1:
                raise ValueError(f"Cannot match bearing geometry in {folder.name}")
        elif role == "screw":
            candidates = []
            for key in selected:
                if not key.startswith("joining_") or key == "joining_nuts":
                    continue
                _, length, socket = key.split("_")
                sample = assembly.screw_mesh(float(length) + (3 if socket == "True" else 0), socket == "True")
                candidates.append((abs(abs(sample.volume) - abs(mesh.volume)), key))
            error, key = min(candidates)
            if error > 1e-4:
                raise ValueError(f"Cannot match screw geometry in {folder.name}: {error}")
        elif role == "nut":
            if obj["explode"][2] != 0:
                key = "joining_nuts"
            else:
                candidates = []
                for key in selected:
                    if not key.startswith("embedded_"):
                        continue
                    thread = key.removeprefix("embedded_")
                    size = assembly.oomp_bom.load()["hardware_nut_"+thread]["dimensions"]
                    sample = assembly.ring(int(thread[1:])/2, size["across_flats_mm"]/math.sqrt(3), size["height_mm"], 6)
                    candidates.append((abs(abs(sample.volume)-abs(mesh.volume)), key))
                error, key = min(candidates)
                if error > 1e-4:
                    raise ValueError(f"Cannot match embedded nut in {folder.name}: {error}")
        else:
            raise ValueError(f"Unhandled assembly object {role}: {folder.name}")
        assignments[index] = key
    for key, row in selected.items():
        if sum(value == key for value in assignments.values()) != row["quantity"]:
            raise ValueError(f"Unmodelled inventory: {folder.name} {key}")
    stage = [[], [], [], [], []]
    for index, obj in enumerate(objects):
        key = assignments[index]
        if key in keys_by_role.values():
            stage[0 if obj["explode"][2] <= 0 or selected[key]["quantity"] == 1 else 2].append(index)
        elif key.startswith("embedded_") or key in ("extension_nuts", "coupler_nuts"):
            stage[0].append(index)
        elif key in bearing_keys:
            stage[1].append(index)
        elif key == "coupler":
            stage[4].append(index)
        else:
            stage[3].append(index)
    if not stage[0] or not stage[1]:
        raise ValueError(f"Missing first-stage parts or bearings: {folder.name}")
    stage = [items for items in stage if items]
    work = CACHE / folder.name; work.mkdir(parents=True, exist_ok=True)
    output = folder / "assembly"; raw = output / "render/raw"; raw.mkdir(parents=True, exist_ok=True)
    paths = []
    for index, item in enumerate(objects):
        path = work / f"object_{index:02d}.stl"; item["mesh"].export(path)
        role = item["role"]
        paths.append([str(path.resolve()), "teal" if role == "frame" else "black" if role in ("hub", "carrier") else "steel", [0, 0, 0], [0, 0, 0]])
    jobs = []
    def job(name, indices, introduced=(), first=False):
        scene = []
        for index in indices:
            entry = list(paths[index])
            if index in introduced and not (first and assignments[index] in keys_by_role.values()):
                offset = [0, 0, objects[index]["explode"][2]]
                if not any(offset):
                    offset = [0, 0, max(14, detail["width"] * 4)]
                entry[2] = [1.35 * value for value in offset]
            scene.append(entry)
        jobs.append(dict(target=str((raw / name).resolve()), objects=scene, eye=[1.15, -1.55, 1.35], size=820))
    all_so_far = []
    actions = []; groups = []
    for number, group in enumerate(stage, 1):
        all_so_far.extend(group)
        counts = {}
        for index in group:
            key = assignments[index]; counts[key] = counts.get(key, 0) + 1
        if len(counts) > 4:
            raise ValueError(f"Too many distinct parts in a panel: {folder.name}")
        groups.append(counts)
        if number == 1:
            actions.append("Lay the lower printed pieces with their bearing seats facing up. Load any shown captive nuts.")
        elif all(assignments[i] in bearing_keys for i in group):
            actions.append("Seat the shown bearing rings in their matching printed pieces.")
        elif all(assignments[i] in keys_by_role.values() for i in group):
            actions.append("Fit the complementary printed halves, aligning the bearing seats and joining recesses.")
        elif all(assignments[i] == "coupler" for i in group):
            actions.append("Align the metal flange coupler with its four captive nuts. Select suitable mounting screws for the actual flange and hub stack.")
        else:
            actions.append("Fit the shown screws and nuts in their matching head and nut recesses.")
        job(f"step_{number:02d}.png", all_so_far, introduced=group, first=number == 1)
    job("book_cover.png", all_so_far)
    for key in selected:
        job(f"part_{key}.png", [next(i for i in assignments if assignments[i] == key)])
    remote_checks = json.loads((ROOT / "source_file/assembly_oomp_remote_checks.json").read_bytes())
    bearing_checks = json.loads((ROOT / "source_file/bearing_links_verified.json").read_bytes())
    short_checks = json.loads((ROOT / "source_file/oomlt_links_verified.json").read_bytes())
    names = {"frame": "Frame half", "hub": "Hub piece", "carrier": "Carrier half", "joining_nuts": "M3 nut", "extension_nuts": "M6 nut", "coupler_nuts": "M3 nut", "coupler": "5 mm flange coupler"}
    parts = {}
    for key, row in selected.items():
        name = names.get(key)
        if not name:
            if key.startswith("bearing"):
                name = (str(detail["bearing_size"]) if key == "bearing" else key.removeprefix("bearing_")) + " bearing"
            elif key.startswith("embedded_"):
                name = key.removeprefix("embedded_").upper() + " nut"
            elif key.startswith("joining_"):
                _, length, socket = key.split("_"); name = f"M3 × {length} " + ("socket screw" if socket == "True" else "countersunk screw")
        item = dict(key=key, id=row["oomp_id"], name=name, quantity=row["quantity"])
        if row["kind"] != "Print" and row.get("oomp_code"):
            check = short_checks.get(row["oomp_code"], {})
            if check.get("id") != row["oomp_id"] or check.get("status") != 200 or not check.get("identity_present"):
                raise ValueError(f"Verify the OOMP short link for {row['oomp_id']}")
            item["md5"] = hashlib.md5(row["oomp_id"].encode("utf-8")).hexdigest()
            item["md5_6_alpha"] = row["oomp_code"]
            item["short_url"] = "https://oom.lt/a/" + row["oomp_code"]
            if row.get("github") and (row["oomp_id"] in remote_checks or bearing_checks.get(row["oomp_id"], {}).get("status") == 200):
                item["identity_source"] = row["github"]
        parts[key] = item
    steps = [dict(key=f"step_{i:02d}", title=action, action=action, loose_parts=group)
             for i, (action, group) in enumerate(zip(actions, groups), 1)]
    from collections import Counter
    introduced = Counter()
    for step in steps: introduced.update(step["loose_parts"])
    expected = Counter({key: value["quantity"] for key, value in parts.items()})
    if introduced != expected or sorted(i for group in stage for i in group) != list(range(len(objects))):
        raise ValueError(f"Assembly steps do not reconcile with the physical inventory: {folder.name}")
    subtitle = f"{detail['width']} × {detail['height']} OOBB / {detail['depth']} mm"
    interface = [row["part"] for row in rows.values() if row["kind"] == "Interface" and row["key"] not in parts]
    details = [*actions]
    if interface:
        details.append("Additional interface items, not illustrated: " + "; ".join(interface) + ".")
    details += ["See the part README for fit notes and hardware details.", "Physical fit and load testing remain unverified.",
                "AI-generated CAD images and instructions. Errors possible."]
    title = str(detail["bearing_size"]) + " bearing holder"
    book = dict(cover_title=title, cover_subtitle=subtitle, logo_svg="source_file/assembly/oomlout-logo.svg", logo_symbol_subpaths=3,
                project_url=REPO, project_name=folder.name, details_title="Print and assembly", details=details,
                summary_title="Printed pieces", hardware_title="Bearing and hardware", summary_step=True,
                summary_view="book_cover", signature_pages=4, viewer_layout="a4-landscape-four-step", viewer_start="page-01")
    sources = dict(manifest["sources"])
    for path in [ROOT/"working_books.py", ROOT/"source_file/assembly/oomlout-logo.svg", ROOT/"source_file/oomlt_links_verified.json", ROOT/"source_file/bearing_links_verified.json", ROOT/"source_file/assembly_oomp_remote_checks.json", *(TOOLS/name for name in ("render.py", "style.json", "assembly_booklet.py", "assembly_book_sheets.py", "assembly_book_pages.py", "assembly_viewer.py", "assembly_viewer.html", "layout.py"))]:
        sources[path.relative_to(ROOT).as_posix()] = hashlib.sha256(path.read_bytes()).hexdigest()
    if "coupler" in parts:
        for path in (ROOT/"source_file/assembly/flange_coupler.stl", ROOT/"source_file/assembly/flange_coupler.json"):
            sources[path.relative_to(ROOT).as_posix()] = hashlib.sha256(path.read_bytes()).hexdigest()
    data = dict(style=json.loads((TOOLS / "style.json").read_bytes()), parts=parts, source_hashes=sources,
                printed_keys=[key for key, row in selected.items() if row["kind"] == "Print"],
                configuration_title=title, steps=steps, physical_item_count=sum(item["quantity"] for item in parts.values()),
                source_sha256=hashlib.sha256((folder / "3dpr.stl").read_bytes()).hexdigest(), book=book)
    return output, data, jobs


def main(**kwargs):
    selected = kwargs.get("filter", "")
    import working_pieces
    kwargs.setdefault("reuse_views",False)
    kwargs.setdefault("pieces",True)
    if kwargs["pieces"]:
        working_pieces.main(filter=selected)
    books = []; jobs = []
    for folder, part in catalogue.records():
        if selected not in folder.name:
            continue
        detail = part["oobb_details"]
        if "corner" in detail:
            from corner_books import prepare as prepare_corner
            output, data, tasks = prepare_corner(folder, part)
        else:
            output, data, tasks = prepare_regular(folder, part)
        working_pieces.index_book(folder=folder,data=data)
        books.append((output, data)); jobs.extend(tasks)
    if not books:
        raise ValueError("No supported holders match the filter")
    exe = shutil.which("blender")

    previous_file = CACHE / "render_hashes.json"
    previous = json.loads(previous_file.read_bytes()) if previous_file.exists() else {}
    worker = hashlib.sha256((TOOLS / "render.py").read_bytes()).hexdigest()
    def digest(job):
        contents = worker + json.dumps(job, sort_keys=True) + "".join(hashlib.sha256(Path(item[0]).read_bytes()).hexdigest() for item in job["objects"])
        return hashlib.sha256(contents.encode()).hexdigest()
    hashes = {job["target"]: digest(job) for job in jobs}
    pending = [job for job in jobs if previous.get(job["target"]) != hashes[job["target"]] or not Path(job["target"]).is_file()]
    if pending and kwargs["reuse_views"]:
        raise ValueError(f"{len(pending)} changed render inputs. Run working_books.py for {pending[0]['target']}")
    if pending and not exe: raise FileNotFoundError("Blender is required")
    from concurrent.futures import ThreadPoolExecutor
    def render(batch):
        tasks = pending[batch::2]
        if not tasks: return
        spec = CACHE / f"jobs_{batch}.json"; spec.write_text(json.dumps(tasks), encoding="utf-8")
        with (CACHE / f"render_{batch}.log").open("w", encoding="utf-8") as log:
            subprocess.run([exe, "--background", "--python-exit-code", "1", "--python", str(TOOLS / "render.py"), "--", str(spec)], stdout=log, stderr=subprocess.STDOUT, check=True)
    with ThreadPoolExecutor(max_workers=2) as pool:
        list(pool.map(render, range(2)))
    previous.update(hashes); previous_file.write_text(json.dumps(previous, indent=2), encoding="utf-8")
    for output, data in books:
        assembly_booklet.publish(output=output, data=data)
        assembly_booklet.review_outputs(output=output, data=data)
        with (output / "parts.csv").open("w", newline="", encoding="utf-8") as stream:
            writer = csv.writer(stream); writer.writerow(["part", "quantity", "identity", "md5", "md5_6_alpha", "short_url", "identity_source"])
            for item in data["parts"].values():
                if "pieces" in item:
                    for piece in item["pieces"]:
                        writer.writerow([f'P{piece["index"]} {piece["name"]}',1,piece["id"],"","",piece.get("code",""),piece["url"]])
                else:
                    writer.writerow([item["name"],item["quantity"],item["id"],item.get("md5",""),item.get("md5_6_alpha",""),item.get("short_url",""),item.get("identity_source","")])
        assembly_viewer.publish(output=output,data=data)
        from PIL import Image
        thumbnails = output / "thumbnails"; thumbnails.mkdir(exist_ok=True)
        for number in range(1, len(data["steps"]) + 1):
            with Image.open(output / "cards" / f"step_{number:02d}.png") as image:
                image = image.convert("RGB"); image.thumbnail((480, 480), Image.Resampling.LANCZOS)
                image.save(thumbnails / f"step_{number:02d}.png")
        with Image.open(output / "render/raw/book_cover.png") as source:
            image = source.convert("RGBA"); image.thumbnail((360, 360), Image.Resampling.LANCZOS)
            background = Image.new("RGB", image.size, "white"); background.paste(image, mask=image.getchannel("A"))
            background.save(output / "thumbnail.png")
    print(f"Published {len(books)} bearing-holder books")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--filter", default="")
    main(**vars(parser.parse_args()))
