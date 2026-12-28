from build123d import *

repo = "/Users/kyawlinnkhant/.gemini/antigravity/scratch/crotech-alatus"
asm = import_step(f"{repo}/butterfly_slim_capstan_top_motor.step")
all_solids = list(asm.solids())

top_lid = import_step(f"{repo}/housing_slim_top.step").solids()[0]
other_solids = all_solids[1:]

y_shaft = 32.70
y_stud = 61.50
z_axis = 6.50

r_in = 7.60
wall_t = 1.40
r_out = r_in + wall_t   # 9.00 mm (Z = -2.50 .. 15.50 mm)

x_end = -22.50          # smooth flat outer -X face (1.60 mm end wall, no protruding bump)
x_wall_in = -20.90
x_in = -15.35

def build_stadium_shell(z_half):
    """Build full 360-deg rounded stadium shroud around both capstan axes, then slice at Z=z_axis."""
    with BuildPart(mode=Mode.PRIVATE) as sh:
        with BuildSketch(Plane.YZ.offset(x_end)):
            with Locations((y_shaft, z_axis), (y_stud, z_axis)):
                Circle(r_out)
            with Locations(((y_shaft + y_stud) / 2.0, z_axis)):
                Rectangle(y_stud - y_shaft, 2 * r_out)
        extrude(amount=x_in - x_end)

        with BuildSketch(Plane.YZ.offset(x_wall_in)):
            with Locations((y_shaft, z_axis), (y_stud, z_axis)):
                Circle(r_in)
            with Locations(((y_shaft + y_stud) / 2.0, z_axis)):
                Rectangle(y_stud - y_shaft, 2 * r_in)
        extrude(amount=x_in - x_wall_in + 0.5, mode=Mode.SUBTRACT)

        for yc in (y_shaft, y_stud):
            with Locations(((x_end + x_wall_in) / 2.0, yc, z_axis)):
                Cylinder(radius=r_in, height=(x_wall_in - x_end) + 0.6, rotation=(0, 90, 0), mode=Mode.SUBTRACT)

        if z_half < 0:
            with Locations(((x_end + x_in) / 2.0, (y_shaft + y_stud) / 2.0, z_axis + 15.0)):
                Box(20.0, 60.0, 30.0, mode=Mode.SUBTRACT)
        else:
            with Locations(((x_end + x_in) / 2.0, (y_shaft + y_stud) / 2.0, z_axis - 15.0)):
                Box(20.0, 60.0, 30.0, mode=Mode.SUBTRACT)
    return sh.part

x_snap_c = (x_end + x_in) / 2.0   # -18.775 mm
snap_w = 2.80
slot_w = 0.60
arm_t = 0.90
barb_out = 0.35
z_arm_root = 11.50
z_arm_tip = 3.50
z_barb_shelf = 4.60

