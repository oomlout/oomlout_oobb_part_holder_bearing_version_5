# Bearing holders

<!-- workshop:start -->
## Recreate the featured design

[Design](parts/oobb_part_holder_bearing_6810_bearing_size_7_width_5_height_15_depth/README.md) · [Part notes](parts/oobb_part_holder_bearing_6810_bearing_size_7_width_5_height_15_depth/README_AI.md) · [Edit inputs](config/part_details/oobb_part_holder_bearing_6810_bearing_size_7_width_5_height_15_depth/working.yaml) · [Resolved record](parts/oobb_part_holder_bearing_6810_bearing_size_7_width_5_height_15_depth/working.yaml) · [Populated record](parts_source/oobb_part_holder_bearing_6810_bearing_size_7_width_5_height_15_depth/working.yaml)

Full ID `oobb_part_holder_bearing_6810_bearing_size_7_width_5_height_15_depth`

Input | Value
---|---
`design.bearing_size` | `6810`
`design.width` | `7`
`design.height` | `5`
`design.depth` | `15`
`design.extra` | ``
`design.inner_joining_rotation` | `45`

Run from the repository root with Python 3.12 and OpenSCAD on PATH. The output goes to `build/recreate/` under this ID. This exports the committed geometry. Use the source workflow below after changing parameters.

```python
from pathlib import Path
import subprocess
import shutil

part = Path("parts") / "oobb_part_holder_bearing_6810_bearing_size_7_width_5_height_15_depth"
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

To rebuild from the editable definition, run `python action_make_all.py --filter oobb_part_holder_bearing_6810_bearing_size_7_width_5_height_15_depth` from the repository root. This updates published files and can also refresh shared indexes.

**Check the result** — Compare bore, outer diameter and thickness with the bearing you have. Check the hub spins without the printed faces rubbing. The 6810 is 50 × 65 × 7 mm. The illustrated 15 mm carrier uses alternating M3 countersunk fixings recessed on both faces.

[Layout SCAD](parts/oobb_part_holder_bearing_6810_bearing_size_7_width_5_height_15_depth/3dpr.scad) · [Layout STL](parts/oobb_part_holder_bearing_6810_bearing_size_7_width_5_height_15_depth/3dpr.stl) · [Printer project](parts/oobb_part_holder_bearing_6810_bearing_size_7_width_5_height_15_depth/working.3mf) · [Plate assignments](parts/oobb_part_holder_bearing_6810_bearing_size_7_width_5_height_15_depth/plates.yaml) · [Assembly PDF](parts/oobb_part_holder_bearing_6810_bearing_size_7_width_5_height_15_depth/assembly/assembly_instructions.pdf) · [First of 4 indexed pieces](parts/oobb_part_holder_bearing_6810_bearing_size_7_width_5_height_15_depth/part_1/)

## Rebuild the documentation

Edit the full-ID YAML in `config/part_details/` and preserve its taxonomy.

Edit [working_ai.yaml](working_ai.yaml) for descriptions, links and individual design notes. The [templates](showcase/templates/) control the layout. Install the documentation dependencies with `python -m pip install -r showcase/requirements.txt`.

Each design has its own `parts/<full-id>/README_AI.md`. Run `python working_showcase.py` to refresh the workshop sections and `python working_showcase.py --check` to detect drift. Run `python working_showcase.py --render` to rebuild the [Blender scene](showcase/workshop.blend).
<!-- workshop:end -->

Edit one [design definition](config/part_details/) and retain its full taxonomy ID. Plate order is explicit. The nested design uses the ordered bearing sizes to recompute its joining positions. Run `python action_make_all.py` to populate, materialise and rebuild. Run `python action_generate_readmes.py` only when geometry, poses and cached assembly renders still match. Check the individual and combined projects with `python working_3mf.py --slice` after printer changes. See [build notes](CATALOGUE_BUILD.md) for verification.
