from build123d import *

repo = "/Users/kyawlinnkhant/.gemini/antigravity/scratch/crotech-alatus"

def drop_to_bed(part, x_target, y_target):
    bb = part.bounding_box()
    cx = (bb.min.X + bb.max.X) / 2.0
    cy = (bb.min.Y + bb.max.Y) / 2.0
    return part.moved(Location((x_target - cx, y_target - cy, -bb.min.Z)))

# 1. Housing_Slim_Btm: upright (+Z up) so 1.15 mm C-clip pockets print cleanly
btm = import_step(f"{repo}/housing_slim_btm.step").solids()[0]
btm.label = "Housing_Slim_Btm"
btm.color = Color(0.22, 0.25, 0.30)
btm_bed = drop_to_bed(btm, -45.0, 0.0)

# 2. Housing_Slim_Top: flipped 180 deg around Y so flat top plate rests on Z=0 bed
top = import_step(f"{repo}/housing_slim_top.step").solids()[0]
top_rot = top.moved(Location((0, 0, 0), (0, 180, 0)))
top_rot.label = "Housing_Slim_Top"
top_rot.color = Color(0.45, 0.65, 0.85)
top_bed = drop_to_bed(top_rot, -5.0, 0.0)

# 3. Wing_Shaft_Pulley: flat horizontally (0 deg) so hub rests flat on bed and 7.2x7.2 socket faces +Z up
p_shaft = import_step(f"{repo}/wing_shaft_pulley_slim.step").solids()[0]
p_shaft.label = "Wing_Shaft_Pulley"
p_shaft.color = Color(0.85, 0.55, 0.20)
p_shaft_bed = drop_to_bed(p_shaft, 28.0, -18.0)

# 4. Wing_Stud_Pulley: flat horizontally (0 deg) so hub rests flat on bed and 7.2x7.2 socket faces +Z up
p_stud = import_step(f"{repo}/wing_stud_pulley_slim.step").solids()[0]
p_stud.label = "Wing_Stud_Pulley"
p_stud.color = Color(0.35, 0.72, 0.85)
p_stud_bed = drop_to_bed(p_stud, 28.0, 18.0)

# 5 & 6. Two Wing-Mount Studs (square_cube.step): flat on -Y side (90 deg around X) for zero-support 25 deg fin
cube = import_step(f"{repo}/square_cube.step").solids()[0]
cube_rot = cube.moved(Location((0, 0, 0), (90, 0, 0)))

cube1 = cube_rot.moved(Location((0, 0, 0)))
cube1.label = "Shaft_Magnet_Cube_7mm"
cube1.color = Color(0.85, 0.25, 0.25)
cube1_bed = drop_to_bed(cube1, 55.0, -18.0)

cube2 = cube_rot.moved(Location((0, 0, 0)))
cube2.label = "Stud_Magnet_Cube_7mm"
cube2.color = Color(0.85, 0.25, 0.25)
cube2_bed = drop_to_bed(cube2, 55.0, 18.0)

result = Compound(children=[btm_bed, top_bed, p_shaft_bed, p_stud_bed, cube1_bed, cube2_bed])
