"""Arrange this project in millimetres. The studio supplies the Blender primitives."""
PART = ROOT / "parts" / "oobb_part_holder_bearing_6810_bearing_size_7_width_5_height_15_depth"


def arrange(**kwargs):
    bench(235,-7.5)
    for j in range(4):
        mesh(ROOT/f"build/showcase/{j}.stl","black" if j in (1,3) else "teal")
    hardware("bearing6810",(0,0,-3.5),shade=None)
    disc("Output flange","steel",(0,0,10.5),19,6,bevel=.7)
    disc("Shaft","steel",(0,0,30),6,38,bevel=.6)
    disc("Coupling","black",(0,0,43),12,12,bevel=1)

    camera(218,(0,0,15),(.62,-1.18,.97))
