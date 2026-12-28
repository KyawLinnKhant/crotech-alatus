from build123d import *

# Continuous 7 x 7 x 7 mm magnet stud -> smooth tapered transition -> 60 deg wing-root fin
side = 7.0
mag_r = 3.10       # 6.20 mm dia for 6 mm magnet
mag_depth = 2.10

fin_len = 24.0     # 24 mm fin so all 4 sewing holes sit cleanly above the root gusset
fin_thick = 3.6    # 3.6 mm Y thickness for crochet wing root
fin_h = 7.5
fin_angle = 60.0   # 60 deg upward sweep from horizontal
sew_r = 0.90

with BuildPart() as bp:
    # 1. Lower 7 x 7 x 7 mm magnet plug (fits into 7.20 x 7.20 mm hub socket)
    Box(side, side, side)

    # 2. Solid root collar/gusset staying inside 7x7 stud footprint & rising clear above pulley socket rim (Z_local=3.90 mm)
    with BuildPart() as gusset_bp:
        with BuildSketch(Plane.XY.offset(side / 2.0 - 0.1)):
            with Locations((-1.65, 0)):
                RectangleRounded(3.70, side - 0.4, 0.8)
        with BuildSketch(Plane.XY.offset(side / 2.0 + 4.6)):
            with Locations((-1.65, 0)):
                RectangleRounded(3.70, fin_thick, 0.8)
        loft()

    # 3. Solid 60-deg wing fin raised above pulley socket rim (Z_root >= 4.10 > 3.90 mm; clears pulley & cover at all angles)
    with Locations(Location((-0.20, 0, side / 2.0 + 4.40), (0, fin_angle, 0))):
        with BuildSketch(Plane.XZ) as fin_sk:
            with Locations((-fin_len / 2.0, -fin_h / 2.0)):
                RectangleRounded(fin_len, fin_h, 1.5)
        extrude(amount=fin_thick / 2.0, both=True)

        # Four 1.8 mm sewing holes & four underside thread notches (all clear of gusset)
        station_xs = [-20.4, -15.6, -10.8, -6.0]
        with Locations([(sx, 0, -fin_h / 2.0) for sx in station_xs]):
            Cylinder(radius=sew_r, height=fin_thick + 0.6, rotation=(90, 0, 0), mode=Mode.SUBTRACT)
        with Locations([(sx, 0, -fin_h + 0.5) for sx in station_xs]):
            Box(1.2, fin_thick + 0.6, 1.2, mode=Mode.SUBTRACT)

    # 4. Left/Right magnet dents in lower 7 mm socket section
    with Locations((0, side / 2.0 - mag_depth / 2.0 + 0.1, 0)):
        Cylinder(radius=mag_r, height=mag_depth + 0.2, rotation=(90, 0, 0), mode=Mode.SUBTRACT)
    with Locations((0, -side / 2.0 + mag_depth / 2.0 - 0.1, 0)):
        Cylinder(radius=mag_r, height=mag_depth + 0.2, rotation=(90, 0, 0), mode=Mode.SUBTRACT)

result = bp.part.clean()
result.label = "Square_Cube_7mm"
result.color = Color(0.35, 0.72, 0.85)
