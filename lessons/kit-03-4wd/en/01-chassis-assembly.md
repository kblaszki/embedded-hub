# Lesson 01 — Chassis Mechanical Assembly

**Source:** [4WD Kit (AliExpress)](https://pl.aliexpress.com/item/1005006682320516.html) · **Also available in:** [Polski](../pl/01-chassis-assembly.md)

## Goal

Assemble the two acrylic decks, four TT gear motors with mounting brackets and tires, brass standoffs, Uno mounting plate, sensor plates, and 4×AA battery holder into a rigid, level 4WD chassis whose wheels spin cleanly and whose wires are routed neatly for Lesson 02. No firmware yet.

## Success criteria

- [ ] All four tires touch a flat desk evenly with zero wobble.
- [ ] All four TT motor shafts spin smoothly by hand without grinding against brackets or deck edges.
- [ ] Left-side and right-side motor wire pairs are clearly separated, labeled, and routed up through the deck cutouts.
- [ ] Upper deck has clear clearance above the L298N heatsink, and Arduino Uno's USB port + battery switch are easy to reach.

## Parts

| Qty | Part | `parts.yaml` id | Role in this lesson |
|-----|------|-----------------|---------------------|
| 2 | Acrylic chassis plate | `chassis-acrylic-4wd` | Lower deck (motors + L298N) & upper deck (Uno + battery + pan) |
| 4 | Gear motor TT (3–6 V) | `gear-motor-tt` | 4WD drivetrain (Front-Left, Rear-Left, Front-Right, Rear-Right) |
| 4 | Motor mounting bracket | `motor-mount-tt` | Acrylic T-brackets clamping motors to lower deck |
| 4 | Tire (plastic, ~65 mm) | `tire-tt` | Press-fit onto outer flat TT motor shafts |
| 4 | Speed encoder disc (optional now) | `encoder-disc-tt` | Leave off until Lesson 09 unless installing optical interrupters |
| 1 | Arduino Uno mounting plate | `uno-mount-plate` | Supports Uno on upper deck |
| 1 | Sensor board mounting plate | `sensor-board-mount-4wd` | Front mount for 3× IR line modules |
| 1 | Mounting bracket set | `mounting-bracket-set-4wd` | Front brackets for SG90 + HC-SR04 (keep ready for L05–L06) |
| 1 | Battery holder 4×AA | `battery-holder-4aa` | Rear power pack mount (leave batteries OUT during assembly!) |
| 1 | Standoffs, nuts, and screws | `standoff-screw-kit` | M3 fasteners & brass/nylon deck pillars |
| 1 | 3D assembly drawing sheet | `assembly-drawings-4wd` | Reference for exact slot positions on your acrylic cut |

## Prerequisites

- [Lesson 00 — Kit overview & power architecture](00-kit-overview-and-power.md)

## Exploded mechanical structure

![4WD Car Exploded Mechanical Layers](../images/kit-03-4wd-exploded-layers.jpg)

![Lower Deck vs Upper Deck Layout](../images/01-chassis-layout.svg)

## Mechanical & electrical details to watch out for

1. **Acrylic is brittle!** Peel the brown protective paper off both sides of every acrylic plate *before* tightening screws. Tighten M3 nuts only until snug — over-tightening creates stress cracks around slots.
2. **Motor solder lugs are fragile!** If your `gear-motor-tt` units do not already have pre-soldered leads, solder ~12–15 cm stranded wires cleanly and secure the wire near the motor body with a tiny zip tie or dab of hot glue. Pulling on a bare motor lug snaps the copper tab right out of the plastic housing!
3. **Symmetrical wire polarity saves debugging later:**
   - Look closely at how Front-Left and Rear-Left sit on the lower deck: both shafts face **left**, so both motor bodies face the same way. Pair their top terminals together and bottom terminals together so both left wheels turn in the **exact same direction**.
   - Repeat symmetrically on the right side (Front-Right + Rear-Right).
   - **Pro tip:** before bolting the upper deck on, briefly touch a single 1.5 V AA cell across each motor's wires to confirm which wire pair spins the wheel **forward** and mark the `+` lead with a strip of tape!
4. **Why leave `encoder-disc-tt` off for now?** The slotted black discs press onto the *inner* shaft of each TT motor. Without an optical slot sensor (`optical-break` from Kit 02, covered in Lesson 09), they do nothing except risk rubbing against motor wires or the acrylic edge. Keep them in your kit bag until Lesson 09.
5. **Center of gravity & access:** Place heavy items (`battery-holder-4aa` and `l298n-motor-driver`) low and near the middle/rear axis so the car turns smoothly without tipping, while keeping the **Arduino Uno USB port** facing sideways or rearward so you can upload code without disassembling anything!

## Step-by-step assembly

1. **Unpack & peel acrylic:** Peel the protective film from both `chassis-acrylic-4wd` plates, `uno-mount-plate`, `sensor-board-mount-4wd`, and the `motor-mount-tt` pieces.
2. **Prepare the 4× TT motors:** Check that every motor has firmly attached red/black leads. Keep wire length ~12–15 cm so they reach the center of the lower deck comfortably with slack.
3. **Bolt motors to the lower deck:**
   - Insert two `motor-mount-tt` brackets into the lower deck slots for each motor (see `assembly-drawings-4wd`).
   - Slide each `gear-motor-tt` between its brackets with the **output shaft pointing outward** and motor wires facing **inward** toward the center cutout.
   - Secure with long M3 bolts + nuts (finger-tight first, then check alignment and gently snug).
4. **Press on the 4 tires (`tire-tt`):** Align the D-shaped/double-flat hub of each wheel with the motor shaft and press straight on while supporting the opposite side of the gearbox with your thumb (never brace against the acrylic plate!).
5. **Mount L298N on the lower deck (recommended):** Bolt `l298n-motor-driver` onto the center of the lower deck using 4 short M3 standoffs/nuts so the copper traces on the bottom of the PCB never touch screws or the desk. Orient the blue `OUT1/OUT2` terminals toward the **left** motors and `OUT3/OUT4` toward the **right** motors!
6. **Install deck standoffs:** Bolt 4–6 tall brass standoffs onto the lower deck corners and mid-points.
7. **Route wires upward:** Pass the L298N logic jumpers (from Lesson 02) or leave clear cutouts open between the lower and upper decks. Bundle Left motor wires separately from Right motor wires.
8. **Prepare upper deck (leave loose until Lesson 02–03 wiring is done):**
   - Bolt `arduino-uno-r3` (using `uno-mount-plate` or nylon standoffs) on the upper deck with the USB port easily accessible.
   - Mount `battery-holder-4aa` at the rear of the upper deck (or underside rear if your drawing shows it) with its power switch reachable. **Keep batteries OUT.**
   - Wait to bolt the upper deck permanently until you finish Lesson 02 motor-direction testing — working on the L298N screw terminals is 10× easier with the top lid off!

## Electrical schematic

![Electrical schematic — Lesson 01 — Chassis Mechanical Assembly](../images/schematics/01-chassis-motors-schematic.png)

## Common mistakes

- **One motor on the same side mounted flipped upside down:** causes Front-Left to spin forward while Rear-Left spins backward — wheels fight each other and stall!
- **Bolting the Arduino Uno directly onto metal brass standoffs without nylon washers:** metal standoffs can short traces around the Uno mounting holes! Use nylon standoffs or inspect clearance around every hole.
- **Forgetting to route battery & motor wires before closing the upper deck:** forces you to unscrew all 6 standoffs again.

## Verify

- [ ] Place the lower deck with wheels on a flat table — it rolls straight when pushed gently by hand (with slight gearbox resistance).
- [ ] Spin each wheel slowly by hand — no plastic clicking, rubbing, or loose bracket bolts.
- [ ] Left motor pair wires and Right motor pair wires are clearly labeled (`L` / `R`).
- [ ] Upper deck aligns with all brass standoffs without bending the acrylic.

## Next

[Lesson 02 — TT motors & L298N H-bridge](02-l298n-motor-driver.md)
