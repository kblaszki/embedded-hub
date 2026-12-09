// Preview of every part in place. Do not export this file to STL.
include <params.scad>
use <lower.scad>
use <upper.scad>
use <standoff.scad>
use <hanger.scad>
use <sonar.scad>
use <rear-sonar.scad>

translate([0, 0, ride]) lower();
translate([0, 0, ride + plate_t + deck_gap]) upper();

for (s = standoff_xy)
    translate([s[0], s[1], ride + plate_t])
        standoff();

translate([0, plate_l / 2 + 4, ride + plate_t + 6])
    rotate([90, 0, 0])
        hanger();

translate([0, plate_l / 2 + 16, ride + plate_t + deck_gap + 20])
    sonar();

// Under the rear edge, transducers pointing back.
translate([0, rear_sonar_y, ride - 3])
    rear_sonar();

// Tires on the outer shafts, slotted discs in the lower-plate windows.
for (sx = [-1, 1], sy = [-1, 1]) {
    %translate([sx * (plate_w / 2 + 28), sy * wheelbase / 2, wheel_d / 2])
        rotate([0, 90, 0])
            cylinder(h = 26, d = wheel_d, center = true, $fn = 40);
    %translate([sx * encoder_x, sy * wheelbase / 2, ride + plate_t / 2])
        rotate([0, 90, 0])
            cylinder(h = 3, d = encoder_d, center = true, $fn = 40);
}
