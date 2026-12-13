// Upper deck. Flat plate: Uno, battery straps, servo, a window over the bridge.
include <params.scad>
use <shapes.scad>

module upper() {
    difference() {
        deck_plate(plate_w, plate_l, plate_t, corner_r, end_ext, end_widen);
        for (h = uno_holes)
            translate([uno_x0 + h[1], uno_y0 + h[0], plate_t / 2])
                hole_z(m3, plate_t + 2);
        translate([0, l298_y, plate_t / 2])
            cube([52, 46, plate_t + 2], center = true);
        translate([0, servo_y, plate_t / 2])
            cube([13.6, 23, plate_t + 2], center = true);
        for (x = [-sg90_pitch / 2, sg90_pitch / 2])
            translate([x, servo_y, plate_t / 2])
                hole_z(2.4, plate_t + 2);
        for (p = [[22, -58], [52, -58], [22, -42], [52, -42]])
            translate([p[0], p[1], plate_t / 2])
                cube([5, 12, plate_t + 2], center = true);
        for (s = standoff_xy)
            translate([s[0], s[1], plate_t / 2])
                hole_z(m3, plate_t + 2);
    }
}

upper();
