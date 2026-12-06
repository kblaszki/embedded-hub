// Modules only. No top-level geometry, so other files can `use` this.

module plate(w, l, t, r) {
    linear_extrude(t)
        offset(r = r)
            offset(delta = -r)
                square([w, l], center = true);
}

module hole_z(d, h) {
    cylinder(h = h, d = d, center = true, $fn = 24);
}

// Stadium slot, long axis along Y. Same idea as the slots in the kit plate.
module slot_y(length, width, h) {
    hull() {
        translate([0, -(length - width) / 2, 0]) hole_z(width, h);
        translate([0,  (length - width) / 2, 0]) hole_z(width, h);
    }
}
