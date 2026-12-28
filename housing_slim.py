from build123d import *

repo = "/Users/kyawlinnkhant/.gemini/antigravity/scratch/crotech-alatus"
components = import_step(f"{repo}/components_only.step")

wall = 1.5
floor_t = 1.30
lid_t = 1.10
z_bot = 0.0
z_floor_top = z_bot + floor_t          # 1.30 mm
z_rim = 11.6
z_top = z_rim + lid_t                  # 13.00 mm
box_h = z_rim - z_bot

y_min_in = 11.6
y_max_in = 82.6
x_min_in = -13.8
x_max_in = 13.8

outer_w = (x_max_in - x_min_in) + 2 * wall  # 30.6 mm
outer_l = (y_max_in - y_min_in) + 2 * wall  # 78.5 mm
y_c = (y_min_in + y_max_in) / 2.0           # 44.85 mm

tf_lipo = Pos(0.0, 7.5 - 45.25, 1.5 - 3.5)
tf_motor = Pos(0.0, 26.7 - 32.05, 1.5 - 3.5)
tf_pcb = (
    Pos(0.0, 45.2 - 27.25, 2.5 - 18.3)
    * Pos(0, 45.75, 19.1)
    * Rot(180, 0, 0)
    * Pos(0, -45.75, -19.1)
)

moved_comps = []
for s in components.solids():
    bb = s.bounding_box()
    lbl = getattr(s, "label", "")
    col = getattr(s, "color", None)
    if 3500.0 <= s.volume <= 3700.0:
        s_new = Pos(0.0, (y_min_in + 25.6) / 2.0, z_floor_top + 2.5) * Box(23.0, 12.0, 5.0)
        s_new.label = "LiPo_100mAh_23x12x5mm"
        s_new.color = Color(0.95, 0.78, 0.15)
        moved_comps.append(s_new)
        continue
    elif bb.max.Z > 13.6:
        s_new = tf_pcb * s
    else:
        s_new = tf_motor * s
    if lbl:
        s_new.label = lbl
    if col is not None:
        s_new.color = col
    moved_comps.append(s_new)

barrette_len = 72.5
barrette_w = 9.0
barrette_rise = 10.0
arc_R = (barrette_len ** 2) / (8.0 * barrette_rise) + barrette_rise / 2.0
barrette_wall = 2.0
barrette_slot_w = barrette_w + 1.0   # 10.0 mm (0.5 mm/side clearance for smooth sliding)
barrette_slot_h = 1.8                # 1.8 mm tall slot (accounts for FDM overhang sag)
barrette_lip_t = 1.4                 # 1.4 mm sturdy retention lip
barrette_open_w = 6.2
saddle_w = barrette_slot_w + 2 * barrette_wall  # 14.0 mm
saddle_drop = barrette_slot_h + barrette_lip_t  # 3.2 mm
saddle_h = barrette_rise + saddle_drop + 0.2
y_bar = y_c

