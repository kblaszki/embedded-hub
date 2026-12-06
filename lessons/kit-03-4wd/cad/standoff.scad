// One post. Print four.
include <params.scad>

module standoff() {
    difference() {
        cylinder(h = deck_gap, d = 10, $fn = 40);
        translate([0, 0, -1])
            cylinder(h = deck_gap + 2, d = m3, $fn = 20);
        translate([0, 0, -0.05])
            cylinder(h = 2.8, d = nut_d, $fn = 6);
        translate([0, 0, deck_gap - 2.75])
            cylinder(h = 2.9, d = nut_d, $fn = 6);
    }
}

standoff();
