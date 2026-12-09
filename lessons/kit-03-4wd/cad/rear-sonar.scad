// Rear HC-SR04 bar. Prints flat. Bolts under the rear edge of the lower plate.
include <params.scad>

module rear_sonar() {
    difference() {
        hull() {
            for (x = [-rear_sonar_x, rear_sonar_x])
                translate([x, 0, 0]) cylinder(d = 8, h = 3, $fn = 24);
            for (x = [-hcsr04_pitch / 2, hcsr04_pitch / 2])
                translate([x, -rear_sonar_pitch, 0]) cylinder(d = 8, h = 3, $fn = 24);
        }
        for (x = [-rear_sonar_x, rear_sonar_x])
            translate([x, 0, -1]) cylinder(h = 6, d = m3, $fn = 20);
        for (x = [-hcsr04_pitch / 2, hcsr04_pitch / 2])
            translate([x, -rear_sonar_pitch, -1]) cylinder(h = 6, d = m2, $fn = 16);
    }
}

rear_sonar();
