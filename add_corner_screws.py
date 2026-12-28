from build123d import *

repo = "/Users/kyawlinnkhant/.gemini/antigravity/scratch/crotech-alatus"

# 2 M2 countersunk corner screw locations on +X side only (flush inside outer walls)
screw_pts = [
    (13.35, 12.15),
    (13.35, 82.15),
]

# 1. Drill 4x M2 countersunk clearance holes (2.20 mm thru, 3.80 mm CSK) in Housing_Slim_Top_With_Round_Cover_Btm
top_part = import_step(f"{repo}/housing_slim_top_with_cover_btm.step").solids()[0]
with BuildPart() as top_bp:
    add(top_part)
    for sx, sy in screw_pts:
        with Locations((sx, sy, 12.15)):
            Cylinder(radius=1.10, height=2.0, mode=Mode.SUBTRACT)
        with Locations((sx, sy, 12.70 - 0.45)):
            Cone(bottom_radius=1.10, top_radius=1.90, height=0.95, mode=Mode.SUBTRACT)
top_screwed = top_bp.part.clean()
top_screwed.label = "Housing_Slim_Top_With_Round_Cover_Btm"
top_screwed.color = Color(0.25, 0.55, 0.85)

# 2. Add 4x matching corner screw bosses (R=1.80 mm) + 1.70 mm M2 pilot holes to Housing_Slim_Btm
btm_part = import_step(f"{repo}/housing_slim_btm.step").solids()[0]
with BuildPart() as btm_bp:
    add(btm_part)
    # -Y corner boss (13.35, 12.15): full height Z=1.30..11.55 (0.05 mm clear of 11.50 LiPo)
    with Locations((13.35, 12.15, (1.30 + 11.55) / 2.0)):
        Cylinder(radius=1.80, height=11.55 - 1.30)
    with Locations((13.35, 12.15, (5.50 + 11.60) / 2.0)):
        Cylinder(radius=0.85, height=6.20, mode=Mode.SUBTRACT)

    # +Y corner boss (13.35, 82.15): Z=4.30..11.55 (0.20 mm clear above Z=4.10 PCB, clear of USB-C)
    with Locations((13.35, 82.15, (4.30 + 11.55) / 2.0)):
        Cylinder(radius=1.80, height=11.55 - 4.30)
    with Locations((13.35, 82.15, (5.50 + 11.60) / 2.0)):
        Cylinder(radius=0.85, height=6.20, mode=Mode.SUBTRACT)

btm_screwed = btm_bp.part.clean()
btm_screwed.label = "Housing_Slim_Btm"
btm_screwed.color = Color(0.22, 0.25, 0.30)

export_step(btm_screwed, f"{repo}/housing_slim_btm.step")
export_stl(btm_screwed, f"{repo}/housing_slim_btm.stl")

result = top_screwed
