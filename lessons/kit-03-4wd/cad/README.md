# Printed chassis for the 4WD kit

Flat plates, in the same spirit as the acrylic decks in the kit. The motors bolt to posts on the lower plate. The tire stays on the outer shaft. The slotted disc stays on the inner shaft, beside the plate.

Each file is one printed part. `assembly.scad` only stacks them for a preview.

| File | What it is |
| --- | --- |
| `lower.scad` | Lower deck. Eight motor posts, four encoder windows, L298N holes, two side ears, deck posts, a cable hole. Both ends are the same |
| `lower-plate.svg` | Dimensioned drawing of that deck: top view, front view, one station enlarged |
| `upper.scad` | Upper deck, same ends as the lower deck. Uno R3 holes (USB off the rear edge), battery-strap slots, SG90, a window over the bridge |
| `standoff.scad` | One post. Print four. An M3 nut presses into each end |
| `hanger.scad` | Line-sensor bar. Prints flat. Not mounted yet; the lower deck has no lip |
| `sonar.scad` | HC-SR04 strap for the servo horn |
| `rear-sonar.scad` | HC-SR04 bar. Not mounted yet; the lower deck has no rear bolts |
| `gauge.scad` | Small test plate. Print this before the decks |
| `assembly.scad` | All of the above, in place, plus ghost TT motors and the L298N. Not for export |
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

## Motor posts

Each motor has two posts on the top of the lower plate, 12.5 mm along the car, standing 23 mm above the plate. The inner post is 3.6 mm thick. The outer post is 2.5 mm thick and stands 0.5 mm past the side edge from the bottom of the plate, so 2 mm of it stays on the plate. The clear gap between the facing faces is 19 mm, and the motor sits in that gap. The posts are not on the axle: `mount_off` (21 mm) puts them toward the centre of the car, so the shaft stays at ±60 mm.

Two M3 holes, dia 3.2 mm, go through each post across the car. Their centres are 2.5 mm and 19.5 mm above the plate.

Each inner shaft has a 7 × 20 mm slot, 7 mm across the car and 20 mm along it, centred on the axle at ±60 mm. The outer face is 26 mm from the side edge (`encoder_from_edge`).

## Other holes

- L298N: four holes on a 37 mm square. Change `l298_pitch` if a screw misses (37 or 37.5 are both common). Two 4 × 8 mm slots sit one each side of the module, 8 mm along the board and 4 mm away from it, 1 mm clear of a 43 mm board (`l298_board`).
- Uno: the four R3 holes, which are not a rectangle. Nylon screws, so a steel screw does not short the ground ring.
- Standoffs: M3 through both plates. `deck_gap` (default 38 mm) is the air between them, so the bridge heatsink stays open. The upper window is there so the bridge screws can still be turned.
- Ends: both decks are the same at the front and the rear. Each end adds 30 mm (`end_ext`), and that added band is 50 mm wider than the middle (`end_widen`), 25 mm on each side. Overall each deck is 250 mm long and 166 mm wide at the ends. The USB edge of the Uno sits on the new rear edge, and the servo stays 22 mm in from the new front edge. The lip, the hanger, and the rear sonar bolts are off the plate for now. `hanger.scad` and `rear-sonar.scad` are still in the folder.
- Side ears: the lower plate sticks out 25 mm past each side edge, 35 mm along the car, centred midway between the axles. Same 4 mm thickness as the deck. The upper deck has no ears.
- Battery holder: it does not fit on the lower plate between the motors and the bridge. The strap slots on the upper deck are the pocket. A tray waits until the holder is measured.

`ride` is the plate height in the preview. The plates themselves are flat. The preview also draws four TT gearboxes in the post gaps and the L298N on its holes. `tt_x`, `tt_y`, `tt_z`, and `tt_nose` are a typical yellow body, and the heatsink size is `l298_sink`. None of that is printed.