# --- PART 1: BOTTOM + RIGHT TRAY ---
with BuildPart() as btm_bp:
    with BuildSketch(Plane.XY.offset(z_bot)):
        with Locations((0.0, y_c)):
            RectangleRounded(outer_w, outer_l, 2.0)
    extrude(amount=box_h)

    with BuildSketch(Plane.XY.offset(z_floor_top)):
        with Locations((0.0, y_c)):
            RectangleRounded(outer_w - 2 * wall, outer_l - 2 * wall, 1.0)
    extrude(amount=box_h, mode=Mode.SUBTRACT)

    # Open the -X (left) side above the floor (for top+left cover to close)
    with Locations((x_min_in - wall / 2.0, y_c, (z_floor_top + z_rim + 0.5) / 2.0)):
        Box(wall + 2.0, outer_l - 2 * wall, (z_rim + 0.5) - z_floor_top, mode=Mode.SUBTRACT)

    # Motor slide-fit slot
    with Locations(((-13.8 + 7.20) / 2.0, 26.05, (z_floor_top + z_rim) / 2.0)):
        Box(7.20 - (-13.8), 0.90, z_rim - z_floor_top)
    with Locations(((-13.8 + 7.20) / 2.0, 39.625, (z_floor_top + z_rim) / 2.0)):
        Box(7.20 - (-13.8), 1.45, z_rim - z_floor_top)

    cradle_blk = Pos((-3.8 + 7.20) / 2.0, 32.7, (z_floor_top + z_rim) / 2.0) * Box(7.20 - (-3.8), 12.4, z_rim - z_floor_top, mode=Mode.PRIVATE)
    cradle_bore = Pos((-3.8 + 7.20) / 2.0, 32.7, 6.50) * Rot(0, 90, 0) * Cylinder(radius=6.20, height=(7.20 - (-3.8)) + 0.4, mode=Mode.PRIVATE)
    add(cradle_blk - cradle_bore)

    # Lower & upper rear motor studs + bridges to +X wall (0.20 mm clearance to curved endcap)
    with Locations(((8.65 + 11.4) / 2.0, 32.7, (z_floor_top + 2.9) / 2.0)):
        Box(11.4 - 8.65, 5.6, 2.9 - z_floor_top)
    with Locations(((11.4 + x_max_in + 0.2) / 2.0, 32.7, (z_floor_top + 2.9) / 2.0)):
        Box(x_max_in + 0.2 - 11.4, 4.6, 2.9 - z_floor_top)

    with Locations(((8.65 + 11.4) / 2.0, 32.7, (9.9 + z_rim) / 2.0)):
        Box(11.4 - 8.65, 5.6, z_rim - 9.9)
    with Locations(((11.4 + x_max_in + 0.2) / 2.0, 32.7, (9.9 + z_rim) / 2.0)):
        Box(x_max_in + 0.2 - 11.4, 4.6, z_rim - 9.9)

    # PCB front & rear support ledges
    with Locations((0.0, 45.9, (z_floor_top + 2.5) / 2.0)):
        Box(27.0, 1.8, 2.5 - z_floor_top)
    with Locations((0.0, 81.7, (z_floor_top + 2.5) / 2.0)):
        Box(27.0, 1.8, 2.5 - z_floor_top)

    # 4x Screwless PCB snap-fit hooks with slanted lead-in ramps (for press-in assembly)
    # 1. +X wall seamless vertical cantilever snap-fit at Y=56.5 (0.35 mm overhang, 0.90 mm arm, ~1.07% strain)
    with Locations((x_max_in + wall / 2.0, 56.5, (3.70 + 11.0) / 2.0)):
        Box(wall + 2.0, 5.4, 11.0 - 3.70, mode=Mode.SUBTRACT)
    with BuildSketch(Plane.XZ.offset(-56.5)) as c1_sk:
        with BuildLine():
            Polyline([
                (15.3, 11.6),
                (14.4, 11.6),
                (14.4, 7.20),
                (13.15, 4.35),
                (13.15, 4.15),
                (15.3, 4.15),
                (15.3, 11.6),
            ])
        make_face()
    extrude(amount=2.3, both=True)

    # 2. +Y back wall seamless vertical cantilever snap-fit at X=5.0 (0.35 mm overhang, 0.90 mm arm, ~1.07% strain)
    with Locations((5.0, y_max_in + wall / 2.0, (3.70 + 11.0) / 2.0)):
        Box(5.8, wall + 2.0, 11.0 - 3.70, mode=Mode.SUBTRACT)
    with BuildSketch(Plane.YZ.offset(5.0)) as c2_sk:
        with BuildLine():
            Polyline([
                (84.1, 11.6),
                (83.2, 11.6),
                (83.2, 7.20),
                (81.85, 4.35),
                (81.85, 4.15),
                (84.1, 4.15),
                (84.1, 11.6),
            ])
        make_face()
    extrude(amount=2.5, both=True)

    # 3. -Y front edge clip at X=-8.75 (thicker, square top, connected to motor rear wall Y=40.35)
    with Locations((-8.75, (40.2 + 45.2) / 2.0, (z_floor_top + 5.15) / 2.0)):
        Box(4.0, 45.2 - 40.2, 5.15 - z_floor_top)
    with Locations((-8.75, 45.45, 4.65)):
        Box(4.0, 0.7, 1.0)

    # 4. -Y front edge clip between J1 & J2 at X=4.2 (thicker, square top)
    with Locations((4.2, 44.6, (z_floor_top + 5.15) / 2.0)):
        Box(3.2, 1.2, 5.15 - z_floor_top)
    with Locations((4.2, 45.45, 4.65)):
        Box(3.2, 0.7, 1.0)

    # Rounded USB-C entry on +X wall
    with BuildSketch(Plane.YZ.offset(x_max_in - 0.5)) as usb_sk:
        with Locations((71.4, 7.2)):
            RectangleRounded(11.0, 6.0, 2.5)
    extrude(amount=wall + 1.5, mode=Mode.SUBTRACT)

    # Print-friendly thicker 45-deg V-grooves along -Y and +Y walls (0.65 mm deep, 1.60 mm tall, open at -X entry)
    with BuildSketch(Plane.YZ.offset(-16.0)) as grv_neg_y:
        with BuildLine():
            Polyline([
                (y_min_in + 0.05, 9.50),
                (y_min_in - 0.65, 10.20),
                (y_min_in - 0.65, 10.50),
                (y_min_in + 0.05, 11.20),
                (y_min_in + 0.05, 9.50),
            ])
        make_face()
    extrude(amount=13.8 - (-16.0), mode=Mode.SUBTRACT)

    # +Y 45-deg V-groove stops at X=2.0 before the +Y cantilever anchor (X: 2.5..7.5)
    with BuildSketch(Plane.YZ.offset(-16.0)) as grv_pos_y:
        with BuildLine():
            Polyline([
                (y_max_in - 0.05, 9.50),
                (y_max_in + 0.65, 10.20),
                (y_max_in + 0.65, 10.50),
                (y_max_in - 0.05, 11.20),
                (y_max_in - 0.05, 9.50),
            ])
        make_face()
    extrude(amount=2.0 - (-16.0), mode=Mode.SUBTRACT)

    # Aircon-remote style snap-latch pocket in -X floor edge at Y=19.0 (clear of gears & battery, leaves 0.55 mm catch bar)
    with Locations(((-14.75 + -13.00) / 2.0, 19.0, 0.65)):
        Box(1.75, 10.0, 1.7, mode=Mode.SUBTRACT)

    # Continuous R=79.06 mm curved arch spine (77.0 mm long x 9.0 mm wide) + 3x Snap-in Open C-Clip Saddles
    import math
    z_arch_center = z_bot - arc_R
    with Locations((0.0, y_bar, (z_bot - barrette_rise - 1.0 + z_bot + 0.1) / 2.0)):
        Box(barrette_w, barrette_len, barrette_rise + 1.1)
    with Locations((0.0, y_bar, z_arch_center)):
        Cylinder(radius=arc_R, height=barrette_w + 0.4, rotation=(0, 90, 0), mode=Mode.SUBTRACT)

    # Two M3 self-tapping screw holes (2.60 mm dia, 5.5 mm deep, normal to the arch) + countersink at the two ends
    for end_y in (y_bar - 31.5, y_bar + 31.5):
        dy_end = end_y - y_bar
        z_arch_end = z_bot - arc_R + math.sqrt(arc_R ** 2 - dy_end ** 2)
        rot_end = -math.degrees(math.asin(dy_end / arc_R))
        with Locations(Location((0.0, end_y, z_arch_end), (rot_end, 0, 0))):
            with Locations((0.0, 0.0, 2.5)):
                Cylinder(radius=1.30, height=5.8, mode=Mode.SUBTRACT)
            with Locations((0.0, 0.0, 0.25)):
                Cone(bottom_radius=2.80, top_radius=1.30, height=1.60, mode=Mode.SUBTRACT)

    saddle_ys = [y_bar - 24.0, y_bar, y_bar + 24.0]
    saddle_len = 7.0                     # slimmer 7.0 mm saddle length
    arm_t = 1.0                          # slimmer 1.0 mm flexible snap arm
    pocket_w = barrette_w + 0.3          # 9.3 mm inner pocket for 9.0 mm barrette
    pocket_h = 1.15                      # 1.15 mm pocket height for 1.0 mm thick clip (+0.15 mm print clearance)
    barb_in = 0.40                       # 0.40 mm snap barb per side (8.5 mm mouth)
    outer_sx = pocket_w / 2.0 + arm_t    # 5.65 mm half-width (11.3 mm total)

    for sy in saddle_ys:
        dy = sy - y_bar
        z_arch_local = z_bot - arc_R + math.sqrt(arc_R ** 2 - dy ** 2)
        rot_s = -math.degrees(math.asin(dy / arc_R))
        z_p_top = 0.0
        z_p_bot = -pocket_h
        z_barb_bot = z_p_bot - 0.9
        z_mouth_bot = z_barb_bot - 0.8
        # Build C-clip tangent to the R=79.06 mm arch curve and extrude all the way up to z_bot
        with BuildPart(mode=Mode.PRIVATE) as s_bp:
            with BuildSketch(Plane.XZ) as cclip_sk:
                with BuildLine():
                    Polyline([
                        (-outer_sx, 10.0),
                        (outer_sx, 10.0),
                        (outer_sx, z_mouth_bot),
                        (pocket_w / 2.0 + 0.3, z_mouth_bot),
                        (pocket_w / 2.0 - barb_in, z_barb_bot),
                        (pocket_w / 2.0 - barb_in, z_p_bot),
                        (pocket_w / 2.0, z_p_bot),
                        (pocket_w / 2.0, z_p_top),
                        (-pocket_w / 2.0, z_p_top),
                        (-pocket_w / 2.0, z_p_bot),
                        (-pocket_w / 2.0 + barb_in, z_p_bot),
                        (-pocket_w / 2.0 + barb_in, z_barb_bot),
                        (-pocket_w / 2.0 - 0.3, z_mouth_bot),
                        (-outer_sx, z_mouth_bot),
                        (-outer_sx, 10.0),
                    ])
                make_face()
            extrude(amount=saddle_len / 2.0, both=True)
        s_placed = s_bp.part.located(Location((0.0, sy, z_arch_local), (rot_s, 0, 0)))
        s_trim = Pos(0.0, sy, (z_bot + 0.1 - 20.0) / 2.0) * Box(20.0, 20.0, z_bot + 0.1 + 20.0, mode=Mode.PRIVATE)
        add(s_placed & s_trim)

