// Printed decks for the kit-03 4WD robot.
// Preview:        openscad chassis.scad
// One STL:        openscad -o lower.stl -D 'part="lower"' chassis.scad
// Do not export part="assembly".

/* [Render] */
part = "assembly"; // [assembly, gauge, lower, upper, standoff, hanger, sonar]

/* [Decks] */
plate_w = 116;
plate_l = 190;
plate_t = 4;
deck_gap = 38; // air between the decks, heatsink lives here
corner_r = 4;

/* [Track] */
track = 170;       // shaft centre to shaft centre, left-right
wheelbase = 120;   // shaft centre to shaft centre, front-rear
wheel_d = 65;

/* [TT motor] */
// Yellow gearbox: shaft out of the side face, wire tabs on the can.
tt_thick = 18.8;              // body along the shaft
tt_height = 22.5;
tt_shaft_above_bottom = 11.25;
tt_gearbox_len = 37;
tt_can_len = 33;
tt_shaft_from_joint = 25.8;   // can/gearbox joint to the shaft, toward the can
tt_hole_from_shaft = 20.8;    // shaft centre to the M3 pair, toward the tabs
tt_hole_pitch = 17.6;         // vertical, one hole above the other
tt_gap = 0.4;                 // cheek-to-body air, closed by the proud nut
cheek_t = 7;
// The gearbox shaft exits both faces. The tire is on the outer end.
// The inner end carries the slotted disc (encoder-disc-tt).
encoder_d = 25.75;
encoder_t = 3.5;
encoder_clear = 3;            // radial air around the disc
shaft_stickout = 10;

/* [Bridge, servo, sonar] */
l298_pitch = 37;
l298_board = 43;
l298_y = 22;                  // bridge centre, ahead of the Uno
boss_h = 6;
boss_d = 11;
sg90_pitch = 27.2;
sg90_body = [12.6, 23.0];     // slot the body hangs through
hcsr04_pitch = 41;

/* [Hanger] */
hanger_hole_x = 30;
hanger_bottom_z = 2;          // lower edge of the hanger above the floor
line_span = 28;               // centre to centre of the three line modules
line_hole = 6;                // half-spacing of one module's screw pair

/* [Hidden] */
shaft_z = wheel_d / 2;
plate_top = shaft_z - tt_shaft_above_bottom;
ground_clearance = plate_top - plate_t;
upper_z = plate_top + deck_gap;
nut_press = 6.5;   // M3 nut, snug press into a post or boss
nut_t = 2.4;
m3 = 3.4;
m2 = 2.2;

echo(str("ground clearance ", ground_clearance, " mm"));
echo(str("shaft Z ", shaft_z, " mm  plate top ", plate_top, " mm"));
echo(str("upper deck bottom Z ", upper_z, " mm  gap ", deck_gap, " mm"));
assert(ground_clearance > 8, "deck would drag; lower wheel_d or tt_shaft_above_bottom");
assert(track / 2 - tt_thick / 2 > plate_w / 2, "plate is wider than the motors");
assert(tt_hole_from_shaft < tt_shaft_from_joint, "hole pair would sit past the can joint");

module m3_x(len) {
    rotate([0, 90, 0]) cylinder(h = len, d = m3, center = true, $fn = 24);
}

module m3_y(len) {
    rotate([-90, 0, 0]) cylinder(h = len, d = m3, center = true, $fn = 24);
}

module m3_z(len) {
    cylinder(h = len, d = m3, center = true, $fn = 24);
}

module hex_z(d, h) {
    cylinder(h = h, d = d, $fn = 6);
}

// Local motor frame: +X inboard, +Y toward the wire tabs, origin on the shaft.
function wx(sx, xl) = sx * track / 2 - sx * xl;
function wy(sy, yl) = sy * wheelbase / 2 + sy * yl;

module box_motor(sx, sy, a, b) {
    xa = wx(sx, a[0]);
    xb = wx(sx, b[0]);
    ya = wy(sy, a[1]);
    yb = wy(sy, b[1]);
    translate([min(xa, xb), min(ya, yb), shaft_z + min(a[2], b[2])])
        cube([abs(xb - xa), abs(yb - ya), abs(b[2] - a[2])]);
}

