"""Authored illustrated sequences for the two bevel-bearing corners.

Fastener illustrations use the documented hole centres and nominal BOM sizes;
physical fit and fastener clearances still require a real assembly check.
"""
from collections import Counter
import hashlib
import json
import math
from pathlib import Path
import trimesh
import assembly
import working_scad

ROOT = Path(__file__).resolve().parent
TOOLS = ROOT / "components/bearing_book"
CACHE = ROOT / "build/bearing_books"
REPO = "https://github.com/oomlout/oomlout_oobb_part_holder_bearing_version_5"


def prepare(folder, part):
    detail = part["oobb_details"]
    size = str(detail["bearing_size"])
    c = json.loads((ROOT / "examples" / f"corner_{size}" / "layout.json").read_bytes())
    manifest, original = assembly.inventory(part, folder)
    rows = {row["key"]: row for row in manifest["bom"] if row["kind"] in ("Print", "Hardware")}
    objects = []
    def add(mesh, key, offset, role):
        objects.append(dict(mesh=mesh, key=key, explode=offset, role=role))
    expected = ["frame", "frame", "hub", "hub", "bearing", "gear", "hub", "hub", "bearing", "gear"]
    if [o["role"] for o in original] != expected:
        raise ValueError(f"Unexpected corner components: {folder.name}")
    for i, obj in enumerate(original):
        offset = obj["explode"]
        if obj["role"] == "bearing": offset = [0,0,20] if i == 4 else [20,0,0]
        if obj["role"] == "gear": offset = [0,0,30] if i == 5 else [30,0,0]
        add(obj["mesh"], obj["role"], offset, obj["role"])
    def place_axis(mesh, local, axis, delta):
        mesh = assembly.transform(mesh, local)
        if axis:
            matrix = trimesh.transformations.rotation_matrix(math.pi/2, [0,1,0]) @ trimesh.transformations.rotation_matrix(math.pi/c["gear_teeth"], [0,0,1])
            mesh.apply_transform(matrix)
            delta = (matrix[:3,:3] @ delta).tolist()
        mesh.apply_translation([-c["distance"],0,0] if axis else [0,0,-c["distance"]])
        return mesh, delta
    def axis_add(mesh, key, local, axis, offset):
        mesh, offset = place_axis(mesh, local, axis, offset)
        add(mesh,key,offset,"hardware")
    dims = assembly.oomp_bom.load()
    nut3 = dims["hardware_nut_m3"]["dimensions"]
    def nut(thread):
        d = dims["hardware_nut_"+thread]["dimensions"]
        return assembly.ring(int(thread[1:])/2, d["across_flats_mm"]/math.sqrt(3), d["height_mm"], 6)
    hub = dict(c["hub_source"])
    working_scad.define_bearing_dimensions(**hub)
    joining = [j for j in working_scad.get_mounting_layout(**hub)["joining"] if j["inner_joining"]]
    if len(joining) != 2: raise ValueError("Expected two joining holes per hub")
    for axis in range(2):
        for j in joining:
            face = -1 if j.get("screw_face",0) == 180 else 1
            screw = assembly.screw_mesh(assembly.joining_screw_length(c["depth"]))
            if face < 0: screw = assembly.transform(screw, axis=(0,1,0), angle=math.pi)
            axis_add(screw,"hub_screws",[j["screw_x"],j["screw_y"],face*c["depth"]/2],axis,[0,0,face*22])
            axis_add(nut("m3"),"hub_nuts",[j["screw_x"],j["screw_y"],-face*(c["depth"]/2-1.2)],axis,[0,0,-face*22])
    D = c["distance"]
    for x,z in [(-D,-D),(c["mounting_row"]-7.5,-D),(-D,c["mounting_row"]-7.5)]:
        screw = assembly.transform(assembly.screw_mesh(28,True),axis=(1,0,0),angle=-math.pi/2)
        add(assembly.transform(screw,(x,12.5,z)),"seam",[0,24,0],"hardware")
        n = assembly.transform(nut("m3"),axis=(1,0,0),angle=-math.pi/2)
        add(assembly.transform(n,(x,-11.3,z)),"seam_nuts",[0,-24,0],"hardware")
    thread = "m3" if size == "6704" else "m6"
    washer = dims["hardware_washer_"+thread]["dimensions"]
    inner = washer["hole_diameter_mm"]
    outer = washer["outer_diameter_mm"]
    thickness = washer["height_mm"]
    if not all((inner,outer,thickness)): raise ValueError(f"Missing washer dimensions: {thread}")
    gear_z = c["distance"] - c["apex"]
    for axis in range(2):
        for x,y in c["gear_mounts"]:
            if thread == "m3":
                screw = assembly.screw_mesh(33,True)
                length = 30
            else:
                record = dims["hardware_set_screw_m6_45_mm_length"]["dimensions"]
                length = record["length_mm"]
                shaft = assembly.transform(trimesh.creation.cylinder(radius=3,height=length,sections=24),(0,0,-length/2))
                head = assembly.transform(trimesh.creation.cylinder(radius=record["across_flats_mm"]/math.sqrt(3),height=record["head_height_mm"],sections=6),(0,0,record["head_height_mm"]/2))
                screw = trimesh.util.concatenate([shaft,head])
            head_z = gear_z + c["gear_depth"]/2
            axis_add(screw,"gear_screws",[x,y,head_z],axis,[0,0,38])
            axis_add(nut(thread),"gear_nuts",[x,y,-c["depth"]/2+1.2],axis,[0,0,-26])
            for z, offset in [(head_z-thickness/2,34),(-c["depth"]/2+1.2+thickness, -22)]:
                axis_add(assembly.ring(inner/2,outer/2,thickness),"gear_washers",[x,y,z],axis,[0,0,offset])
    counts=Counter(o["key"] for o in objects)
    for key,row in rows.items():
        if counts[key] != row["quantity"]:raise ValueError(f"Corner inventory mismatch: {key}: {counts[key]}/{row['quantity']}")
    stages = [[2,4,6,8], [3,7]+[i for i,o in enumerate(objects) if o["key"] in ("hub_screws","hub_nuts")],
              [0,1]+[i for i,o in enumerate(objects) if o["key"] in ("seam","seam_nuts")],
              [5,9]+[i for i,o in enumerate(objects) if o["key"] in ("gear_screws","gear_nuts","gear_washers")]]
    actions = ["Fit one outer hub disc into each bearing.",
               "Add the gear-facing hub discs and join each hub with two countersunk screws and nuts.",
               "Capture both bearing units between the corner halves; fit the seam screws and nuts.",
               "Bolt the matching bevel gears to their stand-offs. Mesh them and check free movement."]
    work=CACHE/folder.name;work.mkdir(parents=True,exist_ok=True)
    output=folder/"assembly";raw=output/"render/raw";raw.mkdir(parents=True,exist_ok=True)
    paths=[]
    for i,obj in enumerate(objects):
        path=work/f"object_{i:02d}.stl";obj["mesh"].export(path)
        role=obj["role"];paths.append([str(path.resolve()),"teal" if role=="frame" else "black" if role in ("hub","gear") else "steel",[0,0,0],[0,0,0]])
    jobs=[]
    def job(name, indices, introduced=()):
        entries=[]
        for i in indices:
            item=list(paths[i])
            if i in introduced:item[2]=[1.35*v for v in objects[i]["explode"]]
            entries.append(item)
        jobs.append(dict(target=str((raw/name).resolve()),objects=entries,eye=[1.15,-1.55,1.35],size=820))
    steps=[];cumulative=[]
    for number,(indices,action) in enumerate(zip(stages,actions),1):
        cumulative.extend(indices);group=Counter(objects[i]["key"] for i in indices)
        if len(group)>4:raise ValueError("Too many part types in a corner panel")
        steps.append(dict(key=f"step_{number:02d}",title=action,action=action,loose_parts=dict(group)))
        job(f"step_{number:02d}.png",cumulative,() if number==1 else indices)
    job("book_cover.png",cumulative)
    for key in rows:job(f"part_{key}.png",[next(i for i,o in enumerate(objects) if o["key"]==key)])
    names={"frame":"Corner half","hub":"Hub disc","gear":f"{c['gear_teeth']}-tooth gear","bearing":f"{size} bearing",
           "seam":"M3 × 25 socket screw","seam_nuts":"M3 nut","hub_screws":f"M3 × {assembly.joining_screw_length(c['depth'])} countersunk screw",
           "hub_nuts":"M3 nut","gear_screws":("M3 × 30 socket screw" if thread=="m3" else "M6 × 45 hex screw"),
           "gear_nuts":thread.upper()+" nut","gear_washers":thread.upper()+" washer"}
    verified=json.loads((ROOT/"source_file/assembly_oomp_remote_checks.json").read_bytes())
    bearings=json.loads((ROOT/"source_file/bearing_links_verified.json").read_bytes())
    short_checks=json.loads((ROOT/"source_file/oomlt_links_verified.json").read_bytes())
    parts={}
    for key,row in rows.items():
        item=dict(key=key,id=row["oomp_id"],name=names[key],quantity=row["quantity"])
        if row["kind"]!="Print" and row.get("oomp_code"):
            check=short_checks.get(row["oomp_code"],{})
            if check.get("id")!=row["oomp_id"] or check.get("status")!=200 or not check.get("identity_present"):
                raise ValueError(f"Verify the OOMP short link for {row['oomp_id']}")
            item["md5"]=hashlib.md5(row["oomp_id"].encode()).hexdigest();item["md5_6_alpha"]=row["oomp_code"]
            item["short_url"]="https://oom.lt/a/"+row["oomp_code"]
            if row["oomp_id"] in verified or bearings.get(row["oomp_id"],{}).get("status")==200:item["identity_source"]=row["github"]
        parts[key]=item
    introduced=Counter()
    for step in steps:introduced.update(step["loose_parts"])
    expected=Counter({key:value["quantity"] for key,value in parts.items()})
    if introduced!=expected or sorted(i for group in stages for i in group)!=list(range(len(objects))):
        raise ValueError(f"Corner steps do not reconcile with the physical inventory: {folder.name}")
    book=dict(cover_title=f"{size} bevel corner",cover_subtitle=f"{c['gear_teeth']}-tooth matched pair / 90°",
              logo_svg="source_file/assembly/oomlout-logo.svg",logo_symbol_subpaths=3,project_url=REPO,project_name=folder.name,
              details_title="Print and assembly",details=[*actions,"Fastener illustrations use nominal shapes and suggested lengths; check protrusion and fit.",
              "Support the gear-facing hub lip locally. Physical fit and load testing remain unverified.","AI-generated CAD images and instructions. Errors possible."],
              summary_title="Printed pieces",hardware_title="Bearings and hardware",summary_step=True,summary_view="book_cover",signature_pages=4,
              viewer_layout="a4-landscape-four-step",viewer_start="page-01")
    sources=dict(manifest["sources"])
    for path in [ROOT/"working_books.py",ROOT/"corner_books.py",ROOT/"source_file/assembly/oomlout-logo.svg",ROOT/"source_file/oomlt_links_verified.json",ROOT/"source_file/bearing_links_verified.json",ROOT/"source_file/assembly_oomp_remote_checks.json",*(TOOLS/name for name in ("render.py","style.json","assembly_booklet.py","assembly_book_sheets.py","assembly_book_pages.py","assembly_viewer.py","assembly_viewer.html","layout.py"))]:
        sources[path.relative_to(ROOT).as_posix()]=hashlib.sha256(path.read_bytes()).hexdigest()
    data=dict(style=json.loads((TOOLS/"style.json").read_bytes()),parts=parts,source_hashes=sources,printed_keys=[k for k,r in rows.items() if r["kind"]=="Print"],
              configuration_title=f"{size} bevel corner",steps=steps,physical_item_count=sum(x["quantity"] for x in parts.values()),
              source_sha256=hashlib.sha256((folder/"3dpr.stl").read_bytes()).hexdigest(),book=book)
    return output,data,jobs
