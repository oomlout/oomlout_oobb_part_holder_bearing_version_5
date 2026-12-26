import copy
from pathlib import Path
import yaml
from nested_bearings import plate as nested_plate

from oomp_populate_helper import build_oomp_id, write_extras


def main(**kwargs):
    options = get_options(**kwargs)
    part_filter = kwargs.get("filter")
    if part_filter:
        options = [option for option in options
                   if part_filter in option["id"] or part_filter in option["oobb_details"]["oobb_name"]]

    import working_oomp_populate_extra_detail
    working_oomp_populate_extra_detail.main(extras=options)

    write_extras(options)
    return options


def get_options(**kwargs):
    kwargs.setdefault("details", Path(__file__).resolve().parent/"config/part_details")
    entries = []
    for path in sorted(Path(kwargs["details"]).glob("*/working.yaml")):
        record = yaml.safe_load(path.read_bytes())
        if record["id"] != path.parent.name:
            raise ValueError(f"Wrong ID for {path}")
        entries.append(record)
    if not entries or len({r["order"] for r in entries}) != len(entries):
        raise ValueError("Expected one unique plate order per bearing holder")
    options = []
    for record in sorted(entries,key=lambda r:r["order"]):
        option = record["design"]
        if not isinstance(option["bearing_size"],str):
            raise ValueError(f"Quote the bearing size for {record['id']}")
        if option.get("nested_bearings"):
            option = nested_plate(width=option["width"],height=option["height"],depth=option["depth"],
                                  sizes=[option["bearing_size"], *option["nested_bearings"]])
        # These centres either lacked joins or used off-grid joins.
        # Use actual M3 half-grid positions, never the M6 grid corners.
        if option["bearing_size"] in ["6808", "6810"]:
            option.setdefault("inner_joining_positions", [[-7.5, 7.5], [7.5, -7.5]])

        holder_type = option.get("holder_type", "holder")
        bearing_size = option["bearing_size"]
        width = option["width"]
        height = option["height"]
        depth = option["depth"]
        extra = option["extra"]

        if bearing_size in ["6704", "6705", "6804", "6709", "6810"]:
            option.setdefault("inner_joining_rotation", 45)

        option["taxonomy_1"] = "oobb"
        option["taxonomy_2"] = "part"
        option["taxonomy_3"] = holder_type
        option["taxonomy_4"] = "bearing"
        option["taxonomy_5"] = f"{bearing_size}_bearing_size"
        option["taxonomy_6"] = f"{width}_width"
        option["taxonomy_7"] = f"{height}_height"
        option["taxonomy_8"] = f"{depth}_depth"
        option["taxonomy_9"] = extra
        option["id"] = build_oomp_id(option)
        if option["id"] != record["id"]:
            raise ValueError(f"Expected folder {option['id']} for this design")
        if "legacy_id" in option:
            option["legacy_source"] = f"C:/gh/oomlout_oobb_version_3/things/{option['legacy_id']}"

        oobb_details = {}
        oobb_details["oobb_name"] = "bearing_holder"
        if holder_type == "holder_90_degree":
            oobb_details["oobb_name"] = "bearing_holder_90_degree"
        if "corner" in option:
            oobb_details["oobb_name"] = "bearing_holder_corner"
            oobb_details["corner"] = copy.deepcopy(option["corner"])
        oobb_details["holder_type"] = holder_type
        oobb_details["mounting_minimum_web"] = option.get("mounting_minimum_web", 0.3)
        oobb_details["bearing_size"] = bearing_size
        if "nested_bearings" in option:
            oobb_details["nested_bearings"] = option["nested_bearings"].copy()
            oobb_details["outer_joining_positions"] = copy.deepcopy(option["outer_joining_positions"])
        if "bearing_positions" in option:
            oobb_details["bearing_positions"] = copy.deepcopy(option["bearing_positions"])
        oobb_details["width"] = width
        oobb_details["height"] = height
        oobb_details["depth"] = depth
        oobb_details["extra"] = extra
        oobb_details["shaft"] = option.get("shaft", "m6")
        oobb_details["body"] = option.get("body", "plate")
        oobb_details["horn_adapter"] = option.get("horn_adapter", "")
        oobb_details["split"] = option.get("split", True)
        oobb_details["split_z"] = option.get("split_z", 0)
        oobb_details["prepare_print"] = option.get("prepare_print", True)
        oobb_details["print_gap"] = option.get("print_gap", 10)
        oobb_details["interior_hole_positions"] = option.get("interior_hole_positions", [])
        oobb_details["interior_radius_name"] = option.get("interior_radius_name", "m3")
        if "centre_hole_diameter" in option:
            oobb_details["centre_hole_diameter"] = option["centre_hole_diameter"]
        if "shaft_radius" in option:
            oobb_details["shaft_radius"] = option["shaft_radius"]
            oobb_details["shaft_cut_depth"] = option["shaft_cut_depth"]
        if "inside" in option:
            oobb_details["inside"] = option["inside"]
        if "embedded_nut_radius_name" in option:
            oobb_details["embedded_nut_radius_name"] = option["embedded_nut_radius_name"]
        if "embedded_nut_positions" in option:
            oobb_details["embedded_nut_positions"] = option["embedded_nut_positions"]
        if "embedded_nut_rotation" in option:
            oobb_details["embedded_nut_rotation"] = option["embedded_nut_rotation"]
        if "coupler_oomp_id" in option:
            oobb_details["coupler_oomp_id"] = option["coupler_oomp_id"]
        if "coupler_bore" in option:
            oobb_details["coupler_bore"] = option["coupler_bore"]
        if "coupler_flange_diameter" in option:
            oobb_details["coupler_flange_diameter"] = option["coupler_flange_diameter"]
        if "coupler_flange_depth" in option:
            oobb_details["coupler_flange_depth"] = option["coupler_flange_depth"]
        if "coupler_bolt_circle_diameter" in option:
            oobb_details["coupler_bolt_circle_diameter"] = option["coupler_bolt_circle_diameter"]
        if "coupler_mount_count" in option:
            oobb_details["coupler_mount_count"] = option["coupler_mount_count"]
        if "coupler_mount_radius_name" in option:
            oobb_details["coupler_mount_radius_name"] = option["coupler_mount_radius_name"]
        if "coupler_mount_rotation" in option:
            oobb_details["coupler_mount_rotation"] = option["coupler_mount_rotation"]
        if "bearing_inner_diameter" in option:
            oobb_details["bearing_inner_diameter"] = option["bearing_inner_diameter"]
        if "bearing_outer_diameter" in option:
            oobb_details["bearing_outer_diameter"] = option["bearing_outer_diameter"]
        if "bearing_depth" in option:
            oobb_details["bearing_depth"] = option["bearing_depth"]
        if "bearing_print_radial_clearance" in option:
            oobb_details["bearing_print_radial_clearance"] = option["bearing_print_radial_clearance"]
        if "inner_joining_positions" in option:
            oobb_details["inner_joining_positions"] = option["inner_joining_positions"]
        if "inner_joining_radius" in option:
            oobb_details["inner_joining_radius"] = option["inner_joining_radius"]
        if "inner_joining_rotation" in option:
            oobb_details["inner_joining_rotation"] = option["inner_joining_rotation"]
        if "embedded_nut_rotation_radial" in option:
            oobb_details["embedded_nut_rotation_radial"] = option["embedded_nut_rotation_radial"]
        if "inner_joining_head" in option:
            oobb_details["inner_joining_head"] = option["inner_joining_head"]
        option["oobb_details"] = oobb_details
        options.append(option)

    return options


if __name__ == "__main__":
    main()
