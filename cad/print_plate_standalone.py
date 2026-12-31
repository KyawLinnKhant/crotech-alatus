from build123d import *

repo = "/Users/kyawlinnkhant/.gemini/antigravity/scratch/crotech-alatus/cad"

def drop_to_bed(part, x_target, y_target, label, color):
    bb = part.bounding_box()
    cx = (bb.min.X + bb.max.X) / 2.0
    cy = (bb.min.Y + bb.max.Y) / 2.0
    p = part.moved(Location((x_target - cx, y_target - cy, -bb.min.Z)))
    p.label = label
    p.color = color
    return p

# Row 1 (Y = -30 mm): Housing_Standalone_Btm, Hair_Clip_Magnetic_OnePiece, Housing_Standalone_Top
btm = import_step(f"{repo}/housing_standalone_btm.step").solids()[0]
p1 = drop_to_bed(btm, -55.0, -30.0, "1_Housing_Standalone_Btm", Color(0.22, 0.25, 0.30))

clip = import_step(f"{repo}/hair_clip_magnetic_one_piece.step").solids()[0]
clip_rot = clip.moved(Location((0, 0, 0), (0, -90, 0)))
p2 = drop_to_bed(clip_rot, -10.0, -30.0, "2_Hair_Clip_Magnetic_OnePiece", Color(0.55, 0.35, 0.75))

top = import_step(f"{repo}/housing_standalone_top.step").solids()[0]
top_rot = top.moved(Location((0, 0, 0), (0, 180, 0)))
p3 = drop_to_bed(top_rot, 35.0, -30.0, "3_Housing_Standalone_Top", Color(0.25, 0.55, 0.85))

# Row 2 (Y = +42 mm): Gear_Cover_1pc (flat -X face on bed, open cavity up), 4x Gears, 2x Wing_Hubs, SW1_Switch_Cap
cov = import_step(f"{repo}/gear_cover_1pc.step").solids()[0]
cov_rot = cov.moved(Location((0, 0, 0), (0, -90, 0)))
p4 = drop_to_bed(cov_rot, -65.0, 42.0, "4_Gear_Cover_1pc", Color(0.25, 0.55, 0.85))

g1 = import_step(f"{repo}/wing_shaft_gear_slim.step").solids()[0].moved(Location((0, 0, 0), (0, 90, 0)))
p5 = drop_to_bed(g1, -40.0, 42.0, "5_Wing_Shaft_Gear", Color(0.85, 0.55, 0.20))

g2 = import_step(f"{repo}/wing_idler_1_slim.step").solids()[0].moved(Location((0, 0, 0), (0, -90, 0)))
p6 = drop_to_bed(g2, -20.0, 42.0, "6_Wing_Idler_1", Color(0.60, 0.65, 0.70))

g3 = import_step(f"{repo}/wing_idler_2_slim.step").solids()[0].moved(Location((0, 0, 0), (0, -90, 0)))
p7 = drop_to_bed(g3, 0.0, 42.0, "7_Wing_Idler_2", Color(0.60, 0.65, 0.70))

g4 = import_step(f"{repo}/wing_stud_gear_slim.step").solids()[0].moved(Location((0, 0, 0), (0, 90, 0)))
p8 = drop_to_bed(g4, 20.0, 42.0, "8_Wing_Stud_Gear", Color(0.35, 0.72, 0.85))

h1 = import_step(f"{repo}/wing_hub_shaft.step").solids()[0]
p9 = drop_to_bed(h1, 42.0, 42.0, "9_Wing_Hub_Shaft", Color(0.85, 0.55, 0.20))

h2 = import_step(f"{repo}/wing_hub_stud.step").solids()[0]
p10 = drop_to_bed(h2, 64.0, 42.0, "10_Wing_Hub_Stud", Color(0.35, 0.72, 0.85))

cap = import_step(f"{repo}/sw1_switch_cap.step").solids()[0].moved(Location((0, 0, 0), (0, -90, 0)))
p11 = drop_to_bed(cap, 83.0, 42.0, "11_SW1_Switch_Cap", Color(0.90, 0.30, 0.30))

# Wing_With_Cube x2 (laid flat on 9.20 mm cube side)
wing_raw = import_stl(f"{repo}/wing_with_cube.stl")
w1 = Solid(Shell([wing_raw])).moved(Location((0, 0, 0), (90, 0, 0)))
p12 = drop_to_bed(w1, 78.0, -35.0, "12_Wing_With_Cube_Shaft", Color(0.85, 0.55, 0.20))
w2 = Solid(Shell([wing_raw])).moved(Location((0, 0, 0), (90, 0, 0)))
p13 = drop_to_bed(w2, 78.0, 2.0, "13_Wing_With_Cube_Stud", Color(0.35, 0.72, 0.85))

plate_parts = [p1, p2, p3, p4, p5, p6, p7, p8, p9, p10, p11, p12, p13]
plate = Compound(children=plate_parts)
export_step(plate, f"{repo}/bambu_x1c_standalone_plate.step")
export_stl(plate, f"{repo}/bambu_x1c_standalone_plate.stl")

bb = plate.bounding_box()
print(f"Plate footprint: {bb.max.X - bb.min.X:.1f} x {bb.max.Y - bb.min.Y:.1f} x {bb.max.Z - bb.min.Z:.1f} mm, parts={len(plate_parts)}")
