// Lower deck. Flat plate: four motor slots, bridge holes, posts, a short front lip.
include <params.scad>
use <shapes.scad>

module lower() {
    difference() {
        union() {
            plate(plate_w, plate_l, plate_t, corner_r);
            translate([-46, plate_l / 2 - 4, plate_t])
                cube([92, 4, 12]);
        }
        for (sx = [-1, 1], sy = [-1, 1])
            translate([sx * slot_x, sy * wheelbase / 2, plate_t / 2])
                slot_y(slot_l, slot_w, plate_t + 2);
        for (sx = [-1, 1], sy = [-1, 1])
            translate([sx * l298_pitch / 2, l298_y + sy * l298_pitch / 2, plate_t / 2])
                hole_z(m3, plate_t + 2);
        for (s = standoff_xy)
            translate([s[0], s[1], plate_t / 2])
                hole_z(m3, plate_t + 2);
        translate([0, l298_y, plate_t / 2])
            cube([16, 16, plate_t + 2], center = true);
        for (x = [-hanger_hole_x, hanger_hole_x])
            translate([x, plate_l / 2 - 2, plate_t + 6])
                rotate([-90, 0, 0]) hole_z(m3, 12);
    }
}

lower();
