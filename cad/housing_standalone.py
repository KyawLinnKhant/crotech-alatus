from build123d import *
import math

repo = "/Users/kyawlinnkhant/.gemini/antigravity/scratch/crotech-alatus/cad"
components = import_step(f"{repo}/components_scene.step")

# Enclosure parameters (mm)
# Two-part split:
#   Part 1 (Housing_Standalone_Btm): Bottom + Front (-Y) + Back (+Y) + Right (+X)
#   Part 2 (Housing_Standalone_Top): Top (+Z) + Left (-X)
wall = 2.00
floor_t = 1.80
lid_t = 1.40

x_min_in = -14.80
x_max_in = 14.30
y_min_in = 17.50
y_max_in = 83.80

z_bot = 0.00
z_floor_top = z_bot + floor_t          # 1.80 mm (clears LiPo Z>=1.80 & N10 Z>=2.00)
z_rim = 14.90                          # 13.10 mm internal height (+0.50 mm for 2.55 mm magnet cap; clears LiPo Z<=14.55)
z_top = z_rim + lid_t                  # 15.80 mm total height
z_axis = 8.00                          # N10 motor shaft axis

outer_w = (x_max_in - x_min_in) + 2 * wall   # 33.10 mm
outer_l = (y_max_in - y_min_in) + 2 * wall   # 70.30 mm
x_c = (x_min_in + x_max_in) / 2.0            # -0.25 mm
y_c = (y_min_in + y_max_in) / 2.0            # 50.65 mm
y_c_mag = 50.50                              # Keep aligned with clip center magnet

screw_coords = [
    (-13.40, 12.30),
    (12.90, 12.30),
    (-13.40, 89.00),
    (12.90, 89.00),
]

