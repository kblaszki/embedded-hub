# Lesson 01 — Chassis

**Source:** [4WD Kit (AliExpress)](https://pl.aliexpress.com/item/1005006682320516.html) · **Also in:** [Polski](../pl/01-chassis-assembly.md)

## Goal

Build the lower deck with four motors and the bridge, and prepare the upper deck without locking it down. Afterwards the car rolls by hand and the cells are still in the bag.

## Success criteria

- [ ] All four tires touch the table.
- [ ] Each wheel turns by hand and does not rub the acrylic.
- [ ] The left lead pair is marked `L`, the right pair `R`, and both run toward the middle.
- [ ] The upper deck still lifts off. The USB socket faces the side or the rear.

## Parts

| Qty | Part | id |
| --- | --- | --- |
| 2 | Acrylic plate | `chassis-acrylic-4wd` |
| 4 | TT gear motor | `gear-motor-tt` |
| 4 | Motor bracket | `motor-mount-tt` |
| 4 | Tire | `tire-tt` |
| 1 | L298N bridge | `l298n-motor-driver` |
| 1 | Uno plate | `uno-mount-plate` |
| 1 | Sensor plate | `sensor-board-mount-4wd` |
| 1 | Head bracket set | `mounting-bracket-set-4wd` |
| 1 | 4×AA holder | `battery-holder-4aa` |
| 1 | Standoffs and screws | `standoff-screw-kit` |
| 1 | Assembly sheet | `assembly-drawings-4wd` |

Leave `encoder-disc-tt` in the bag. Without a slot sensor the discs only rub the wires. Motor note: [gear-motor-tt](../../../inventory/notes/en/gear-motor-tt.md).

## Basic information

The lower deck carries the weight: four motors and the bridge. The upper deck carries the Uno, the holder, and later the head. Leave a path between the decks for the control wires.

Each motor shaft points outward. The leads point inward, toward the `OUT` screws.

## Technical specification

| Item | Value |
| --- | --- |
| Motor voltage | 3–6 V on the tabs, not on a GPIO pin |
| Two tabs | no plus mark on the case. Swapping the tabs reverses the shaft |
| Tire | press onto the flat shaft. Push against the gearbox, not against the acrylic |
| Acrylic | cracks at a hole when an M3 nut is driven “until it stops” |

## Construction and pinout

![Deck plan](../images/01-chassis-layout.svg)

![Two tabs of a TT motor](../../../inventory/notes/images/gear-motor-tt-pinout.svg)

Match the holes to the `assembly-drawings-4wd` sheet. The drawing above says what sits where. It does not replace the holes on your plate.

## How it works, step by step

1. Peel the protective paper off both faces before any screw goes in.
2. Two soft leads, about 12–15 cm, on each motor if the factory did not fit them. Strain-relief them at the case with a tie or a drop of glue. A pull on the tab rips the brush contact out.
3. `motor-mount-tt` brackets in the lower-plate slots. Motor between them, shaft outward.
4. M3 screws snug, then check symmetry, then a little tighter.
5. Press each tire on axially. The thumb supports the far side of the yellow case.
6. Bridge on short standoffs in the middle of the lower plate, solder side up. `OUT1` and `OUT2` toward the left pair, `OUT3` and `OUT4` toward the right pair.
7. Mark the pairs `L` and `R`. Before the upper deck goes on, touch one AA cell to one motor for a second and tape the lead that makes that wheel roll forward. That is a direction check, not the robot supply.
8. Long standoffs at the corners. Uno on `uno-mount-plate` with the USB socket reachable. Holder at the rear, **no cells**. Do not lock the upper deck until lesson 02 is finished. The bridge screws have to stay visible.

## Wiring

Nothing electrical yet. Mechanically:

| Screw, from lesson 02 | Pair |
| --- | --- |
| `OUT1` and `OUT2` | front-left and rear-left, in parallel |
| `OUT3` and `OUT4` | front-right and rear-right, in parallel |

The two motors on one side must spin the same way. One motor mounted upside down makes that side fight itself.

## Sample code

None. Push the lower deck by hand. It should roll straight, with gearbox drag and no clicking.

## What can damage the hardware

- A nut driven until the acrylic turns white at the hole. The plate cracks the next time you tighten it.
- A ripped motor tab. A new lead will not hold there.
- Pressing a tire while the other hand braces on the acrylic. The plate cracks at the slot.
- A metal standoff in an Uno mounting hole with no insulation. The track beside that hole can short to ground. Use nylon, or a gap you can see.
- Cells in the holder while you are still assembling. A lead catches a screw and shorts.
- Encoder discs on the inner shaft “for later”. They rub and jam the wheel.

## Verify

- [ ] A push sends the lower deck straight.
- [ ] All four wheels turn by hand and the nuts do not rattle.
- [ ] `L` and `R` are marked, the bridge is on standoffs, and the holder is empty.
- [ ] The upper deck meets the standoffs without bending the plate.

## Next

[Lesson 02 — First power](02-l298n-motor-driver.md)
