# Printed chassis for the 4WD kit

Flat plates, in the same spirit as the acrylic decks in the kit. The motors screw to the brackets you already have. The lower plate only has an edge notch for each foot. The tire stays on the outer shaft. The slotted disc stays on the inner shaft, beside the plate.

Each file is one printed part. `assembly.scad` only stacks them for a preview.

| File | What it is |
| --- | --- |
| `lower.scad` | Lower deck. Four edge notches for the motor brackets, four L298N holes, four post holes, a cable hole, a short front lip |
| `upper.scad` | Upper deck. Uno R3 holes (USB off the rear edge), battery-strap slots, SG90, a window over the bridge |
| `standoff.scad` | One post. Print four. An M3 nut presses into each end |
| `hanger.scad` | Line-sensor bar. Prints flat, bolts to the front lip. Slots set the height |
| `sonar.scad` | HC-SR04 strap for the servo horn |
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
```

Print four standoffs. Do not commit the STL files.

## Motor brackets

The motors screw to the brackets you already have. The lower plate only has a notch for each foot.

The foot is 12.5 mm along the side and 3.6 mm wide. The notch is that rectangle set on the outer edge, so half the width, 1.8 mm, is cut into the plate and the notch is open outward. There is one on the left and one on the right, at each axle. The gauge has the same notch on its right edge.

`mount_l`, `mount_w`, and `mount_bite` in `params.scad` are those three numbers. `mount_bite` is half of `mount_w`.

The inner shaft stays clear of the plate, so the encoder disc can spin beside it.

## Other holes

- L298N: four holes on a 37 mm square. Change `l298_pitch` if a screw misses (37 or 37.5 are both common).
- Uno: the four R3 holes, which are not a rectangle. Nylon screws, so a steel screw does not short the ground ring.
- Posts: M3 through both plates. `deck_gap` (default 38 mm) is the air between them, so the bridge heatsink stays open. The upper window is there so the bridge screws can still be turned.
- Line sensors: three pairs of slots on the hanger, about 4–18 mm above the floor once the plate sits at `ride` (default 17 mm).

`ride` is only used by the hanger length and the preview. The plates themselves are flat.
