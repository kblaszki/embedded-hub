# Printed chassis for the 4WD kit

Flat plates, in the same spirit as the acrylic decks in the kit. The motors screw to the brackets you already have. The lower plate only has an edge notch for each foot. The tire stays on the outer shaft. The slotted disc stays on the inner shaft, beside the plate.

Each file is one printed part. `assembly.scad` only stacks them for a preview.

| File | What it is |
| --- | --- |
| `lower.scad` | Lower deck. Bracket feet, four encoder windows, L298N holes, two side ears, posts, a cable hole, a front lip, two rear sonar bolts |
| `lower-plate.svg` | Dimensioned drawing of that deck: top view, front view, one station enlarged |
| `upper.scad` | Upper deck. Uno R3 holes (USB off the rear edge), battery-strap slots, SG90, a window over the bridge |
| `standoff.scad` | One post. Print four. An M3 nut presses into each end |
| `hanger.scad` | Line-sensor bar. Prints flat, bolts to the front lip. Slots set the height |
| `sonar.scad` | HC-SR04 strap for the servo horn |
| `rear-sonar.scad` | HC-SR04 bar for the rear. Bolts under the lower plate |
| `gauge.scad` | Small test plate. Print this before the decks |
| `assembly.scad` | All of the above, in place. Not for export |
| `params.scad` | Every size, shared |

OpenSCAD is not installed here. Export needs a local install:

```bash
sudo apt update && sudo apt install -y openscad
```

Then, from this directory, one file per part:

```bash
openscad -o /tmp/kit03-gauge.stl gauge.scad
openscad -o /tmp/kit03-lower.stl lower.scad
openscad -o /tmp/kit03-upper.stl upper.scad
openscad -o /tmp/kit03-standoff.stl standoff.scad
openscad -o /tmp/kit03-hanger.stl hanger.scad
openscad -o /tmp/kit03-sonar.stl sonar.scad
openscad -o /tmp/kit03-rear-sonar.stl rear-sonar.scad
```

Print four standoffs. Do not commit the STL files.

## Motor brackets

The motors screw to the brackets you already have. The lower plate only has a notch for each foot.

Each bracket has two feet, 12.5 mm along the side and 3.6 mm wide. The outer foot sits on the edge of the plate, so only half its width, 1.8 mm, is cut into the plate and the notch stays open outward. The inner foot, on the other side of the motor, is a closed 12.5 × 3.6 mm hole. 19 mm of plate stays between the inner face of that notch and the outer face of the closed hole. Left and right. The feet are not on the axle: `mount_off` (21 mm) puts them toward the centre of the car, so the shaft stays at ±60 mm. The gauge has the same pair on its right edge.

`mount_l`, `mount_w`, `mount_bite`, and `mount_span` in `params.scad` are those sizes. `mount_bite` is half of `mount_w`. `mount_span` is that 19 mm clear gap. `mount_inner` is the side edge to the centre of the inner foot, 22.6 mm.

Each inner shaft has a 7 × 20 mm slot, 7 mm across the car and 20 mm along it, centred on the axle at ±60 mm. The outer face is 26 mm from the side edge (`encoder_from_edge`). 25 mm would leave 0.6 mm of plate before the inner foot.

## Other holes

- L298N: four holes on a 37 mm square. Change `l298_pitch` if a screw misses (37 or 37.5 are both common). Two 4 × 8 mm slots sit one each side of the module, 8 mm along the board and 4 mm away from it, 1 mm clear of a 43 mm board (`l298_board`).
- Uno: the four R3 holes, which are not a rectangle. Nylon screws, so a steel screw does not short the ground ring.
- Posts: M3 through both plates. `deck_gap` (default 38 mm) is the air between them, so the bridge heatsink stays open. The upper window is there so the bridge screws can still be turned.
- Line sensors: three pairs of slots on the hanger, about 4–18 mm above the floor once the plate sits at `ride` (default 17 mm).
- Rear sonar: two M3 holes at ±28 mm, 8 mm in from the rear edge. `rear-sonar.scad` bolts there and holds an HC-SR04 looking back, 41 mm between its holes.
- Side ears: the plate itself sticks out 25 mm past each side edge, 35 mm along the car, centred midway between the axles. Same 4 mm thickness as the deck.
- Battery holder: it does not fit on the lower plate between the motors and the bridge. The strap slots on the upper deck are the pocket. A tray waits until the holder is measured.

`ride` is only used by the hanger length and the preview. The plates themselves are flat.
