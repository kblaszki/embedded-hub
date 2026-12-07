// Small plate to print before the decks. Drop each real part on its pattern.
include <params.scad>
use <shapes.scad>

module gauge() {
    difference() {
        cube([156, 112, 3]);
        translate([7.5, 7.5, 2.4]) cube([69.6, 54.4, 1.2]);
        for (h = uno_holes)
            translate([8 + h[0], 8 + h[1], -1])
                cylinder(h = 6, d = m3, $fn = 20);
        translate([108 - 22, 8, 2.4]) cube([44, 44, 1.2]);
        for (sx = [-1, 1], sy = [-1, 1])
            translate([108 + sx * l298_pitch / 2, 30 + sy * l298_pitch / 2, -1])
                cylinder(h = 6, d = m3, $fn = 20);
        // Same pair as the deck: edge notch, then 19 mm of plate, then the inner foot.
        translate([156 - mount_bite / 2 + 0.5, 78, 1.5])
            cube([mount_bite + 1, mount_l, 6], center = true);
        translate([156 - mount_inner, 78, 1.5])
            cube([mount_w, mount_l, 6], center = true);
        translate([58, 96, -1]) cylinder(h = 6, d = 2.4, $fn = 16);
        translate([58 + sg90_pitch, 96, -1]) cylinder(h = 6, d = 2.4, $fn = 16);
        translate([100, 96, -1]) cylinder(h = 6, d = m2, $fn = 16);
        translate([100 + hcsr04_pitch, 96, -1]) cylinder(h = 6, d = m2, $fn = 16);
    }
    translate([8, 8, 3]) cube([3, 3, 1.4]);
    translate([127, 49, 3]) cube([3, 3, 1.4]);
}

gauge();
