"""Rebuild the positioned scene geometry in build/showcase."""
import sys
from pathlib import Path
root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root))
part_id = "oobb_part_holder_bearing_6810_bearing_size_7_width_5_height_15_depth"
folder = root / "parts"/part_id
cache = root/"build/showcase"
cache.mkdir(parents=True,exist_ok=True)
import catalogue
from assembly import inventory
part = next(d for f,d in catalogue.records() if f==folder)
manifest, objects = inventory(part,folder)
for i,item in enumerate(objects):
    item["mesh"].export(cache/(str(i)+".stl"))
