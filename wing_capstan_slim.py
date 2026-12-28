import math
from build123d import *

repo = "/Users/kyawlinnkhant/.gemini/antigravity/scratch/crotech-alatus"
housing_asm = import_step(f"{repo}/housing_slim_assembly.step")
housing_solids = housing_asm.solids()

# U-Groove Capstan Drive with Open Rim Knot-Slots (symmetric about y_c=47.10 mm)
y_shaft, z_shaft = 32.70, 6.50
y_stud, z_stud = 61.50, 6.50
span_y = y_stud - y_shaft

flange_out_w = 1.20
flange_in_w = 0.80
groove_w = 1.60       # 1.60 mm U-groove for 0.30 mm Dyneema line
pulley_w = 4.20       # 0.40 rim | 1.30 V1 | 0.80 square divider | 1.30 V2 | 0.40 rim
x_pulley_r = -16.60
x_pulley_l = x_pulley_r - pulley_w    # -20.80
x_pulley_c = x_pulley_l + pulley_w / 2.0  # -18.70

r_groove = 4.00       # 8.00 mm U-groove root diameter
r_flange = 5.20       # 10.40 mm flange OD
hub_len = 10.00       # 10.00 mm hub with 7.2 x 7.2 mm socket for the 7 mm magnet cube (X = -20.80 .. -30.80)
x_hub_end = x_pulley_l - hub_len      # -30.80

def build_capstan_pulley(y_c, z_c, bore_r=0.0, is_stud=False):
    with BuildPart() as bp:
        # Twin 45-deg V-grooves with thick 0.80 mm square center separator (X = -20.80 .. -16.60)
        # 0.40 rim | 1.30 V-groove 1 | 0.80 square divider | 1.30 V-groove 2 | 0.40 rim = 4.20 mm
        r_vroot = 4.55
        with Locations((-20.60, y_c, z_c)):
            Cylinder(radius=r_flange, height=0.40, rotation=(0, 90, 0))
        with Locations((-20.075, y_c, z_c)):
            Cone(bottom_radius=r_flange, top_radius=r_vroot, height=0.65, rotation=(0, 90, 0))
        with Locations((-19.425, y_c, z_c)):
            Cone(bottom_radius=r_vroot, top_radius=r_flange, height=0.65, rotation=(0, 90, 0))
        with Locations((-18.70, y_c, z_c)):
            Cylinder(radius=r_flange, height=0.80, rotation=(0, 90, 0))
        with Locations((-17.975, y_c, z_c)):
            Cone(bottom_radius=r_flange, top_radius=r_vroot, height=0.65, rotation=(0, 90, 0))
        with Locations((-17.325, y_c, z_c)):
            Cone(bottom_radius=r_vroot, top_radius=r_flange, height=0.65, rotation=(0, 90, 0))
        with Locations((-16.80, y_c, z_c)):
            Cylinder(radius=r_flange, height=0.40, rotation=(0, 90, 0))

        # Wing hub extension (X = -30.80 .. -20.80): 12.40 x 9.60 mm rounded-square housing (2.60 mm side walls for blind 6.2 mm pockets)
        with BuildSketch(Plane.YZ.offset(x_hub_end)):
            with Locations((y_c, z_c)):
                RectangleRounded(12.40, 9.60, 1.50)
        extrude(amount=hub_len)

        if not is_stud:
            if bore_r > 0.0:
                bore_start = x_pulley_r + 0.2
                bore_end = x_pulley_l - 0.7
                with Locations(((bore_start + bore_end) / 2.0, y_c, z_c)):
                    Cylinder(radius=bore_r, height=bore_start - bore_end, rotation=(0, 90, 0), mode=Mode.SUBTRACT)
        else:
            # Inner-race spacer collar (X=-16.60..-16.46, R=2.10 mm, presses against MR63ZZ inner race at X=-16.45)
            with Locations(((-16.60 + -16.46) / 2.0, y_c, z_c)):
                Cylinder(radius=2.10, height=0.14, rotation=(0, 90, 0))
            # 2.70 mm self-tapping M3 pilot bore (R=1.35) stopping at X=-21.00 (clear of square socket)
            with Locations(((-21.0 + -16.0) / 2.0, y_c, z_c)):
                Cylinder(radius=1.35, height=5.2, rotation=(0, 90, 0), mode=Mode.SUBTRACT)

        # Top-facing (+Z) 7.20 x 7.20 mm square socket + blind 6.20 mm round magnet pockets on inner left (-Y) & inner right (+Y) walls
        x_hub_c = (x_hub_end + x_pulley_l) / 2.0
        with Locations((x_hub_c, y_c, (4.30 + 11.60) / 2.0)):
            Box(7.20, 7.20, 7.30, mode=Mode.SUBTRACT)
        with Locations((x_hub_c, y_c, 7.80)):
            Cylinder(radius=3.10, height=10.80, rotation=(90, 0, 0), mode=Mode.SUBTRACT)

        # See-through 1.60 mm hole (R=0.80) drilling along Y below the V-groove roots (R_vroot=4.55)
        with Locations((x_pulley_c, y_c, z_c - 3.40)):
            Cylinder(radius=0.80, height=12.0, rotation=(90, 0, 0), mode=Mode.SUBTRACT)

    return bp.part.clean()