# --- PART 1: Round Bottom Half fused to Housing_Slim_Top ---
btm_shell = build_stadium_shell(-1)
with BuildPart() as btm_attach_bp:
    add(btm_shell)
    # Close the +X back face of the lower stadium shroud (X=-16.55..-15.35, Z=-2.50..1.80) so the left plane meets the cover bottom cleanly
    with BuildPart(mode=Mode.PRIVATE) as back_fill_bp:
        with BuildSketch(Plane.YZ.offset(-16.55)):
            with Locations((y_shaft, z_axis), (y_stud, z_axis)):
                Circle(r_out)
            with Locations(((y_shaft + y_stud) / 2.0, z_axis)):
                Rectangle(y_stud - y_shaft, 2 * r_out)
        extrude(amount=1.20)
        with Locations(((-16.55 + -15.35) / 2.0, (y_shaft + y_stud) / 2.0, 1.80 + 15.0)):
            Box(2.0, 60.0, 30.0, mode=Mode.SUBTRACT)
    add(back_fill_bp.part)

    # Continuous full-length lower seal (Y=24.5..69.7, Z=1.40..3.20) fusing into Housing_Slim_Top's -X wall
    with Locations(((-15.40 + -14.80) / 2.0, (24.50 + 69.70) / 2.0, (1.40 + 3.20) / 2.0)):
        Box(0.60, 69.70 - 24.50, 3.20 - 1.40)
    with Locations(((-15.40 + -13.80) / 2.0, (39.20 + 57.20) / 2.0, (1.50 + 6.50) / 2.0)):
        Box(1.60, 57.20 - 39.20, 6.50 - 1.50)
    for y_rib in (25.50, 68.70):
        with Locations(((-15.40 + -13.80) / 2.0, y_rib, (1.50 + 11.60) / 2.0)):
            Box(1.60, 2.00, 11.60 - 1.50)

    # Smooth flat -X alignment pocket (inside 1.60 mm end wall, zero external bump)
    with Locations(((-21.95 + -20.90) / 2.0, (y_shaft + y_stud) / 2.0, z_axis - 0.85)):
        Box(1.05, 4.40, 1.80, mode=Mode.SUBTRACT)

    for sign, y_wall_in in ((-1, y_shaft - r_in), (1, y_stud + r_in)):
        y_win_c = y_wall_in + sign * (wall_t / 2.0)
        with Locations((x_snap_c, y_win_c, (3.20 + z_barb_shelf + 0.15) / 2.0)):
            Box(snap_w + 0.50, wall_t + 0.60, (z_barb_shelf + 0.15) - 3.20, mode=Mode.SUBTRACT)
        with Locations((x_snap_c, y_wall_in - sign * 0.58, (3.20 + z_axis + 0.10) / 2.0)):
            Box(snap_w + 0.50, 1.35, (z_axis + 0.10) - 3.20, mode=Mode.SUBTRACT)

housing_top_with_cover_btm = (top_lid + btm_attach_bp.part).clean()
housing_top_with_cover_btm.label = "Housing_Slim_Top_With_Round_Cover_Btm"
housing_top_with_cover_btm.color = Color(0.25, 0.55, 0.85)

# --- PART 2: Unnotched Round Top Insert ---
top_shell = build_stadium_shell(+1)
with BuildPart() as top_insert_bp:
    add(top_shell)
    # Smooth flat -X face + sturdy 0.85 mm alignment pin
    with Locations(((-21.85 + -21.00) / 2.0, (y_shaft + y_stud) / 2.0, z_axis - 0.75)):
        Box(0.85, 4.10, 1.50)

    for sign, y_wall_in in ((-1, y_shaft - r_in), (1, y_stud + r_in)):
        for dx in (-(snap_w / 2.0 + slot_w / 2.0), snap_w / 2.0 + slot_w / 2.0):
            with Locations((x_snap_c + dx, y_wall_in + sign * (wall_t / 2.0), (z_axis + z_arm_root) / 2.0)):
                Box(slot_w, wall_t + 2.00, z_arm_root - z_axis, mode=Mode.SUBTRACT)
            with Locations((x_snap_c + dx, y_wall_in + sign * (wall_t / 2.0), z_arm_root)):
                Cylinder(radius=slot_w / 2.0, height=wall_t + 2.00, rotation=(90, 0, 0), mode=Mode.SUBTRACT)

        y_beam_c = y_wall_in - sign * (arm_t / 2.0 + 0.10)
        with Locations((x_snap_c, y_beam_c, (z_arm_tip + z_arm_root) / 2.0)):
            Box(snap_w, arm_t, z_arm_root - z_arm_tip)

        with BuildSketch(Plane.YZ.offset(x_snap_c - snap_w / 2.0)) as barb_sk:
            with BuildLine():
                y_in_b = y_beam_c + sign * (arm_t / 2.0)
                y_tip_b = y_in_b + sign * barb_out
                Polyline([
                    (y_in_b, z_arm_tip),
                    (y_in_b, z_barb_shelf),
                    (y_tip_b, z_barb_shelf),
                    (y_tip_b, 4.25),
                    (y_in_b, z_arm_tip),
                ])
            make_face()
        extrude(amount=snap_w)

cover_top_insert = top_insert_bp.part.clean()
cover_top_insert.label = "Round_Cover_Top_Insert"
cover_top_insert.color = Color(0.90, 0.55, 0.25, 0.85)

export_step(housing_top_with_cover_btm, f"{repo}/housing_slim_top_with_cover_btm.step")
export_stl(housing_top_with_cover_btm, f"{repo}/housing_slim_top_with_cover_btm.stl")

result = cover_top_insert
