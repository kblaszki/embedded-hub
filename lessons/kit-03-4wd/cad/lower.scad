// Lower deck. Flat plate: motor-bracket feet, encoder windows, bridge holes, posts, lips.
include <params.scad>
use <shapes.scad>

module lower() {
    difference() {
        union() {
            plate(plate_w, plate_l, plate_t, corner_r);
            translate([-46, plate_l / 2 - 4, plate_t])
                cube([92, 4, 12]);
            // 25 mm out past the side edge, 35 mm along the car, centred between the axles.
            // The extra 0.2 mm overlaps the plate so the ear joins it.
            for (sx = [-1, 1])
                translate([sx * (plate_w / 2 + side_w / 2 - 0.1), side_y, plate_t / 2])
                    cube([side_w + 0.2, side_l, plate_t], center = true);
        }
        // 12.5 mm along the side. The 3.6 mm width is centred on the outer
        // edge, so the plate loses 1.8 mm and the notch stays open outward.
        for (sx = [-1, 1], sy = [-1, 1]) {
            // The bracket feet are not on the axle. They sit mount_off toward the centre.
            mount_y = sy * (wheelbase / 2 - mount_off);
            translate([sx * (plate_w / 2 - mount_bite / 2 + 0.5), mount_y, plate_t / 2])
                cube([mount_bite + 1, mount_l, plate_t + 2], center = true);
            // Other side of the motor: a closed 12.5 x 3.6 mm hole.
            // 19 mm of plate stays between this hole and the inner face of the notch.
            translate([sx * (plate_w / 2 - mount_inner), mount_y, plate_t / 2])
                cube([mount_w, mount_l, plate_t + 2], center = true);
            // Disc on the inner shaft. A 7 x 20 mm slot, centred on the axle.
            translate([sx * encoder_x, sy * wheelbase / 2, plate_t / 2])
                cube([encoder_w, encoder_l, plate_t + 2], center = true);
        }
        for (sx = [-1, 1], sy = [-1, 1])
            translate([sx * l298_pitch / 2, l298_y + sy * l298_pitch / 2, plate_t / 2])
                hole_z(m3, plate_t + 2);
        // 8 x 4 mm, one each side of the module, 1 mm clear of a 43 mm board.
        for (sx = [-1, 1])
            translate([sx * l298_slot_x, l298_y, plate_t / 2])
                cube([l298_slot_w, l298_slot_l, plate_t + 2], center = true);
        for (s = standoff_xy)
            translate([s[0], s[1], plate_t / 2])
                hole_z(m3, plate_t + 2);
        translate([0, l298_y, plate_t / 2])
            cube([16, 16, plate_t + 2], center = true);
        for (x = [-hanger_hole_x, hanger_hole_x])
            translate([x, plate_l / 2 - 2, plate_t + 6])
                rotate([-90, 0, 0]) hole_z(m3, 12);
        // Rear HC-SR04 bar bolts here. The module itself is on rear-sonar.scad.
        for (x = [-rear_sonar_x, rear_sonar_x])
            translate([x, rear_sonar_y, plate_t / 2])
                hole_z(m3, plate_t + 2);
    }
}

lower();
