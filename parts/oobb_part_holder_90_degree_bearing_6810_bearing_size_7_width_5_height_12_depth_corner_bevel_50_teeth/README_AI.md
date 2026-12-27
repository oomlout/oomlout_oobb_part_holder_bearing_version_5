# oobb_part_holder_90_degree_bearing_6810_bearing_size_7_width_5_height_12_depth_corner_bevel_50_teeth

<!-- workshop:start -->
## Recreate this design

[Design](README.md) · [Edit inputs](../../config/part_details/oobb_part_holder_90_degree_bearing_6810_bearing_size_7_width_5_height_12_depth_corner_bevel_50_teeth/working.yaml) · [Resolved record](working.yaml) · [Populated record](../../parts_source/oobb_part_holder_90_degree_bearing_6810_bearing_size_7_width_5_height_12_depth_corner_bevel_50_teeth/working.yaml) · [Project workflow](../../README_AI.md)

Full ID `oobb_part_holder_90_degree_bearing_6810_bearing_size_7_width_5_height_12_depth_corner_bevel_50_teeth`

Input | Value
---|---
`design.bearing_size` | `6810`
`design.width` | `7`
`design.height` | `5`
`design.depth` | `12`
`design.extra` | `corner_bevel_50_teeth`
`design.holder_type` | `holder_90_degree`
`design.corner.bearing_inner_diameter` | `50`
`design.corner.bearing_outer_diameter` | `65`
`design.corner.bearing_depth` | `7`
`design.corner.radial_clearance` | `0.15`
`design.corner.axial_clearance` | `0.2`
`design.corner.split_gap` | `0.2`
`design.corner.joining_screw_length` | `25`
`design.corner.gear_teeth` | `50`

Run from the repository root with Python 3.12 and OpenSCAD on PATH. The output goes to `build/recreate/` under this ID. This exports the committed geometry. Use the source workflow below after changing parameters.

```python
from pathlib import Path
import subprocess
import shutil

part = Path("parts") / "oobb_part_holder_90_degree_bearing_6810_bearing_size_7_width_5_height_12_depth_corner_bevel_50_teeth"
output = Path("build") / "recreate" / part.name
output.mkdir(parents=True, exist_ok=True)
cad = shutil.which("openscad")
if not cad:
    raise FileNotFoundError("OpenSCAD")
files = [
    '3dpr.scad',
    'part_1/3dpr.scad',
    'part_2/3dpr.scad',
    'part_3/3dpr.scad',
    'part_4/3dpr.scad',
    'part_5/3dpr.scad',
    'part_6/3dpr.scad',
    'part_7/3dpr.scad',
    'part_8/3dpr.scad',
]
for name in files:
    dst = output / Path(name).with_suffix(".stl")
    dst.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run([cad, "-o", str(dst), str(part / name)], check=True)
    assert dst.stat().st_size > 84, dst
```

To rebuild from the editable definition, run `python action_make_all.py --filter oobb_part_holder_90_degree_bearing_6810_bearing_size_7_width_5_height_12_depth_corner_bevel_50_teeth` from the repository root. This updates published files and can also refresh shared indexes.

**Check the result** — Compare bore, outer diameter and thickness with the bearing you have. Check the hub spins without the printed faces rubbing.

[Layout SCAD](3dpr.scad) · [Layout STL](3dpr.stl) · [Printer project](working.3mf) · [Plate assignments](plates.yaml) · [Assembly PDF](assembly/assembly_instructions.pdf) · [First of 8 indexed pieces](part_1/)
<!-- workshop:end -->

[Editable YAML](../../config/part_details/oobb_part_holder_90_degree_bearing_6810_bearing_size_7_width_5_height_12_depth_corner_bevel_50_teeth/working.yaml) · [Materialised record](working.yaml) · [Assembly manifest](assembly/assembly_manifest.json)

Use the 6810 bearing specification and [illustrated build](README.md). Check the [parts list](assembly/parts.csv) and [print layout](plates.yaml) together.

Keep the outer and gear-facing discs separate. Two printed bevel gears complete the third plate.

The [rebuild instructions](../../README_AI.md) apply to this design. Physical fit remains unverified.