module deck_plate(z) {
    translate([0, 0, z])
        linear_extrude(plate_t)
            offset(r = corner_r)
                offset(delta = -corner_r)
                    square([plate_w, plate_l], center = true);
}

module one_cradle(sx, sy) {
    y0 = tt_shaft_from_joint - tt_gearbox_len - 2;
    y1 = tt_shaft_from_joint + 2;
    z_floor = -tt_shaft_above_bottom;
    face = tt_thick / 2 + tt_gap;
    x_in = track / 2 - plate_w / 2 + 4;
    // Shelf under the gearbox only. The cheek stands beside it, with a
    // lower link under the nut pocket so the shelf, cheek and arm are one piece.
    box_motor(sx, sy,
        [-tt_thick / 2 + 1.5, y0, z_floor - plate_t],
        [tt_thick / 2, y1, z_floor]);
    box_motor(sx, sy,
        [tt_thick / 2, y0, z_floor - plate_t],
        [face + 3.6, y1, -tt_hole_pitch / 2 - 4.2]);
    box_motor(sx, sy,
        [face, y0, z_floor - plate_t],
        [face + cheek_t, y1, tt_hole_pitch / 2 + 6]);
    box_motor(sx, sy,
        [face + 3.6, y0, z_floor - plate_t],
        [x_in, y1, z_floor]);
}

module cradle_voids(sx, sy) {
    face = tt_thick / 2 + tt_gap;
    mid = face + cheek_t / 2;
    y0 = tt_shaft_from_joint - tt_gearbox_len - 2;
    top = tt_hole_pitch / 2 + 6.6;
    hy = tt_hole_from_shaft;
    for (hz = [-tt_hole_pitch / 2, tt_hole_pitch / 2])
        translate([wx(sx, mid), wy(sy, hy), shaft_z + hz])
            m3_x(cheek_t + 6);
    // Upper nut: a 7.2 mm chute open at the top of the cheek.
    // Floor of the chute puts the nut centre on the hole.
    box_motor(sx, sy,
        [face - 0.2, hy - 3.6, tt_hole_pitch / 2 - nut_t / 2],
        [face + 2.0, hy + 3.6, top]);
    // Lower nut: same pocket, open at the shaft end of the cheek.
    box_motor(sx, sy,
        [face - 0.2, y0 - 0.8, -tt_hole_pitch / 2 - 3.6],
        [face + 2.0, hy + 3.6, -tt_hole_pitch / 2 + 3.6]);
    // Window for the inner shaft and the encoder disc. The tire stays
    // on the outer shaft, so this cut runs inboard from the inner face.
    translate([wx(sx, tt_thick / 2 - 0.4), wy(sy, 0), shaft_z])
        rotate([0, sx > 0 ? -90 : 90, 0])
            cylinder(h = shaft_stickout + encoder_t + 4,
                d = encoder_d + 2 * encoder_clear, $fn = 48);
}

module l298_bosses() {
    for (sx = [-1, 1], sy = [-1, 1])
        translate([sx * l298_pitch / 2, l298_y + sy * l298_pitch / 2, plate_top])
            cylinder(h = boss_h, d = boss_d, $fn = 32);
}

module l298_voids() {
    for (sx = [-1, 1], sy = [-1, 1]) {
        translate([sx * l298_pitch / 2, l298_y + sy * l298_pitch / 2, plate_top + boss_h / 2])
            m3_z(boss_h + plate_t + 4);
        translate([sx * l298_pitch / 2, l298_y + sy * l298_pitch / 2, plate_top - plate_t - 0.1])
            hex_z(nut_press, 2.8);
    }
}

module front_tab() {
    translate([-50, plate_l / 2 - 4, plate_top])
        cube([100, 4, 18]);
}

module front_tab_voids() {
    for (x = [-hanger_hole_x, hanger_hole_x])
        translate([x, plate_l / 2 - 2, plate_top + 8])
            m3_y(12);
}

module lower_world() {
    difference() {
        union() {
            deck_plate(plate_top - plate_t);
            front_tab();
            l298_bosses();
            for (sx = [-1, 1], sy = [-1, 1])
                one_cradle(sx, sy);
        }
        l298_voids();
        front_tab_voids();
        for (s = standoff_xy)
            translate([s[0], s[1], plate_top - plate_t / 2])
                m3_z(plate_t + 6);
        for (sx = [-1, 1], sy = [-1, 1])
            cradle_voids(sx, sy);
    }
}

