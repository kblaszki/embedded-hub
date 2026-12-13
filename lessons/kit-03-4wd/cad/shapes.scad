// Modules only. No top-level geometry, so other files can `use` this.

module plate(w, l, t, r) {
    linear_extrude(t)
        offset(r = r)
            offset(delta = -r)
                square([w, l], center = true);
}

// Both decks. The middle is w by l. Each end adds ext and is widen wider in total.
module deck_plate(w, l, t, r, ext, widen) {
    hw = w / 2;
    hh = l / 2;
    ew = hw + widen / 2;
    eh = hh + ext;
    linear_extrude(t)
        offset(r = r)
            offset(delta = -r)
                polygon([
                    [ ew,  eh], [-ew,  eh], [-ew,  hh], [-hw,  hh],
                    [-hw, -hh], [-ew, -hh], [-ew, -eh], [ ew, -eh],
                    [ ew, -hh], [ hw, -hh], [ hw,  hh], [ ew,  hh]
                ]);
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