# --- PART 1: BOTTOM + FRONT (-Y) + BACK (+Y) + RIGHT (+X) ---
with BuildPart() as btm_bp:
    with BuildSketch(Plane.XY.offset(z_bot)):
        with Locations((x_c, y_c)):
            RectangleRounded(outer_w, outer_l, 2.5)
    extrude(amount=z_rim - z_bot)

    with BuildSketch(Plane.XY.offset(z_floor_top)):
        with Locations((x_c, y_c)):
            RectangleRounded(x_max_in - x_min_in, y_max_in - y_min_in, 1.2)
    extrude(amount=z_rim - z_floor_top + 0.5, mode=Mode.SUBTRACT)

    # Open the -X (left) side above the floor between the -Y and +Y walls
    with Locations((x_min_in - wall / 2.0, y_c, (z_floor_top + z_rim + 0.5) / 2.0)):
        Box(wall + 1.0, y_max_in - y_min_in, (z_rim + 0.5) - z_floor_top, mode=Mode.SUBTRACT)

    # Lip step along -Y, +Y, and +X rim for lid registration (0.8 mm wide x 1.0 mm deep)
    with BuildSketch(Plane.XY.offset(z_rim - 1.0)):
        with Locations((x_c, y_c)):
            RectangleRounded(outer_w - wall, outer_l - wall, 1.8)
            RectangleRounded(x_max_in - x_min_in, y_max_in - y_min_in, 1.2, mode=Mode.SUBTRACT)
    extrude(amount=1.2, mode=Mode.SUBTRACT)

    # Raise battery-side floor (Y=17.50..24.30) to hexagon cap level (Z=2.55 mm)
    with Locations((x_c, (y_min_in + 24.30) / 2.0, (z_floor_top - 0.05 + 2.55) / 2.0)):
        Box(x_max_in - x_min_in, 24.30 - y_min_in, 2.55 - (z_floor_top - 0.05))

    # Combined LiPo-to-Motor bulkhead (single wall X=-13.80..11.60, Y=24.30..27.50, Z=1.80..12.50)
    with Locations(((-13.80 + 11.60) / 2.0, 25.90, (z_floor_top + 12.50) / 2.0)):
        Box(11.60 - (-13.80), 3.20, 12.50 - z_floor_top)
    # +X LiPo side stop (front half only Y=19.00..21.50; Y=21.50..24.00 open to floor for battery wire exit)
    with Locations((13.30, 20.25, (z_floor_top + 12.00) / 2.0)):
        Box(3.0, 2.5, 12.00 - z_floor_top)

    # N10 Motor rear wall (X=-13.80..11.60, Y=37.90..40.40, Z=1.80..12.50)
    with Locations(((-13.80 + 11.60) / 2.0, 39.15, (z_floor_top + 12.50) / 2.0)):
        Box(11.60 - (-13.80), 2.50, 12.50 - z_floor_top)

    # Inward +X motor end-stop clamps at X=8.60..11.60 (6.0 mm center gap Y=29.7..35.7 clears extruding circle & terminals)
    with Locations(((8.60 + 11.60) / 2.0, (27.50 + 29.70) / 2.0, (z_floor_top + 12.50) / 2.0)):
        Box(3.00, 2.20, 12.50 - z_floor_top)
    with Locations(((8.60 + 11.60) / 2.0, (35.70 + 37.90) / 2.0, (z_floor_top + 12.50) / 2.0)):
        Box(3.00, 2.20, 12.50 - z_floor_top)

    # Base C-clamp cradle for N10 motor can (X=-3.80..7.30, Z=1.80..8.00, open top & open circular end)
    cradle_blk = Pos((-3.80 + 7.30) / 2.0, 32.70, (z_floor_top + z_axis) / 2.0) * Box(7.30 - (-3.80), 12.6, z_axis - z_floor_top, mode=Mode.PRIVATE)
    cradle_bore = Pos((-3.80 + 7.30) / 2.0, 32.70, z_axis) * Rot(0, 90, 0) * Cylinder(radius=6.20, height=(7.30 - (-3.80)) + 0.4, mode=Mode.PRIVATE)
    insert(cradle_blk - cradle_bore)

    # PCB (X=-13.5..13.5, Y=45.2..82.2, Z=3.0..4.6) clean drop-in pocket (beefed up for printing)
    # Bottom support ledges (Z=1.80..2.90, 0.10 mm clearance below PCB)
    with Locations((0.0, 46.45, (z_floor_top + 2.90) / 2.0)):
        Box(26.0, 2.5, 2.90 - z_floor_top)
    with Locations((0.0, 80.95, (z_floor_top + 2.90) / 2.0)):
        Box(26.0, 2.5, 2.90 - z_floor_top)
    for sx in (-12.60, 12.60):
        with Locations((sx, 63.00, (z_floor_top + 2.90) / 2.0)):
            Box(2.4, 16.0, 2.90 - z_floor_top)

    # -Y front stop ribs (4.5 x 3.0 mm, stops at Z=4.55 so Y=44.8 connector clears cleanly)
    for sx in (-9.00, 4.20):
        with Locations((sx, 43.52, (z_floor_top + 4.55) / 2.0)):
            Box(4.5, 3.00, 4.55 - z_floor_top)

    # +Y rear stop ribs bridging to +Y wall (4.5 mm wide)
    for sx in (-6.00, 6.00):
        with Locations((sx, (82.35 + y_max_in + 0.2) / 2.0, (z_floor_top + 5.20) / 2.0)):
            Box(4.5, (y_max_in + 0.2) - 82.35, 5.20 - z_floor_top)

    # +X side alignment rib fused to +X wall (7.5 mm long, 0.15 mm clearance to X=13.5)
    with Locations(((13.65 + x_max_in + 0.2) / 2.0, 58.25, (z_floor_top + 4.80) / 2.0)):
        Box((x_max_in + 0.2) - 13.65, 7.5, 4.80 - z_floor_top)

    # 4x Outward M3 heat-set insert ears on front (-Y) and back (+Y) planes (Ø 6.8 mm boss, Ø 4.20 x 4.0 mm bore)
    # Fill the 4 small curved corner notches between the main body (R=2.5) and the ears along -X and +X walls
    for sx in (x_min_in - wall / 2.0, x_max_in + wall / 2.0):
        for sy_a, sy_b in ((12.30, 18.50), (82.80, 89.00)):
            with Locations((sx, (sy_a + sy_b) / 2.0, (z_bot + z_rim) / 2.0)):
                Box(wall, abs(sy_b - sy_a), z_rim - z_bot)
    for bx, by in screw_coords:
        bridge_y = (by + (16.50 if by < y_c else 84.80)) / 2.0
        bridge_l = abs(by - (16.50 if by < y_c else 84.80))
        with Locations((bx, by, (z_bot + z_rim) / 2.0)):
            Cylinder(radius=3.40, height=z_rim - z_bot)
        with Locations((bx, bridge_y, (z_bot + z_rim) / 2.0)):
            Box(6.80, bridge_l, z_rim - z_bot)
        with Locations((bx, by, z_rim - 2.00)):
            Cylinder(radius=2.10, height=4.20, mode=Mode.SUBTRACT)
        with Locations((bx, by, z_rim - 0.25)):
            Cone(bottom_radius=2.10, top_radius=2.40, height=0.55, mode=Mode.SUBTRACT)

    # +X wall USB-C port cutout (centered at Y=71.4, Z=7.2)
    with BuildSketch(Plane.YZ.offset(x_max_in - 0.5)):
        with Locations((71.40, 7.20)):
            RectangleRounded(11.0, 6.0, 2.5)
    extrude(amount=wall + 1.5, mode=Mode.SUBTRACT)

    # Three symmetric hexagonal magnet pockets on Z=0 bottom for 6x2 mm magnets (6.25 mm flat-to-flat, Z=0..2.05)
    # Closed on top with a 0.50 mm roof boss (Z=2.05..2.55) so magnets stay captured from the bottom
    hex_r_out = 3.125 / math.cos(math.pi / 6.0)
    with BuildSketch(Plane.XY.offset(z_floor_top - 0.05)):
        for my in (23.00, y_c_mag, 78.00):
            with Locations((0.0, my)):
                RegularPolygon(radius=hex_r_out + 1.20, side_count=6)
    extrude(amount=2.55 - (z_floor_top - 0.05))

    with BuildSketch(Plane.XY.offset(-0.10)):
        for my in (23.00, y_c_mag, 78.00):
            with Locations((0.0, my)):
                RegularPolygon(radius=hex_r_out, side_count=6)
    extrude(amount=2.15, mode=Mode.SUBTRACT)

    # Anti-shake downward skirt (Z=-2.80..0.00) outside the 13.287 mm clip channel centered at X=0 (+0.25 mm tolerance)
    clip_channel_w = 13.287 + 0.25
    skirt_depth = 2.80
    with BuildSketch(Plane.XY.offset(-skirt_depth)):
        with Locations((x_c, y_c)):
            RectangleRounded(outer_w, outer_l, 2.5)
        with Locations((0.0, y_c)):
            Rectangle(clip_channel_w, outer_l + 2.0, mode=Mode.SUBTRACT)
    extrude(amount=skirt_depth + 0.05)

