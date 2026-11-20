# Lesson 1 — Chassis assembly

**Source:** [4WD Kit (AliExpress)](https://pl.aliexpress.com/item/1005006682320516.html)

## Goal

Assemble the two acrylic decks, four TT motors with mounts and tires, standoffs, Uno plate, and battery holder so the car rolls freely by hand. No firmware yet.

## Materials

| Qty | name | `parts.yaml` id |
|-----|------|-----------------|
| 2 | Acrylic chassis plate | `chassis-acrylic-4wd` |
| 4 | Gear motor TT | `gear-motor-tt` |
| 4 | Motor mounting bracket | `motor-mount-tt` |
| 4 | Tire | `tire-tt` |
| 4 | Encoder disc (optional for now) | `encoder-disc-tt` |
| 1 | Uno mounting plate | `uno-mount-plate` |
| 1 | Sensor board mounting plate | `sensor-board-mount-4wd` |
| 1 | Mounting bracket set | `mounting-bracket-set-4wd` |
| 1 | Battery holder 4×AA | `battery-holder-4aa` |
| 1 | Standoff / screw kit | `standoff-screw-kit` |
| 1 | Assembly drawing sheet | `assembly-drawings-4wd` |

## Previous knowledge

None — first kit-03 lesson. Kit-01 blink/upload skills help later.

## Key concepts

- Peel protective paper from acrylic before final tighten
- Left pair / right pair of motors must share the same wire polarity later (solder or screw terminals)
- Encoder discs press onto the shaft behind the tire; leave them off until you have an optical interrupter
- Paper `assembly-drawings-4wd` is the visual guide; match hole patterns, do not force cracked acrylic

## Libraries

None (physical only).

## Steps

1. Mount four motors on the **lower** deck with TT brackets; shafts outward.
2. Fit tires; spin each shaft by hand.
3. Install copper/nylon standoffs at the corners (and mid holes if your sheet shows them).
4. Route motor wires upward through the deck cutouts — keep left and right bundles separate.
5. Bolt the upper deck; mount Uno plate and front sensor plate loosely.
6. Fix the 4×AA holder where the drawings show (usually rear); leave cells out until wiring is checked.

## Verify

- [ ] Car sits level; all four tires touch a flat table
- [ ] No loose nuts under motor brackets
- [ ] Left/right motor wire pairs are identifiable
- [ ] Upper deck clears motor bodies

## Next

[Lesson 2 — L298N motor driver](02-l298n-motor-driver.md)