// Uno R3 holes, origin at the lower-left of the PCB, USB edge on local X = 0.
uno_holes = [
    [13.97, 2.54],
    [15.24, 50.80],
    [66.04, 7.62],
    [66.04, 35.56]
];
uno_x0 = -plate_w / 2 + 4;
uno_y0 = -plate_l / 2;

function uno_wx(h) = uno_x0 + h[1];
function uno_wy(h) = uno_y0 + h[0];

standoff_xy = [
    [-46, plate_l / 2 - 14],
    [46, plate_l / 2 - 14],
    [-46, 8],
    [46, -plate_l / 2 + 14],
    [12, -plate_l / 2 + 14]
];

module uno_bosses() {
    for (h = uno_holes)
        translate([uno_wx(h), uno_wy(h), upper_z + plate_t])
            cylinder(h = boss_h, d = 9, $fn = 28);
}

module uno_voids() {
    for (h = uno_holes) {
        translate([uno_wx(h), uno_wy(h), upper_z + plate_t + boss_h / 2])
            m3_z(boss_h + plate_t + 4);
        translate([uno_wx(h), uno_wy(h), upper_z + plate_t + boss_h - 3])
            hex_z(nut_press, 3.2);
    }
}

module upper_world() {
    servo_y = plate_l / 2 - 18;
    difference() {
        union() {
            deck_plate(upper_z);
            uno_bosses();
        }
        uno_voids();
        translate([0, l298_y, upper_z + plate_t / 2])
            cube([l298_board + 14, l298_board + 14, plate_t + 4], center = true);
        translate([0, servo_y, upper_z + plate_t / 2])
            cube([sg90_body[0] + 1, sg90_body[1], plate_t + 4], center = true);
        for (x = [-sg90_pitch / 2, sg90_pitch / 2])
            translate([x, servo_y, upper_z - 1])
                cylinder(h = plate_t + 2, d = 2.4, $fn = 18);
        // Two ties across the rear-right holder.
        for (p = [[20, -62], [50, -62], [20, -46], [50, -46]])
            translate([p[0], p[1], upper_z + plate_t / 2])
                cube([5, 12, plate_t + 4], center = true);
        for (s = standoff_xy)
            translate([s[0], s[1], upper_z + plate_t / 2])
                m3_z(plate_t + 4);
    }
}

module standoff() {
    difference() {
        cylinder(h = deck_gap, d = 10, $fn = 40);
        translate([0, 0, -1])
            cylinder(h = deck_gap + 2, d = m3, $fn = 20);
        translate([0, 0, -0.05])
            hex_z(nut_press, 2.8);
        translate([0, 0, deck_gap - 2.75])
            hex_z(nut_press, 2.9);
    }
}

module hanger_print() {
    // Print flat. +Y in this module is up once the hanger is bolted on,
    // and Y = 0 is the bolt line.
    hole_z = plate_top + 8;
    drop = hole_z - hanger_bottom_z;
    difference() {
        translate([-48, -drop, 0])
            cube([96, drop + 8, 4]);
        for (x = [-hanger_hole_x, hanger_hole_x])
            translate([x, 0, -1])
                cylinder(h = 8, d = m3, $fn = 20);
        // Slots land on world Z 4..18 mm, so the modules can sit a few mm up.
        for (i = [-1, 0, 1], dx = [-line_hole, line_hole])
            translate([i * line_span + dx, 11 - hole_z, 2])
                cube([m3, 14, 8], center = true);
    }
}

module hanger_installed() {
    translate([0, plate_l / 2 + 4, plate_top + 8])
        rotate([90, 0, 0])
            hanger_print();
}

module sonar_bracket() {
    difference() {
        hull() {
            translate([-hcsr04_pitch / 2, 0, 0]) cylinder(d = 10, h = 3, $fn = 28);
            translate([hcsr04_pitch / 2, 0, 0]) cylinder(d = 10, h = 3, $fn = 28);
            translate([0, -14, 0]) cylinder(d = 12, h = 3, $fn = 28);
        }
        translate([-hcsr04_pitch / 2, 0, -1]) cylinder(h = 8, d = m2, $fn = 16);
        translate([hcsr04_pitch / 2, 0, -1]) cylinder(h = 8, d = m2, $fn = 16);
        translate([-4, -14, -1]) cylinder(h = 8, d = m3, $fn = 16);
        translate([4, -14, -1]) cylinder(h = 8, d = m3, $fn = 16);
    }
}

