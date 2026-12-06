// Line-sensor bar. Prints flat. Bolts to the lip on the lower plate.
include <params.scad>

module hanger() {
    bolt_z = ride + plate_t + 6;
    drop = bolt_z - hanger_bottom_z;
    difference() {
        translate([-48, -drop, 0])
            cube([96, drop + 8, 4]);
        for (x = [-hanger_hole_x, hanger_hole_x])
            translate([x, 0, -1])
                cylinder(h = 8, d = m3, $fn = 20);
        for (i = [-1, 0, 1], dx = [-line_hole, line_hole])
            translate([i * line_span + dx, 11 - bolt_z, 2])
                cube([m3, 14, 8], center = true);
    }
}

hanger();