btm_part = btm_bp.part.clean()
btm_part.label = "Housing_Standalone_Btm"
btm_part.color = Color(0.22, 0.25, 0.30)

# --- PART 2: TOP (+Z) + LEFT (-X) ---
with BuildPart() as top_bp:
    # Top lid plate
    with BuildSketch(Plane.XY.offset(z_rim)):
        with Locations((x_c, y_c)):
            RectangleRounded(outer_w, outer_l, 2.5)
    extrude(amount=lid_t)

    # Left (-X) wall fitting between -Y (18.50) and +Y (82.80) walls down to floor (0.25 mm Y clearance)
    with Locations((x_min_in - wall / 2.0, (18.50 + 82.80) / 2.0, (z_floor_top + 0.05 + z_rim) / 2.0)):
        Box(wall, (82.80 - 18.50) - 0.50, z_rim - (z_floor_top + 0.05))

    # Inner registration skirt along +X, -Y, +Y edges (0.25 mm clearance to Btm inner walls & corners)
    with BuildSketch(Plane.XY.offset(z_rim - 0.90)):
        with Locations((x_c + 0.5, y_c)):
            RectangleRounded(outer_w - wall - 1.50, outer_l - wall - 0.50, 3.2)
            RectangleRounded(x_max_in - x_min_in - 0.75, y_max_in - y_min_in + 0.25, 1.2, mode=Mode.SUBTRACT)
    extrude(amount=0.95)

    # -X LiPo side stop attached to -X wall (clears 2.55 mm raised battery floor by 0.20 mm)
    with Locations((-13.30, 21.50, (2.75 + 12.00) / 2.0)):
        Box(3.0, 5.0, 12.00 - 2.75)

    # Top curved N10 motor cradle (R=6.20 mm, 10.2 mm wide nesting inside Btm rails with 0.10 mm clearance)
    cradle_top = Pos((-3.80 + 7.30) / 2.0, 32.70, (8.05 + z_rim) / 2.0) * Box(7.30 - (-3.80), 10.2, z_rim - 8.05, mode=Mode.PRIVATE)
    cradle_bore_top = Pos((-3.80 + 7.30) / 2.0, 32.70, z_axis) * Rot(0, 90, 0) * Cylinder(radius=6.20, height=(7.30 - (-3.80)) + 0.4, mode=Mode.PRIVATE)
    insert(cradle_top - cradle_bore_top)

    # -X PCB side alignment ribs attached to -X wall and joined into axle bosses (0.15 mm clearance to X=-13.5, clears Btm Z<=2.90 ledge & Z>=5.90 insert bore)
    for sy in (56.00, 66.00):
        with Locations(((x_min_in - 0.2 - 13.65) / 2.0, sy, (3.05 + 5.80) / 2.0)):
            Box((-13.65) - (x_min_in - 0.2), 3.0, 5.80 - 3.05)

    # PCB hold-down posts (0.40 mm gap above Z=4.60 PCB top, clear of R1-R3/C1-C4/F1/U2/XIAO/SW1/J1-J2 and M3 bosses)
    with Locations((-6.50, 47.50, (5.00 + z_rim) / 2.0)):
        Cylinder(radius=2.00, height=z_rim - 5.00)
    with Locations((9.50, 58.00, (5.00 + z_rim) / 2.0)):
        Cylinder(radius=2.80, height=z_rim - 5.00)
    with Locations((0.00, 81.45, (5.00 + z_rim) / 2.0)):
        Box(4.0, 1.8, z_rim - 5.00)

    # -X wall N10 shaft exit U-slot (open at bottom Z=1.80..8.00 for top-to-bottom lid fit, Ø 4.4 mm at Y=32.7, Z=8.0)
    with Locations((x_min_in - wall / 2.0, 32.70, z_axis)):
        Cylinder(radius=2.20, height=wall + 1.0, rotation=(0, 90, 0), mode=Mode.SUBTRACT)
    with Locations((x_min_in - wall / 2.0, 32.70, (z_floor_top + z_axis) / 2.0)):
        Box(wall + 1.0, 4.40, z_axis - z_floor_top, mode=Mode.SUBTRACT)

    # -X wall SW1 slide-switch window (Y=72.5..82.1, Z=4.2..6.8) + top-access slot (X=-14.8..-11.8, Y=74.5..82.0)
    with Locations((x_min_in - wall / 2.0, 77.30, 5.50)):
        Box(wall + 1.0, 9.6, 2.6, mode=Mode.SUBTRACT)
    with BuildSketch(Plane.XY.offset(z_rim - 1.20)):
        with Locations((-13.30, 78.25)):
            RectangleRounded(3.00, 7.50, 1.00)
    extrude(amount=lid_t + 1.50, mode=Mode.SUBTRACT)

    # -X wall 3x M3 heat-insert axle bosses (Y=43.825, 57.175, 68.30, Z=8.00): Ø 6.4 boss inward 2.6 mm, Ø 4.2 insert bore + Ø 3.2 clearance
    for iy in (43.825, 57.175, 68.30):
        with Locations((x_min_in + 1.25, iy, z_axis)):
            Cylinder(radius=3.20, height=2.70, rotation=(0, 90, 0))
        with Locations((x_min_in + 0.85, iy, z_axis)):
            Cylinder(radius=2.10, height=3.50, rotation=(0, 90, 0), mode=Mode.SUBTRACT)
        with Locations((x_min_in - wall / 2.0, iy, z_axis)):
            Cylinder(radius=1.60, height=wall + 1.0, rotation=(0, 90, 0), mode=Mode.SUBTRACT)

    # 4x Outward M3 countersunk screw ears on front (-Y) and back (+Y) planes
    # Fill the 4 small curved corner notches between the main body (R=2.5) and the ears along -X and +X walls
    for sx in (x_min_in - wall / 2.0, x_max_in + wall / 2.0):
        for sy_a, sy_b in ((12.30, 18.50), (82.80, 89.00)):
            with Locations((sx, (sy_a + sy_b) / 2.0, (z_rim + z_top) / 2.0)):
                Box(wall, abs(sy_b - sy_a), lid_t)
    for bx, by in screw_coords:
        bridge_y = (by + (16.50 if by < y_c else 84.80)) / 2.0
        bridge_l = abs(by - (16.50 if by < y_c else 84.80))
        with Locations((bx, by, (z_rim + z_top) / 2.0)):
            Cylinder(radius=3.40, height=lid_t)
        with Locations((bx, bridge_y, (z_rim + z_top) / 2.0)):
            Box(6.80, bridge_l, lid_t)
        with Locations((bx, by, (z_rim + z_top) / 2.0)):
            Cylinder(radius=1.60, height=lid_t + 0.4, mode=Mode.SUBTRACT)
        with Locations((bx, by, z_top - 0.55)):
            Cone(bottom_radius=1.60, top_radius=2.75, height=1.20, mode=Mode.SUBTRACT)

