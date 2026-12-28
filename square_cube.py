from build123d import *

# Parametric 7 x 7 x 7 mm magnet cube + 25 deg upward-swept 22 mm wing-root fin
side = 7.0
mag_r = 3.10    # 6.20 mm dia for 6 mm magnet
mag_depth = 2.10

collar_h = 2.0      # 7 x 7 x 2 mm reinforced neck above socket
fin_len = 22.0      # extends toward -X and +Z at 25 deg
fin_thick = 3.2     # Y thickness for sewing/gluing crochet wing root
fin_h = 7.5         # fin height perpendicular to its spine
fin_angle = 25.0    # upward/back slant in X-Z plane
sew_r = 0.90        # 1.80 mm dia sewing holes

with BuildPart() as bp:
    # 1. Lower 7 x 7 x 7 mm magnet plug (fits into 7.20 x 7.20 mm hub socket)
    Box(side, side, side)
    # 2. Reinforced 7 x 7 x 2 mm collar above socket
    with Locations((0, 0, side / 2.0 + collar_h / 2.0)):
        Box(side, side, collar_h)
    # 2b. Root gusset filling the wedge under the 25 deg slanted fin
    with Locations((-0.5, 0, side / 2.0 + collar_h + 1.5)):
        Box(side - 1.0, fin_thick, 3.2)

    # 3. 25 deg upward/back slanted fin (pivot near +X/+Z of collar)
    with Locations(Location((side / 2.0, 0, side / 2.0 + collar_h), (0, fin_angle, 0))):
        with BuildPart() as fin_bp:
            with Locations((-fin_len / 2.0, 0, fin_h / 2.0 - 1.5)):
                Box(fin_len, fin_thick, fin_h)
            # Four 1.8 mm sewing circles and four matching top dents along the slanted fin
            station_xs = [-fin_len / 2.0 - 7.5, -fin_len / 2.0 - 2.5, -fin_len / 2.0 + 2.5, -fin_len / 2.0 + 7.5]
            with Locations([(sx, 0, fin_h / 2.0 - 1.5) for sx in station_xs]):
                Cylinder(radius=sew_r, height=fin_thick + 0.4, rotation=(90, 0, 0), mode=Mode.SUBTRACT)
            with Locations([(sx, 0, fin_h - 1.5 - 0.5) for sx in station_xs]):
                Box(1.2, fin_thick + 0.4, 1.2, mode=Mode.SUBTRACT)

    # 4. Right (+Y) magnet dent (centered in lower 7 mm socket section)
    with Locations((0, side / 2.0 - mag_depth / 2.0 + 0.1, 0)):
        Cylinder(radius=mag_r, height=mag_depth + 0.2, rotation=(90, 0, 0), mode=Mode.SUBTRACT)
    # 5. Left (-Y) magnet dent (centered in lower 7 mm socket section)
    with Locations((0, -side / 2.0 + mag_depth / 2.0 - 0.1, 0)):
        Cylinder(radius=mag_r, height=mag_depth + 0.2, rotation=(90, 0, 0), mode=Mode.SUBTRACT)

result = bp.part.clean()
result.label = "Square_Cube_7mm"
result.color = Color(0.35, 0.72, 0.85)