module gauge() {
    difference() {
        translate([0, 0, 0]) cube([156, 112, 3]);
        // Uno outline, 1 mm oversize, USB corner at (8, 8).
        translate([7.5, 7.5, 2.4]) cube([69.6, 54.4, 1.2]);
        for (h = uno_holes)
            translate([8 + h[0], 8 + h[1], -1])
                cylinder(h = 6, d = m3, $fn = 20);
        // L298N outline.
        translate([108 - l298_board / 2 - 0.5, 30 - l298_board / 2 - 0.5, 2.4])
            cube([l298_board + 1, l298_board + 1, 1.2]);
        for (sx = [-1, 1], sy = [-1, 1])
            translate([108 + sx * l298_pitch / 2, 30 + sy * l298_pitch / 2, -1])
                cylinder(h = 6, d = m3, $fn = 20);
        // TT pair, SG90, HC-SR04.
        translate([18, 82, -1]) cylinder(h = 6, d = m3, $fn = 20);
        translate([18, 82 + tt_hole_pitch, -1]) cylinder(h = 6, d = m3, $fn = 20);
        translate([46, 86, -1]) cylinder(h = 6, d = m2, $fn = 16);
        translate([46 + sg90_pitch, 86, -1]) cylinder(h = 6, d = m2, $fn = 16);
        translate([90, 86, -1]) cylinder(h = 6, d = m2, $fn = 16);
        translate([90 + hcsr04_pitch, 86, -1]) cylinder(h = 6, d = m2, $fn = 16);
    }
    // Nubs: Uno USB corner, L298N +X+Y, TT lower hole.
    translate([8, 8, 3]) cube([3, 3, 1.4]);
    translate([108 + l298_board / 2 - 3, 30 + l298_board / 2 - 3, 3]) cube([3, 3, 1.4]);
    translate([12, 82 - 5, 3]) cube([3, 3, 1.4]);
}

module ghosts() {
    for (sx = [-1, 1], sy = [-1, 1]) {
        %box_motor(sx, sy,
            [-tt_thick / 2, tt_shaft_from_joint - tt_gearbox_len, -tt_height / 2],
            [tt_thick / 2, tt_shaft_from_joint, tt_height / 2]);
        %box_motor(sx, sy,
            [-9.2, tt_shaft_from_joint, -9.2],
            [9.2, tt_shaft_from_joint + tt_can_len, 9.2]);
        %translate([sx * (track / 2 + tt_thick / 2 + 14), sy * wheelbase / 2, shaft_z])
            rotate([0, 90, 0])
                cylinder(h = 26, d = wheel_d, center = true, $fn = 48);
        %translate([wx(sx, tt_thick / 2 + shaft_stickout / 2), wy(sy, 0), shaft_z])
            rotate([0, 90, 0])
                cylinder(h = shaft_stickout, d = 5.5, center = true, $fn = 16);
        %translate([wx(sx, tt_thick / 2 + encoder_t / 2 + 0.8), wy(sy, 0), shaft_z])
            rotate([0, 90, 0])
                cylinder(h = encoder_t, d = encoder_d, center = true, $fn = 40);
    }
    %translate([0, l298_y, plate_top + boss_h + 1])
        cube([l298_board, l298_board, 2], center = true);
    %translate([uno_x0, uno_y0, upper_z + plate_t + boss_h])
        cube([53.34, 68.58, 1.6]);
}

module assembly() {
    lower_world();
    upper_world();
    for (s = standoff_xy)
        translate([s[0], s[1], plate_top])
            standoff();
    hanger_installed();
    translate([0, plate_l / 2 + 18, upper_z + plate_t + 16])
        sonar_bracket();
    ghosts();
}

if (part == "assembly") assembly();
else if (part == "lower") translate([0, 0, -(plate_top - plate_t)]) lower_world();
else if (part == "upper") translate([0, 0, -upper_z]) upper_world();
else if (part == "standoff") standoff();
else if (part == "hanger") hanger_print();
else if (part == "sonar") sonar_bracket();
else if (part == "gauge") gauge();
else echo(str("unknown part ", part));