top_part = top_bp.part.clean()
top_part.label = "Housing_Standalone_Top"
top_part.color = Color(0.25, 0.55, 0.85)

# --- PART 3: ONE-PIECE 80mm MAGNETIC HAIR CLIP (hair_clip_magnetic_one_piece.stl) ---
one_piece_raw = import_stl(f"{repo}/hair_clip_magnetic_one_piece.stl")
one_piece_clip = Solid(Shell([one_piece_raw]))
one_piece_clip.label = "Hair_Clip_Magnetic_OnePiece"
one_piece_clip.color = Color(0.55, 0.35, 0.75)
export_step(one_piece_clip, f"{repo}/hair_clip_magnetic_one_piece.step")

export_step(btm_part, f"{repo}/housing_standalone_btm.step")
export_stl(btm_part, f"{repo}/housing_standalone_btm.stl")
export_step(top_part, f"{repo}/housing_standalone_top.step")
export_stl(top_part, f"{repo}/housing_standalone_top.stl")

# Full 3D SMD passives from kicad/butterfly_clip.kicad_pcb (X = 13.5 - x_mm, Y = 45.2 + y_mm, Z_pcb_top = 4.60)
def smd_part(label, x_k, y_k, w, l, h, color):
    p = Pos(13.5 - x_k, 45.2 + y_k, 4.60 + h / 2.0) * Box(w, l, h)
    p.label = label
    p.color = color
    return p

