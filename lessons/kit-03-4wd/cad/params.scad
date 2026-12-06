// Shared sizes. Included by every part file. No geometry here.

plate_w = 116;
plate_l = 190;
plate_t = 4;
corner_r = 4;
deck_gap = 38;   // clear air between the two plates
ride = 17;       // plate bottom above the floor

wheelbase = 120; // front axle to rear axle
wheel_d = 65;

// One slot per motor, as on the kit's lower acrylic plate.
// The stock motor-mount-tt bracket screws through the slot.
slot_l = 30;
slot_w = 5;
slot_x = 48;     // slot centre, left or right of the car centre

l298_pitch = 37;
l298_y = 0;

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
uno_y0 = -plate_l / 2; // USB edge on the rear of the plate; local +x runs to world +Y

sg90_pitch = 27.2;
servo_y = plate_l / 2 - 22;

hcsr04_pitch = 41;

hanger_hole_x = 28;
hanger_bottom_z = 3;
line_span = 28;
line_hole = 6;

encoder_d = 25.75; // ghost only: disc on the inner shaft
