// Preview of every part in place. Do not export this file to STL.
include <params.scad>
use <lower.scad>
use <upper.scad>
use <standoff.scad>
use <sonar.scad>

translate([0, 0, ride]) lower();
translate([0, 0, ride + plate_t + deck_gap]) upper();

for (s = standoff_xy)
    translate([s[0], s[1], ride + plate_t])
        standoff();

translate([0, plate_l / 2 + end_ext + 16, ride + plate_t + deck_gap + 20])
    sonar();

// Tires on the outer shafts, slotted discs in the lower-plate windows.
for (sx = [-1, 1], sy = [-1, 1]) {
    %translate([sx * (plate_w / 2 + 28), sy * wheelbase / 2, wheel_d / 2])
        rotate([0, 90, 0])
            cylinder(h = 26, d = wheel_d, center = true, $fn = 40);
    %translate([sx * encoder_x, sy * wheelbase / 2, ride + plate_t / 2])
        rotate([0, 90, 0])
            cylinder(h = 3, d = encoder_d, center = true, $fn = 40);
}

// Ghosts. Not printed. Each TT body sits in a post gap, shaft on the axle.
module tt_motor(sx, sy) {
    axle_y = sy * wheelbase / 2;
    body_y = sy * (wheelbase / 2 + tt_nose - tt_y / 2);
    gap_outer = plate_w / 2 + mount_overhang - mount_outer_t;
    body_x = sx * (gap_outer - mount_span / 2);
    axle_z = wheel_d / 2;
    color("#eab308")
        translate([body_x, body_y, axle_z])
            cube([tt_x, tt_y, tt_z], center = true);
    shaft_in = encoder_x - 2;
    shaft_out = plate_w / 2 + 28;
    color("#d6d3d1")
        translate([sx * (shaft_in + shaft_out) / 2, axle_y, axle_z])
            rotate([0, 90, 0])
                cylinder(h = shaft_out - shaft_in, d = tt_shaft_d, center = true, $fn = 16);
}

// The 43 mm board on the hole square, with a heatsink so it reads as the bridge.
module l298n() {
    z0 = ride + plate_t;
    color("#b91c1c")
        translate([0, l298_y, z0 + l298_t / 2])
            cube([l298_board, l298_board, l298_t], center = true);
    color("#3f3f46")
        translate([0, l298_y, z0 + l298_t + l298_sink[2] / 2])
            cube(l298_sink, center = true);
}

for (sx = [-1, 1], sy = [-1, 1])
    %tt_motor(sx, sy);
%l298n();
