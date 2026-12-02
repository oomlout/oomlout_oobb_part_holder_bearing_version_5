"""Publish P1S projects from the retained bearing-holder production meshes."""
import argparse
from pathlib import Path
import sys
import trimesh
import catalogue

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "components/print_profiles"))
from project_summary import SummaryPlate
from print_projects import publish_print_projects, slice_print_projects


def components(source):
    mesh = trimesh.load_mesh(source)
    result = mesh.split(only_watertight=False)
    if not result or any(not item.is_volume for item in result):
        raise ValueError(f"Expected closed printable components: {source}")
    return result


def plate(part_id, name, groups, notes, keep=True):
    pieces, sources = [], []
    for label, source, meshes in groups:
        for number, mesh in enumerate(meshes, 1):
            pieces.append((f"{label} {number}" if len(meshes) > 1 else label, mesh))
            sources.append(source.relative_to(ROOT).as_posix())
    return SummaryPlate(part_id, name, pieces, sources, notes, keep_layout=keep)


def main(**kwargs):
    selected = kwargs.get("filter", "")
    plates = []
    for folder, part in catalogue.records():
        part_id = part["id"]
        if selected not in part_id:
            continue
        detail = part.get("oobb_details") or {}
        if "corner" not in detail:
            source = folder / "3dpr.stl"
            plates.append(plate(part_id, part_id.replace("_", " "), [("Holder piece", source, components(source))],
                "Print one complete layout in its supplied orientation; retain matching halves."))
            continue
        size = str(detail["bearing_size"])
        for label, files in [("Frame halves", ["print_frame_negative.stl", "print_frame_positive.stl"]),
                             ("Hub discs", ["print_hub_outer.stl", "print_hub_gear.stl"])]:
            groups = [(f.stem.replace("print_", "").replace("_", " "), f, components(f)) for f in (folder / name for name in files)]
            plates.append(plate(part_id, f"{size} corner: {label}", groups,
                "Use the supplied orientation. Support the gear-facing hub lip locally." if label == "Hub discs" else "Print both corner halves with saddle openings upward.", keep=label != "Hub discs"))
        gear = ROOT / "examples" / f"corner_{size}" / "components/gear.stl"
        mesh = components(gear)
        if len(mesh) != 1:
            raise ValueError(f"Expected one companion gear: {gear}")
        plates.append(plate(part_id, f"{size} corner: two bevel gears", [("Bevel gear", gear, [mesh[0], mesh[0].copy()])],
            "Print two retained companion gears with their flat backs on the bed.", keep=False))
    indexes = publish_print_projects(plates=plates, repo_root=ROOT, title="OOBB bearing holders",
        template=ROOT / "source_file/print_profiles/default.3mf", full_catalogue=not selected)
    if kwargs.get("slice_profiles", False):
        slice_print_projects(indexes)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--filter", default="")
    parser.add_argument("--slice", dest="slice_profiles", action="store_true")
    main(**vars(parser.parse_args()))
