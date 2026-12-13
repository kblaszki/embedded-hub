// Lower deck. Flat plate, the same at both ends.
include <params.scad>
use <shapes.scad>

// Middle is plate_w wide. Each end adds end_ext and is end_widen wider in total.
module lower_deck_plate() {
    hw = plate_w / 2;
    hh = plate_l / 2;
    ew = hw + end_widen / 2;
    eh = hh + end_ext;
    linear_extrude(plate_t)
        offset(r = corner_r)
            offset(delta = -corner_r)
                polygon([
                    [ ew,  eh], [-ew,  eh], [-ew,  hh], [-hw,  hh],
                    [-hw, -hh], [-ew, -hh], [-ew, -eh], [ ew, -eh],
                    [ ew, -hh], [ hw, -hh], [ hw,  hh], [ ew,  hh]
                ]);
}

module lower() {
    difference() {
        union() {
            lower_deck_plate();
            // 25 mm out past the side edge, 35 mm along the car, centred between the axles.
            // The extra 0.2 mm overlaps the plate so the ear joins it.
            for (sx = [-1, 1])
                translate([sx * (plate_w / 2 + side_w / 2 - 0.1), side_y, plate_t / 2])
                    cube([side_w + 0.2, side_l, plate_t], center = true);
            // Posts stand on the plate. The 0.2 mm overlap joins each one to it.
            for (sx = [-1, 1], sy = [-1, 1]) {
                mount_y = sy * (wheelbase / 2 - mount_off);
                outer_x = sx > 0
                    ? plate_w / 2 - mount_outer_t + mount_overhang
                    : -plate_w / 2 - mount_overhang;
                gap_face = plate_w / 2 + mount_overhang - mount_outer_t - mount_span;
                inner_x = sx > 0 ? gap_face - mount_t : -gap_face;
                translate([outer_x, mount_y - mount_l / 2, plate_t - 0.2])
                    cube([mount_outer_t, mount_l, mount_h + 0.2]);
                translate([inner_x, mount_y - mount_l / 2, plate_t - 0.2])
                    cube([mount_t, mount_l, mount_h + 0.2]);
            }
        }
        for (sx = [-1, 1], sy = [-1, 1]) {
            mount_y = sy * (wheelbase / 2 - mount_off);
            // Disc on the inner shaft. A 7 x 20 mm slot, centred on the axle.
            translate([sx * encoder_x, sy * wheelbase / 2, plate_t / 2])
                cube([encoder_w, encoder_l, plate_t + 2], center = true);
            // Screw through each post, across the car.
            outer_cx = sx * (plate_w / 2 + mount_overhang - mount_outer_t / 2);
            inner_cx = sx * (plate_w / 2 + mount_overhang - mount_outer_t - mount_span - mount_t / 2);
            for (cx = [outer_cx, inner_cx], hz = mount_hole_z)
                translate([cx, mount_y, plate_t + hz])
                    rotate([0, 90, 0])
                        cylinder(h = mount_t + 2, d = mount_hole, center = true, $fn = 16);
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
    }
}

lower();
