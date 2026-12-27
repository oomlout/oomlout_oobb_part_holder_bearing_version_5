# oobb_part_holder_bearing_6704_bearing_size_3_width_3_height_12_depth_inside_embedded_m3_nuts

<!-- workshop:start -->
## Recreate this design

[Design](README.md) · [Edit inputs](../../config/part_details/oobb_part_holder_bearing_6704_bearing_size_3_width_3_height_12_depth_inside_embedded_m3_nuts/working.yaml) · [Resolved record](working.yaml) · [Populated record](../../parts_source/oobb_part_holder_bearing_6704_bearing_size_3_width_3_height_12_depth_inside_embedded_m3_nuts/working.yaml) · [Project workflow](../../README_AI.md)

Full ID `oobb_part_holder_bearing_6704_bearing_size_3_width_3_height_12_depth_inside_embedded_m3_nuts`

Input | Value
---|---
`design.bearing_size` | `6704`
`design.width` | `3`
`design.height` | `3`
`design.depth` | `12`
`design.extra` | `inside_embedded_m3_nuts`
`design.inside` | `embedded_m3_nuts`
`design.inner_joining_head` | `socket_cap`
`design.embedded_nut_rotation` | `30`
`design.embedded_nut_rotation_radial` | `True`
`design.experimental` | `True`
`design.design_note` | `Standard 15 mm hole spacing. M3 nut pockets do not fit the 6704 inner race at these positions; retain plain M3 holes instead.`
`design.inner_joining_rotation` | `45`

Run from the repository root with Python 3.12 and OpenSCAD on PATH. The output goes to `build/recreate/` under this ID. This exports the committed geometry. Use the source workflow below after changing parameters.

```python
from pathlib import Path
import subprocess
import shutil

part = Path("parts") / "oobb_part_holder_bearing_6704_bearing_size_3_width_3_height_12_depth_inside_embedded_m3_nuts"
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

To rebuild from the editable definition, run `python action_make_all.py --filter oobb_part_holder_bearing_6704_bearing_size_3_width_3_height_12_depth_inside_embedded_m3_nuts` from the repository root. This updates published files and can also refresh shared indexes.

**Check the result** — Compare bore, outer diameter and thickness with the bearing you have. Check the hub spins without the printed faces rubbing.

[Layout SCAD](3dpr.scad) · [Layout STL](3dpr.stl) · [Printer project](working.3mf) · [Plate assignments](plates.yaml) · [Assembly PDF](assembly/assembly_instructions.pdf) · [First of 4 indexed pieces](part_1/)
<!-- workshop:end -->

[Editable YAML](../../config/part_details/oobb_part_holder_bearing_6704_bearing_size_3_width_3_height_12_depth_inside_embedded_m3_nuts/working.yaml) · [Materialised record](working.yaml) · [Assembly manifest](assembly/assembly_manifest.json)

Use the 6704 bearing specification and [illustrated build](README.md). Check the [parts list](assembly/parts.csv) and [print layout](plates.yaml) together.

Check the bearing seat, bolt lengths and nut access in the build sequence before printing.

The [rebuild instructions](../../README_AI.md) apply to this design. Physical fit remains unverified.
