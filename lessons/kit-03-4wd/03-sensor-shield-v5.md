# Lesson 3 — Sensor Shield V5

**Source:** [4WD Kit (AliExpress)](https://pl.aliexpress.com/item/1005006682320516.html)

## Goal

Stack the Sensor Shield V5.0 on the Uno, identify G–V–S rows and the external power terminal, and remap L298N control wires onto the shield headers without changing pin numbers.

## Materials

| Qty | name | `parts.yaml` id |
|-----|------|-----------------|
| 1 | Arduino Uno | `arduino-uno-r3` |
| 1 | Sensor Shield V5.0 | `sensor-shield-v5` |
| 1 | L298N (already wired) | `l298n-motor-driver` |
| — | Jumpers | `jumper-wires` |

## Previous knowledge

- [Lesson 2 — L298N motor driver](02-l298n-motor-driver.md)

## Key concepts

- Shield pins map 1:1 to Uno digital/analog numbers
- Each sensor/servo header is **G** (ground), **V** (5 V), **S** (signal)
- Blue screw terminal can feed high-current 5 V to the shield rail — useful for servos; still keep motor current on L298N `VMS`
- Blocks labeled Bluetooth / URF01 / IIC are optional for later kits

## Wiring

1. Power off; unplug USB and battery.
2. Align shield male headers with Uno female headers; press evenly.
3. Move IN1–IN4 jumpers from Uno pins to the matching **S** pins on D5, D6, D9, D10 (G/V unused for L298N inputs).
4. Keep L298N GND tied to a shield **G** or Uno GND.

## Minimal sketch

Reuse the lesson 2 sketch — pin numbers unchanged. Confirm left/right spin still works through the shield.

## Common mistakes

- Bent shield pins / incomplete seating on the Uno
- Feeding L298N motor supply into the shield terminal (motors belong on L298N `VMS`)
- Using V instead of S for control signals

## Verify

- [ ] Shield sits flush; reset button reachable
- [ ] Lesson 2 motor test still passes
- [ ] You can point to G, V, and S on any digital row

## Next

[Lesson 4 — 4WD drive basics](04-4wd-drive-basics.md)
