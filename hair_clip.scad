// Butterfly Clip — 3D-Printable Hair Clip Housing (77 x 9 mm Arched French Barrette)
// Layout: LiPo (902040) — N10 Motor — PCB (27 x 37 mm)
// Units: mm

$fn = 64;

// --- Parametric Dimensions ---
wall         = 1.8;
floor_t      = 2.2;

// PCB (27 x 37 x 1.6 mm)
pcb_w        = 27.4;  // +0.4 mm clearance
pcb_l        = 37.4;
pcb_standoff = 1.6;   // clearance under PCB for THT pins (XIAO / J1)

// Battery: 902040 (40 x 20 x 9.0 mm)
bat_w        = 20.6;
bat_l        = 40.6;
bat_h        = 9.2;

// N10 12GA Gear Motor (~12 x 10 x 24 mm)
motor_w      = 12.4;
motor_l      = 24.5;
motor_h      = 10.2;

// French Barrette (77 x 9 mm, arched, M3 screw holes 1 mm from edge)
barrette_len   = 77.0;
barrette_w     = 9.2;   // 9 mm clip + 0.2 mm clearance
barrette_rise  = 10.0;  // 10.0 mm (1.5cm - 0.5cm); change to 5.0 if rise is 0.5cm
m3_d           = 2.8;   // M3 self-tapping blind hole
m3_from_end    = 2.5;   // 1.0 mm edge margin + 1.5 mm M3 radius

// Wing Magnets (6 x 2 mm discs)
mag_d        = 6.2;   // +0.2 mm press/glue clearance
mag_h        = 2.2;

// --- Derived Totals ---
outer_w = pcb_w + 2 * wall;
gap     = 2.0;
total_l = wall + bat_l + gap + motor_l + gap + pcb_l + wall;
outer_h = floor_t + max(bat_h, motor_h);

// Circular arc radius for the French barrette
arc_R = (barrette_len * barrette_len) / (8 * barrette_rise) + barrette_rise / 2;

y_bat   = wall;
y_motor = y_bat + bat_l + gap;
y_pcb   = y_motor + motor_l + gap;

module housing() {
    difference() {
        union() {
            // Flat upper housing (z = 0 to outer_h)
            cube([outer_w, total_l, outer_h]);

            // Arched saddle underneath (z = -barrette_rise to 0) to match French barrette
            translate([(outer_w - (barrette_w + 4))/2, (total_l - barrette_len)/2, -barrette_rise])
                cube([barrette_w + 4, barrette_len, barrette_rise + 0.1]);
        }

        // Carve the circular arch out of the bottom saddle so the 77 mm barrette seats flush
        translate([-1, total_l / 2, -arc_R])
            rotate([0, 90, 0])
                cylinder(r = arc_R, h = outer_w + 2, $fn = 128);

        // Blind M3 screw holes at both ends of the 77 mm barrette (stops 1 mm below floor)
        for (y_hole = [(total_l - barrette_len)/2 + m3_from_end,
                       (total_l + barrette_len)/2 - m3_from_end]) {
            translate([outer_w / 2, y_hole, -barrette_rise - 1])
                cylinder(d = m3_d, h = barrette_rise);
        }

        // 1. 902040 Battery Bay
        translate([(outer_w - bat_w)/2, y_bat, floor_t])
            cube([bat_w, bat_l, outer_h]);

        // 2. N10 Motor Bay
        translate([(outer_w - motor_w)/2, y_motor, floor_t])
            cube([motor_w, motor_l, outer_h]);

        // Wire channel between Battery -> Motor -> PCB
        translate([(outer_w - 8)/2, y_bat + bat_l - 1, floor_t + 2])
            cube([8, gap + motor_l + gap + 2, outer_h]);

        // 3. PCB Bay (with 1.6 mm bottom clearance for THT pins)
        translate([wall, y_pcb, floor_t + pcb_standoff])
            cube([pcb_w, pcb_l, outer_h]);
        translate([wall + 2.0, y_pcb + 2.0, floor_t])
            cube([pcb_w - 4.0, pcb_l - 4.0, pcb_standoff + 0.5]);

        // 4. Side Cutout: XIAO USB-C (left side)
        translate([-0.5, y_pcb + 14, floor_t + pcb_standoff + 1.0])
            cube([wall + 2.0, 12.0, 8.0]);

        // 5. Side Cutout: SW1 Slide Switch (right side)
        translate([outer_w - wall - 0.5, y_pcb + 28, floor_t + pcb_standoff])
            cube([wall + 2.0, 9.0, 6.0]);
    }
}

module wing_magnet_mount() {
    arm_w = 10.0;
    arm_l = 24.0;
    arm_h = 3.6;
    difference() {
        cube([arm_w, arm_l, arm_h]);
        translate([arm_w/2, 6.0, arm_h - mag_h])
            cylinder(d = mag_d, h = mag_h + 0.2);
        translate([arm_w/2, 18.0, arm_h - mag_h])
            cylinder(d = mag_d, h = mag_h + 0.2);
    }
}

// Lift housing so bottom of arch sits at Z = 0 for flat 3D printing
translate([0, 0, barrette_rise]) housing();
translate([outer_w + 8, 10, 0]) wing_magnet_mount();
translate([outer_w + 22, 10, 0]) wing_magnet_mount();
