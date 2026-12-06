// Strap for the HC-SR04. The small holes are the module, the large pair takes a cable tie.
include <params.scad>

module sonar() {
    difference() {
        hull() {
            translate([-hcsr04_pitch / 2, 0, 0]) cylinder(d = 10, h = 3, $fn = 28);
            translate([ hcsr04_pitch / 2, 0, 0]) cylinder(d = 10, h = 3, $fn = 28);
            translate([0, -14, 0]) cylinder(d = 12, h = 3, $fn = 28);
        }
        translate([-hcsr04_pitch / 2, 0, -1]) cylinder(h = 8, d = m2, $fn = 16);
        translate([ hcsr04_pitch / 2, 0, -1]) cylinder(h = 8, d = m2, $fn = 16);
        translate([-4, -14, -1]) cylinder(h = 8, d = m3, $fn = 16);
        translate([ 4, -14, -1]) cylinder(h = 8, d = m3, $fn = 16);
    }
}

sonar();