smd_extras = [
    smd_part("R1_10k_0603", 10.5, 7.5, 0.8, 1.6, 0.50, Color(0.15, 0.15, 0.18)),
    smd_part("R2_10k_0603", 10.5, 10.8, 0.8, 1.6, 0.50, Color(0.15, 0.15, 0.18)),
    smd_part("R3_10k_0603", 10.5, 14.1, 0.8, 1.6, 0.50, Color(0.15, 0.15, 0.18)),
    smd_part("C1_100nF_0603", 13.0, 14.8, 0.8, 1.6, 0.80, Color(0.76, 0.56, 0.30)),
    smd_part("C2_100nF_0603", 16.0, 14.8, 0.8, 1.6, 0.80, Color(0.76, 0.56, 0.30)),
    smd_part("C3_47uF_0805", 19.0, 14.8, 1.25, 2.0, 1.25, Color(0.76, 0.56, 0.30)),
    smd_part("C4_100nF_0603", 20.5, 10.5, 1.6, 0.8, 0.80, Color(0.76, 0.56, 0.30)),
]

pcb_full_parts = [s for s in components.solids() if s.bounding_box().min.Y >= 44.0] + smd_extras
export_step(Compound(children=pcb_full_parts), f"{repo}/pcb_3d_full.step")

def load_asm_part(filename, label, color):
    p = import_step(f"{repo}/{filename}").solids()[0]
    p.label = label
    p.color = color
    return p

