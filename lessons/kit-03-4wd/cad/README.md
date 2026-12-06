# Printed chassis for the 4WD kit

Parametric replacement for the two acrylic decks in `kit-03-4wd`. The kit plates are not the hole pattern: each part is screwed to holes that belong to that part. Lessons stay as they are. This folder is the mechanical design only.

The model is a lower deck (four TT motors and the L298N), an upper deck (Uno, 4×AA holder, SG90), tubes between them, a front hanger for the three line sensors, a small bracket for the HC-SR04, and a gauge to print before any large plate.

## Coordinate frame

X is left–right, Y is forward, Z is up. Z = 0 is the floor. The origin is the centre of the decks. Each TT gearbox has a shaft on both faces: the tire is on the outer end, and the slotted disc (`encoder-disc-tt`) is on the inner end. Wire tabs point away from the centre, front pair forward and rear pair backward, and the leads are dressed inward to the bridge screws. `OUT1`/`OUT2` face the left pair, `OUT3`/`OUT4` the right pair.

OpenSCAD is not installed here. Export needs a local install:

```bash
sudo apt update && sudo apt install -y openscad
```

Then, from this directory:

```bash
openscad -o /tmp/kit03-gauge.stl -D 'part="gauge"' chassis.scad
openscad -o /tmp/kit03-lower.stl -D 'part="lower"' chassis.scad
openscad -o /tmp/kit03-upper.stl -D 'part="upper"' chassis.scad
openscad -o /tmp/kit03-standoff.stl -D 'part="standoff"' chassis.scad
openscad -o /tmp/kit03-hanger.stl -D 'part="hanger"' chassis.scad
openscad -o /tmp/kit03-sonar.stl -D 'part="sonar"' chassis.scad
```

Print four copies of the standoff file (five, if you keep the mid-left post). Do not export `part="assembly"`; that view is the stacked preview. Do not commit the STL files.

Opening `chassis.scad` in OpenSCAD shows the assembled preview. The Customizer panel edits the same numbers as the top of the file.

## Print the gauge first

`gauge` is one small plate with five patterns. Seat the real part on each pattern before changing a number:

| Nub | Pattern | Default | What to check |
| --- | --- | --- | --- |
| square at the outline corner | Uno R3, USB beside the nub | official Ø3.2 holes, not a rectangle | all four screws pass |
| square at +X +Y | L298N | 37 mm pitch, 43 mm board | change `l298_pitch` if a hole misses |
| square under the pair | TT gearbox holes | 17.6 mm, one above the other | change `tt_hole_pitch` |
| none | SG90 ears | 27.2 mm | change `sg90_pitch` |
| none | HC-SR04 | 41 mm | change `hcsr04_pitch` |

Also measure, on one motor, the distance from the shaft centre to the mounting-hole centre along the gearbox toward the wire tabs. The default `tt_hole_from_shaft` is 20.8 mm. Clones move this by a few millimetres. That number slides the cheek holes along the motor. It does not change the gauge.

Hole positions that are already fixed from the Uno R3 board file (lower-left of the PCB, USB edge on the left, millimetres): (13.97, 2.54), (15.24, 50.80), (66.04, 7.62), (66.04, 35.56). The outline is 68.58 × 53.34 mm.

## What each part does

- **lower** — 4 mm deck. A cradle at each corner holds the yellow TT gearbox. The motor drops in from above. The outer shaft is clear for the tire. The inner shaft passes through a round window in the cheek, sized for the slotted disc (`encoder_d`, default 25.75 mm) plus `encoder_clear` of radial air. The two M3 screws sit beside that window, on the can side of the shaft, and come from the inboard side. The nut pockets are square chutes: the upper nut drops in from the top of the cheek, the lower nut slides in from the shaft end. The nut can turn in the chute until the screw bites. The L298N sits on 6 mm bosses, heatsink up, screw terminals open. A front tab takes the hanger.
- **upper** — same outline, high enough that the bridge heatsink is in open air (`deck_gap`, default 38 mm). A window over the bridge leaves the screws reachable. Uno mounting bosses use the real R3 holes; USB points backward and hangs off the rear edge. The 4×AA holder is strapped on the rear right, switch reachable from behind. SG90 ears screw down at the front, body through a slot, shaft up, sweep left open.
- **standoff** — tube for the gap between the decks. Press an M3 nut into each end. One M3×10 from above, one from below.
- **hanger** — prints flat. Bolt it to the front tab so it hangs ahead of the decks. Three pairs of vertical slots set the line-sensor height. The modules need to sit a few millimetres above the floor; slide them and tighten.
- **sonar** — flat strap for the HC-SR04. The two small holes are the module, the two larger holes take a cable tie around the servo horn. Fit the horn only after the servo has been powered at 90°.

## Screws

| Joint | Screw | Note |
| --- | --- | --- |
| TT cheek, 8 total | M3×16 + nut | tip stays inside the gearbox, short of the wheel face |
| L298N, 4 | M3×12 + nut | nut is trapped under the lower deck |
| Deck posts | M3×10 + nut, both ends | four or five posts |
| Hanger, 2 | M3×12 + nut | through the front tab |
| Uno, 4 | nylon M3×8 + nut | a metal screw can short the ground ring around the mounting hole |
| SG90 | the screws shipped with the servo | through the ear holes |
| HC-SR04 | M2, only if the module's holes take them | otherwise use the cable tie alone |

Ground clearance of the deck is `wheel_d / 2 - tt_shaft_above_bottom - plate_t` (default about 17 mm). The tire diameter default is 65 mm. If a measured tire is smaller, lower `wheel_d` and check that the echoed ground clearance stays above 8 mm.

## Defaults that are typical, not measured on your parts

| Name | Default | Source |
| --- | --- | --- |
| `tt_thick` | 18.8 mm | yellow TT body along the shaft |
| `tt_height` | 22.5 mm | body height, shaft on the centre |
| `tt_gearbox_len` | 37 mm | gearbox only, can is extra |
| `tt_shaft_from_joint` | 25.8 mm | can joint to the shaft |
| `tt_hole_pitch` | 17.6 mm | the two M3 holes through the gearbox |
| `encoder_d` | 25.75 mm | slotted disc on the inner shaft. Measure yours |
| `encoder_t` | 3.5 mm | disc thickness, taken at the thick end of the usual range |
| `shaft_stickout` | 10 mm | inner shaft past the gearbox face |
| `l298_pitch` | 37 mm | red module, often 37 or 37.5 |
| `sg90_pitch` | 27.2 mm | ear centres |
| `hcsr04_pitch` | 41 mm | the two holes on the 45 × 20 mm board |
| `deck_gap` | 38 mm | air above the L298N heatsink |

The motor this cradle fits is the usual yellow TT. A D-shaft leaves both side faces of the gearbox: the tire on the outer face, the slotted disc on the inner face. The can with the two tabs is perpendicular to that shaft. A straight cylindrical motor whose shaft is on the body axis will not sit in these cheeks.
