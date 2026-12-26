"""Map the production print coordinates back to the assembly inventory."""
from collections import Counter,defaultdict
import json
from pathlib import Path
import numpy as np
import trimesh
import yaml
from working_piece_views import DARK,LIGHT,view
import working_printed_pieces as printed
from working_3mf import components
import catalogue

ROOT=Path(__file__).resolve().parent


def physical(folder,detail):
    if "corner" in detail:
        for stem,role,plate in (("frame_negative","frame",1),("frame_positive","frame",1),
                                ("hub_outer","hub",2),("hub_gear","hub",2)):
            source=folder/("print_"+stem+".stl")
            bodies=sorted(components(source),key=lambda m:m.bounds[0,0])
            for i,mesh in enumerate(bodies,1):
                yield role,stem+(f"_{i}" if len(bodies)>1 else ""),mesh,plate,source
        source=ROOT/"examples"/("corner_"+str(detail["bearing_size"]))/"components/gear.stl"
        for i in (1,2):
            gear,=components(source)
            yield "gear",f"bevel_gear_{i}",gear,3,source
        return
    import assembly
    source=folder/"3dpr.stl"
    # Both routines split the same unmodified model. The inverse print transform
    # identifies which side of the bearing and which concentric ring each body serves.
    mapped=assembly.restore_print_mesh(source,detail)
    ordered=[]
    for body,(restored,role,shift) in zip(components(source),mapped,strict=True):
        if not np.isclose(restored.volume,body.volume,rtol=1e-7):
            raise ValueError(f"Print order changed for {folder.name}")
        ordered.append((shift[2],role,float(restored.bounds.mean(axis=0)[0]),body))
    counts=Counter((side,role) for side,role,_,_ in ordered)
    seen=Counter()
    for side,role,_,body in sorted(ordered,key=lambda row:row[:3]):
        seen[side,role]+=1
        suffix="" if counts[side,role]==1 else "_"+str(seen[side,role])
        prefix=("lower_" if side<0 else "upper_") if detail.get("split",True) else ""
        yield role,prefix+role+suffix,body,1,source


def export(folder,record):
    details=record["oobb_details"]
    inventory=json.loads((folder/"assembly.json").read_bytes())
    expected={row["key"]:row["quantity"] for row in inventory["bom"] if row["kind"]=="Print"}
    items=list(physical(folder,details))
    if Counter(entry[0] for entry in items)!=expected:
        raise ValueError(f"Check printed inventory at {folder}")
    if len(items)==1:
        return
    specs=[]
    for i,(key,role,mesh,plate,source) in enumerate(items,1):
        specs.append(dict(role=role,index=i,name=role.replace("_"," ").capitalize(),plate=plate))
    rows=printed.describe(folder,specs)
    for row,(key,role,mesh,plate,source) in zip(rows,items,strict=True):
        leaf=folder/row["folder"]
        leaf.mkdir(exist_ok=True)
        origin=mesh.bounds.mean(axis=0)
        origin[2]=mesh.bounds[0,2]
        mesh.apply_translation(-origin)
        mesh.export(leaf/"3dpr.stl")
        check=trimesh.load_mesh(leaf/"3dpr.stl")
        if not check.is_volume or not np.allclose(check.triangles,mesh.triangles,atol=.00001):
            raise ValueError(f"Changed geometry for {leaf}")
        row.update(bom_key=key,origin_mm=origin.tolist(),source=source.relative_to(ROOT).as_posix(),
                   source_sha256=printed.digest(source),stl_sha256=printed.digest(leaf/"3dpr.stl"))
        (leaf/"piece.yaml").write_text(yaml.safe_dump(row,sort_keys=False),encoding="utf-8")
        (leaf/"3dpr.scad").write_text('// Print coordinates in mm. Change the parent design to edit geometry.\nimport("3dpr.stl");\n',encoding="utf-8")
        view(objects=[(mesh,DARK if key=="frame" else LIGHT)],eye=(.52,.7,1.15),size=600,path=leaf/"3dpr.png")
    printed.write_exports(folder,rows)


def main(**kwargs):
    kwargs.setdefault("filter","")
    for folder,record in catalogue.records():
        if kwargs["filter"] in folder.name:
            export(folder,record)





def index_book(**kwargs):
    """Keep grouped quantities and link only the copies introduced at each operation."""
    folder=kwargs["folder"]
    data=kwargs["data"]
    url=catalogue.GITHUB+"/tree/main/parts/"+folder.name
    data["book"]["holder_url"]=url
    refs=defaultdict(list)
    if sum(data["parts"][k]["quantity"] for k in data["printed_keys"])==1:
        key,=data["printed_keys"]
        refs[key].append(dict(index=1,id=folder.name,url=url,name=data["parts"][key]["name"]))
    else:
        for row in json.loads((folder/"pieces.json").read_bytes()):
            if row["source_sha256"]!=printed.digest(ROOT/row["source"]):
                raise ValueError(f"Rebuild indexed pieces for {folder.name}")
            refs[row["bom_key"]].append(dict(index=row["index"],id=folder.name+"/"+row["folder"],
                name=row["name"],url=url+"/"+row["folder"],code=row["links"]["a"]))
    used=Counter()
    for key in data["printed_keys"]:
        data["parts"][key]["pieces"]=refs[key]
    for step in data["steps"]:
        step["pieces"]={}
        for key,count in step["loose_parts"].items():
            if key in refs:
                step["pieces"][key]=refs[key][used[key]:used[key]+count]
                used[key]+=count
    if used!={key:len(items) for key,items in refs.items()}:
        raise ValueError(f"Printed quantities mismatch for {folder.name}")
    for name in ("working_pieces.py","presentation/scripts/lib/assembly_offline.py",
                 "presentation/templates/assembly_page_viewer.html"):
        data["source_hashes"][name]=printed.digest(ROOT/name)


if __name__=="__main__":
    main()
