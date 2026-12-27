# oobb_part_holder_bearing_6709_bearing_size_5_width_5_height_12_depth_inside_mechanical_coupler_flange_name_5_mm_bore

<!-- workshop:start -->
## Recreate this design

[Design](README.md) · [Edit inputs](../../config/part_details/oobb_part_holder_bearing_6709_bearing_size_5_width_5_height_12_depth_inside_mechanical_coupler_flange_name_5_mm_bore/working.yaml) · [Resolved record](working.yaml) · [Populated record](../../parts_source/oobb_part_holder_bearing_6709_bearing_size_5_width_5_height_12_depth_inside_mechanical_coupler_flange_name_5_mm_bore/working.yaml) · [Project workflow](../../README_AI.md)

Full ID `oobb_part_holder_bearing_6709_bearing_size_5_width_5_height_12_depth_inside_mechanical_coupler_flange_name_5_mm_bore`

Input | Value
---|---
`design.bearing_size` | `6709`
`design.width` | `5`
`design.height` | `5`
`design.depth` | `12`
`design.extra` | `inside_mechanical_coupler_flange_name_5_mm_bore`
`design.shaft` | `m5`
`design.inside` | `flange_coupler`
`design.coupler_oomp_id` | `mechanical_coupler_flange_name_5_mm_bore`
`design.coupler_source` | `C:/od/OneDrive/docs/oomp_mechanical_coupler/source_file/dimension/flange/dimension.csv`
`design.coupler_bore` | `5`
`design.coupler_flange_diameter` | `22`
`design.coupler_flange_depth` | `2`
`design.coupler_bolt_circle_diameter` | `16`
`design.coupler_mount_count` | `4`

Run from the repository root with Python 3.12 and OpenSCAD on PATH. The output goes to `build/recreate/` under this ID. This exports the committed geometry. Use the source workflow below after changing parameters.

```python
from pathlib import Path
import subprocess
import shutil

part = Path("parts") / "oobb_part_holder_bearing_6709_bearing_size_5_width_5_height_12_depth_inside_mechanical_coupler_flange_name_5_mm_bore"
output = Path("build") / "recreate" / part.name
output.mkdir(parents=True, exist_ok=True)
cad = shutil.which("openscad")
if not cad:
    raise FileNotFoundError("OpenSCAD")
files = ['3dpr.scad', 'part_1/3dpr.scad', 'part_2/3dpr.scad', 'part_3/3dpr.scad', 'part_4/3dpr.scad']
for name in files:
    dst = output / Path(name).with_suffix(".stl")
    dst.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run([cad, "-o", str(dst), str(part / name)], check=True)
    assert dst.stat().st_size > 84, dst
```

To rebuild from the editable definition, run `python action_make_all.py --filter oobb_part_holder_bearing_6709_bearing_size_5_width_5_height_12_depth_inside_mechanical_coupler_flange_name_5_mm_bore` from the repository root. This updates published files and can also refresh shared indexes.

**Check the result** — Compare bore, outer diameter and thickness with the bearing you have. Check the hub spins without the printed faces rubbing.

[Layout SCAD](3dpr.scad) · [Layout STL](3dpr.stl) · [Printer project](working.3mf) · [Plate assignments](plates.yaml) · [Assembly PDF](assembly/assembly_instructions.pdf) · [First of 4 indexed pieces](part_1/)
<!-- workshop:end -->

[Editable YAML](../../config/part_details/oobb_part_holder_bearing_6709_bearing_size_5_width_5_height_12_depth_inside_mechanical_coupler_flange_name_5_mm_bore/working.yaml) · [Materialised record](working.yaml) · [Assembly manifest](assembly/assembly_manifest.json)

Use the 6709 bearing specification and [illustrated build](README.md). Check the [parts list](assembly/parts.csv) and [print layout](plates.yaml) together.

Check the bearing seat, bolt lengths and nut access in the build sequence before printing.

The [rebuild instructions](../../README_AI.md) apply to this design. Physical fit remains unverified.