gear_and_cover_parts = [
    load_asm_part("gear_cover_1pc.step", "Gear_Cover_1pc", Color(0.25, 0.55, 0.85)),
    load_asm_part("wing_shaft_gear_slim.step", "Wing_Shaft_Gear", Color(0.85, 0.55, 0.20)),
    load_asm_part("wing_idler_1_slim.step", "Wing_Idler_1", Color(0.60, 0.65, 0.70)),
    load_asm_part("wing_idler_2_slim.step", "Wing_Idler_2", Color(0.60, 0.65, 0.70)),
    load_asm_part("wing_stud_gear_slim.step", "Wing_Stud_Gear", Color(0.35, 0.72, 0.85)),
    load_asm_part("wing_hub_shaft.step", "Wing_Hub_Shaft", Color(0.85, 0.55, 0.20)),
    load_asm_part("wing_hub_stud.step", "Wing_Hub_Stud", Color(0.35, 0.72, 0.85)),
    load_asm_part("sw1_switch_cap.step", "SW1_Switch_Cap", Color(0.90, 0.30, 0.30)),
]

# Magnetic cube plugs filling Wing_Hub_Shaft and Wing_Hub_Stud sockets (8.20 x 8.95 x 9.00 mm for 0.25 mm clearance) with 3x 6x2 mm hex magnet holes
def build_wing_hub_cube(y_hub, label, color):
    hex_r_c = 3.125 / math.cos(math.pi / 6.0)
    with BuildPart() as c_bp:
        with Locations((-33.675, y_hub, 9.75)):
            Box(8.20, 8.95, 9.00)
        # -Y and +Y magnet pockets (2.05 mm deep, flat top/bottom at Z=10.75, X=-33.375 -> >=0.35 mm solid wall to all faces and bottom pocket)
        for sign in (-1, 1):
            y_inner = y_hub + sign * (4.475 - 2.05)
            with BuildSketch(Plane(origin=(-33.375, y_inner, 10.75), x_dir=(1, 0, 0), z_dir=(0, sign, 0))):
                RegularPolygon(radius=hex_r_c, side_count=6)
            extrude(amount=2.25, mode=Mode.SUBTRACT)
        # Bottom (-Z) magnet pocket (2.05 mm deep, aligned with hub bottom pocket at X=-33.675)
        with BuildSketch(Plane.XY.offset(5.15)):
            with Locations((-33.675, y_hub)):
                RegularPolygon(radius=hex_r_c, side_count=6)
        extrude(amount=2.15, mode=Mode.SUBTRACT)
    p = c_bp.part.clean()
    p.label = label
    p.color = color
    return p

cube_shaft = build_wing_hub_cube(32.70, "Wing_Hub_Cube_Shaft", Color(0.95, 0.78, 0.25))
cube_stud = build_wing_hub_cube(68.30, "Wing_Hub_Cube_Stud", Color(0.95, 0.78, 0.25))
export_step(cube_shaft, f"{repo}/wing_hub_cube.step")
export_stl(cube_shaft, f"{repo}/wing_hub_cube.stl")

# Wing blades joined onto the magnetic hub cubes (pulled out +18.0 mm along +Z_orig / +X_world right in assembly)
wing_cube_raw = import_stl(f"{repo}/wing_with_cube.stl")
wing_cube_shaft = Solid(Shell([wing_cube_raw])).moved(Pos(0, 0, 18.0))
wing_cube_shaft.label = "Wing_With_Cube_Shaft"
wing_cube_shaft.color = Color(0.85, 0.55, 0.20)
wing_cube_stud = Solid(Shell([wing_cube_raw])).moved(Pos(0, 68.30 - 32.70, 18.0))
wing_cube_stud.label = "Wing_With_Cube_Stud"
wing_cube_stud.color = Color(0.35, 0.72, 0.85)

assembly_parts = [btm_part, top_part, one_piece_clip] + gear_and_cover_parts + [wing_cube_shaft, wing_cube_stud] + list(components.solids()) + smd_extras
# Rotate entire assembly so the -X (gear/wing) face is on top (+Z), resting at Z=0
rotated_parts = [p.moved(Pos(0, 0, x_max_in + wall) * Rot(0, 90, 0)) for p in assembly_parts]
result = Compound(children=rotated_parts)
export_step(result, f"{repo}/housing_standalone_assembly.step")
export_stl(result, f"{repo}/housing_standalone_assembly.stl")

open_parts = [btm_part] + list(components.solids()) + smd_extras
export_step(Compound(children=open_parts), f"{repo}/housing_standalone_open.step")

no_pcb_parts = [btm_part] + [s for s in components.solids() if s.bounding_box().min.Y < 44.0]
export_step(Compound(children=no_pcb_parts), f"{repo}/housing_standalone_no_pcb.step")