slim_btm = btm_bp.part
slim_btm.label = "Housing_Slim_Btm"
slim_btm.color = Color(0.22, 0.25, 0.30)

# --- PART 2: TOP + LEFT (-X WALL) SLIDE-FIT COVER (slides +X into -Y/+Y grooves) ---
with BuildPart() as top_bp:
    # Top plate (Z: 11.6..13.0)
    with BuildSketch(Plane.XY.offset(z_rim)):
        with Locations((0.0, y_c)):
            RectangleRounded(outer_w, outer_l, 2.0)
    extrude(amount=lid_t)

    # Integral Left (-X) wall closing the open side (X: -15.3..-13.8, Y: 12.0..82.2, Z: 1.4..11.6)
    with Locations((x_min_in - wall / 2.0, y_c, (z_floor_top + 0.1 + z_rim) / 2.0)):
        Box(wall, outer_l - 2 * wall - 0.4, z_rim - (z_floor_top + 0.1))

    # Two -X PCB backstop pads on inner -X wall (X: -13.80..-13.55) to take up 0.30 mm play when plugging in USB-C from +X
    for pad_y in (50.0, 69.0):
        with Locations(((-13.80 + -13.55) / 2.0, pad_y, (2.40 + 4.30) / 2.0)):
            Box(0.25, 4.0, 4.30 - 2.40)

    # Open-bottom U-slot for motor shaft on -X wall (R=2.2 mm at Z=6.5, open down to Z=1.4 so shaft never traps the lid)
    with Locations((x_min_in - wall / 2.0, 32.7, 6.5)):
        Cylinder(radius=2.2, height=wall + 2.0, rotation=(0, 90, 0), mode=Mode.SUBTRACT)
    with Locations((x_min_in - wall / 2.0, 32.7, (1.3 + 6.5) / 2.0)):
        Box(wall + 2.0, 4.4, 6.5 - 1.3, mode=Mode.SUBTRACT)

    # Two M1.6 countersunk motor mounting holes on -X wall matching N20 gearbox 9.0 mm M1.6 holes (Y=28.20, 37.20, Z=5.30)
    for my, mz in ((28.20, 5.30), (37.20, 5.30)):
        with Locations((x_min_in - wall / 2.0, my, mz)):
            Cylinder(radius=0.85, height=wall + 2.0, rotation=(0, 90, 0), mode=Mode.SUBTRACT)
        with Locations((x_min_in - wall + 0.45, my, mz)):
            Cone(bottom_radius=1.60, top_radius=0.85, height=1.0, rotation=(0, 90, 0), mode=Mode.SUBTRACT)

    # MR63ZZ (3x6x2.5 mm) bearing boss on -X wall (X=-16.45..-13.55), symmetric about y_c=47.10 (Y=61.50)
    y_stud_mirror = 2.0 * y_c - 32.7  # 61.50 mm
    with Locations(((-16.45 + -13.55) / 2.0, y_stud_mirror, 6.5)):
        Cylinder(radius=3.90, height=2.90, rotation=(0, 90, 0))
    # 6.05 mm bearing seat open from outside (-X) stopping at X=-14.00 (leaves 0.45 mm inner +X guard lip)
    with Locations(((-16.60 + -14.00) / 2.0, y_stud_mirror, 6.5)):
        Cylinder(radius=3.025, height=2.60, rotation=(0, 90, 0), mode=Mode.SUBTRACT)
    # 4.90 mm clear hole through the 0.45 mm inner (+X) guard lip for M3 screw + 4.2 mm washer
    with Locations(((-14.10 + -13.45) / 2.0, y_stud_mirror, 6.5)):
        Cylinder(radius=2.45, height=0.80, rotation=(0, 90, 0), mode=Mode.SUBTRACT)

    # SW1 slide-switch slot on -X wall (SW1 at Y=72.85..81.75, Z=4.1..5.7)
    with BuildSketch(Plane.YZ.offset(x_min_in - wall - 0.5)) as sw_sk:
        with Locations((77.3, 4.9)):
            RectangleRounded(9.6, 2.6, 1.0)
    extrude(amount=wall + 1.5, mode=Mode.SUBTRACT)

    # Aircon-remote style cantilever thumb-latch on -X wall at Y=19.0 (clear of gears/idlers, 9.8 mm arm, ~0.84% strain)
    y_latch = 19.0
    with Locations((x_min_in - wall / 2.0, y_latch - 5.0, (z_floor_top + 10.7) / 2.0)):
        Box(wall + 1.0, 1.0, 10.7 - z_floor_top, mode=Mode.SUBTRACT)
    with Locations((x_min_in - wall / 2.0, y_latch + 5.0, (z_floor_top + 10.7) / 2.0)):
        Box(wall + 1.0, 1.0, 10.7 - z_floor_top, mode=Mode.SUBTRACT)
    # Round relief-slot roots (R=0.5 mm at Z=10.7) to eliminate sharp stress risers
    with Locations((x_min_in - wall / 2.0, y_latch - 5.0, 10.7)):
        Cylinder(radius=0.5, height=wall + 1.0, rotation=(0, 90, 0), mode=Mode.SUBTRACT)
    with Locations((x_min_in - wall / 2.0, y_latch + 5.0, 10.7)):
        Cylinder(radius=0.5, height=wall + 1.0, rotation=(0, 90, 0), mode=Mode.SUBTRACT)
    # Thin cantilever inner face to 1.00 mm (X=-15.3..-14.30) for low-strain flex
    with Locations((-14.05, y_latch, (z_floor_top + 11.2) / 2.0)):
        Box(0.50, 9.2, 11.2 - z_floor_top, mode=Mode.SUBTRACT)
    # Ramped snap hook at bottom of cantilever (0.54 mm max deflection over 0.55 mm catch bar)
    with BuildSketch(Plane.XZ.offset(-y_latch)) as latch_hook_sk:
        with BuildLine():
            Polyline([
                (-14.70, 1.80),
                (-14.70, 0.50),
                (-14.25, 0.50),
                (-14.05, 1.45),
                (-14.05, 1.80),
                (-14.70, 1.80),
            ])
        make_face()
    extrude(amount=4.5, both=True)
    # Outer thumb-grip ridge on cantilever
    with Locations((-15.5, y_latch, 6.75)):
        Box(0.4, 7.0, 3.5)

    # Print-friendly thicker 45-deg slide-fit rails along -Y and +Y edges (0.75 mm web, 0.50 mm engagement, Z>=9.70 above battery)
    # -Y rail (stops at X=12.4 to clear +X inner corner fillet)
    with BuildSketch(Plane.YZ.offset(-13.8)) as rail_neg_y:
        with BuildLine():
            Polyline([
                (y_min_in + 0.90, 11.60),
                (y_min_in + 0.90, 9.70),
                (y_min_in + 0.15, 9.70),
                (y_min_in + 0.15, 9.75),
                (y_min_in - 0.50, 10.30),
                (y_min_in - 0.50, 10.40),
                (y_min_in + 0.15, 10.95),
                (y_min_in + 0.15, 11.60),
                (y_min_in + 0.90, 11.60),
            ])
        make_face()
    extrude(amount=12.4 - (-13.8))

    # +Y rail (stops at X=1.5 before +Y cantilever anchor)
    with BuildSketch(Plane.YZ.offset(-13.8)) as rail_pos_y:
        with BuildLine():
            Polyline([
                (y_max_in - 0.90, 11.60),
                (y_max_in - 0.90, 9.70),
                (y_max_in - 0.15, 9.70),
                (y_max_in - 0.15, 9.75),
                (y_max_in + 0.50, 10.30),
                (y_max_in + 0.50, 10.40),
                (y_max_in - 0.15, 10.95),
                (y_max_in - 0.15, 11.60),
                (y_max_in - 0.90, 11.60),
            ])
        make_face()
    extrude(amount=1.5 - (-13.8))

slim_top = top_bp.part
slim_top.label = "Housing_Slim_Top"
slim_top.color = Color(0.45, 0.65, 0.85, 0.45)

export_step(slim_btm, f"{repo}/housing_slim_btm.step")
export_stl(slim_btm, f"{repo}/housing_slim_btm.stl")
export_step(slim_top, f"{repo}/housing_slim_top.step")
export_stl(slim_top, f"{repo}/housing_slim_top.stl")

result = Compound(children=[slim_btm, slim_top] + moved_comps)
export_step(result, f"{repo}/housing_slim_assembly.step")
