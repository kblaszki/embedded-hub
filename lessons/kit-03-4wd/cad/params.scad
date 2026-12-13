// Shared sizes. Included by every part file. No geometry here.

plate_w = 116;
plate_l = 190;
plate_t = 4;
corner_r = 4;
// Both decks. Each end grows by end_ext, and that added band is end_widen
// wider than the middle (half of that on each side).
end_ext = 30;
end_widen = 50;
deck_gap = 38;   // clear air between the two plates
ride = 17;       // plate bottom above the floor

wheelbase = 120; // front axle to rear axle
wheel_d = 65;

// Motor post. Two per motor, 12.5 mm along the car, 23 mm above the plate.
// The inner post is 3.6 mm thick. The outer one is 2.5 mm thick and stands 0.5 mm past the side edge, from the bottom of the plate.
// mount_span is the clear gap between the facing faces of one pair.
mount_l = 12.5;
mount_t = 3.6;
mount_outer_t = 2.5;
mount_overhang = 0.5;
mount_h = 23;
mount_span = 19;
mount_off = 21;          // posts sit this far toward the centre of the car from the axle
mount_hole = 3.2;        // M3 clearance
mount_hole_z = [2.5, 19.5]; // hole centres, above the plate top

l298_pitch = 37;
l298_y = 0;
l298_board = 43; // module outline, centred on the hole square
l298_gap = 1;    // clear air between the board edge and the side slots
l298_slot_l = 8; // along the board edge
l298_slot_w = 4; // away from the board
l298_slot_x = l298_board / 2 + l298_gap + l298_slot_w / 2;
l298_t = 1.6;
l298_sink = [16, 24, 22]; // heatsink on the preview, x by y by height

// Preview only, in assembly.scad. A typical yellow TT body, not a measured sample.
// tt_x fits in the 19 mm post gap. The axle is tt_nose in from the outer end.
tt_x = 18;
tt_y = 64;
tt_z = 22;
tt_nose = 12;
tt_shaft_d = 5.5;

m3 = 3.4;
m2 = 2.2;
nut_d = 6.5;

standoff_xy = [
    [-42,  86],
    [ 42,  86],
    [-42, -86],
    [ 42, -86]
];

// Uno R3 holes. Origin is the lower-left of the PCB, USB edge at local x = 0.
uno_holes = [
    [13.97,  2.54],
    [15.24, 50.80],
    [66.04,  7.62],
    [66.04, 35.56]
];
uno_x0 = -53.34 / 2;   // board centred; local +y runs to world +X
uno_y0 = -(plate_l / 2 + end_ext); // USB edge on the rear of the plate; local +x runs to world +Y

sg90_pitch = 27.2;
servo_y = plate_l / 2 + end_ext - 22; // 22 mm in from the outer front edge

hcsr04_pitch = 41;

hanger_hole_x = 28;
hanger_bottom_z = 3;
line_span = 28;
line_hole = 6;

encoder_d = 25.75; // slotted disc on the inner shaft, drawn in the assembly only
// Slot the disc passes through: 7 mm across the car, 20 mm along it, centred on the axle.
// 25 mm from the side edge would leave 0.6 mm before the inner foot, so the outer face sits at 26 mm.
encoder_w = 7;
encoder_l = 20;
encoder_from_edge = 26;
encoder_x = plate_w / 2 - encoder_from_edge - encoder_w / 2;

// Ears of the plate, one each side, midway between the axles.
// 35 mm along the car, 25 mm sticking out past the side edge.
side_l = 35;
side_w = 25;
side_y = 0;

// Rear HC-SR04. Two M3 holes in the lower plate; the bar carries the module.
rear_sonar_x = hanger_hole_x;       // ±28, same bolt span as the front lip
rear_sonar_y = -plate_l / 2 + 8;    // -87, in from the rear edge
rear_sonar_pitch = 18;              // bolt line to the module holes, on the bar