wing_shaft_pulley = build_capstan_pulley(y_shaft, z_shaft, bore_r=1.50, is_stud=False)
wing_shaft_pulley.label = "Wing_Shaft_Pulley"
wing_shaft_pulley.color = Color(0.85, 0.55, 0.20)

wing_stud_pulley = build_capstan_pulley(y_stud, z_stud, bore_r=0.0, is_stud=True)
wing_stud_pulley.label = "Wing_Stud_Pulley"
wing_stud_pulley.color = Color(0.35, 0.72, 0.85)

# MR63ZZ (3 x 6 x 2.5 mm) ball bearing pressed from -X against inner (+X) guard lip (X = -16.45 .. -14.00)
with BuildPart() as brg_bp:
    with Locations(((-16.45 + -14.00) / 2.0, y_stud, z_stud)):
        Cylinder(radius=3.00, height=2.45, rotation=(0, 90, 0))
        Cylinder(radius=1.50, height=2.70, rotation=(0, 90, 0), mode=Mode.SUBTRACT)
mr63_bearing = brg_bp.part.clean()
mr63_bearing.label = "MR63ZZ_Bearing_3x6x2.5"
mr63_bearing.color = Color(0.65, 0.68, 0.72)

# M3 x 8 mm low-profile screw inserted from inside (+X) through MR63ZZ into Wing_Stud_Pulley (0.15 mm clear of Z=4.10 PCB)
with BuildPart() as bolt_bp:
    with Locations(((-13.55 + -11.95) / 2.0, y_stud, z_stud)):
        Cylinder(radius=2.25, height=1.6, rotation=(0, 90, 0))
    with Locations(((-20.8 + -13.55) / 2.0, y_stud, z_stud)):
        Cylinder(radius=1.48, height=7.25, rotation=(0, 90, 0))
m3_bolt = bolt_bp.part.clean()
m3_bolt.label = "Stud_M3_Axle_Bolt"
m3_bolt.color = Color(0.75, 0.78, 0.82)

# Visual 0.35 mm Figure-8 Dyneema line (2 neat rows on the R = 5.20 mm solid drum)
r_eff = r_flange + 0.18
theta_c = math.asin(2.0 * r_eff / span_y)
with BuildPart() as dc_bp:
    p_a = (y_shaft + r_eff * math.sin(theta_c), z_shaft + r_eff * math.cos(theta_c))
    p_b = (y_stud - r_eff * math.sin(theta_c), z_stud - r_eff * math.cos(theta_c))
    d1 = math.hypot(p_b[0] - p_a[0], p_b[1] - p_a[1])
    a1 = math.degrees(math.atan2(p_b[1] - p_a[1], p_b[0] - p_a[0]))
    for row_x in (x_pulley_c + 0.65, x_pulley_c - 0.65):
        with BuildSketch(Plane.YZ.offset(row_x - 0.18)):
            with Locations(((p_a[0] + p_b[0]) / 2.0, (p_a[1] + p_b[1]) / 2.0)):
                Rectangle(d1, 0.35, rotation=a1)
        extrude(amount=0.35)
        with BuildSketch(Plane.YZ.offset(row_x - 0.18)):
            with Locations(((p_a[0] + p_b[0]) / 2.0, (p_a[1] + p_b[1]) / 2.0)):
                Rectangle(d1, 0.35, rotation=-a1)
        extrude(amount=0.35)
        for yc in (y_shaft, y_stud):
            with Locations((row_x, yc, z_shaft)):
                Cylinder(radius=r_eff + 0.18, height=0.38, rotation=(0, 90, 0))
                Cylinder(radius=r_flange + 0.01, height=0.45, rotation=(0, 90, 0), mode=Mode.SUBTRACT)
dyneema_cord = dc_bp.part.clean()
dyneema_cord.label = "Dyneema_Figure8_Line"
dyneema_cord.color = Color(0.15, 0.75, 0.85)

export_step(wing_shaft_pulley, f"{repo}/wing_shaft_pulley_slim.step")
export_stl(wing_shaft_pulley, f"{repo}/wing_shaft_pulley_slim.stl")
export_step(wing_stud_pulley, f"{repo}/wing_stud_pulley_slim.step")
export_stl(wing_stud_pulley, f"{repo}/wing_stud_pulley_slim.stl")

cube = import_step(f"{repo}/square_cube.step").solids()[0]
cube_shaft = cube.located(Location((-25.80, y_shaft, 7.80)))
cube_shaft.label = "Shaft_Magnet_Cube_7mm"
cube_shaft.color = Color(0.85, 0.25, 0.25)

cube_stud = cube.located(Location((-25.80, y_stud, 7.80)))
cube_stud.label = "Stud_Magnet_Cube_7mm"
cube_stud.color = Color(0.85, 0.25, 0.25)

capstan_parts = [wing_shaft_pulley, wing_stud_pulley, mr63_bearing, m3_bolt, cube_shaft, cube_stud]
top_lid = housing_solids[1]
top_lid.label = "Housing_Slim_Top"
top_lid.color = Color(0.55, 0.58, 0.62)
export_step(Compound(children=[top_lid] + capstan_parts), f"{repo}/capstan_top_lid_fit.step")

result = Compound(children=housing_solids + capstan_parts)
