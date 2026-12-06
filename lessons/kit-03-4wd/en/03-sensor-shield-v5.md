# Lesson 03 — Shield, same signals

**Source:** [4WD Kit (AliExpress)](https://pl.aliexpress.com/item/1005006682320516.html) · **Also in:** [Polski](../pl/03-sensor-shield-v5.md)

## Goal

Fit Sensor Shield V5 and move the four direction wires and the ground onto `G` `V` `S` headers. The lesson 02 sketch stays. So do the `ENA` and `ENB` jumpers.

## Success criteria

- [ ] The shield sits square. No Uno pin sticks out beside it.
- [ ] The same sketch turns the wheels the way lesson 02 did.
- [ ] The blue terminal is empty. No bridge wire sits in `V`.

## Parts

| Qty | Part | id |
| --- | --- | --- |
| 1 | Shield | `sensor-shield-v5` |
| 1 | Uno from lesson 02 | `arduino-uno-r3` |
| 1 | Bridge already on the motors and the holder | `l298n-motor-driver` |

Note: [Sensor Shield V5](../../../inventory/notes/en/sensor-shield-v5.md).

## Basic information

The shield does not compute and it has no address. `D7` on the shield is the same `D7` as on the Uno. Each number has three pins: `G` ground, `V` 5 V, `S` signal. Read the silkscreen on your board. Cheap boards are sometimes labelled the other way.

## Technical specification

| Header pin | Where the current comes from |
| --- | --- |
| `S` | the GPIO of that number |
| `V` | Uno 5 V, when `SEL` is on the Arduino side |
| `G` | Uno ground |
| blue terminal | a separate rail. Empty in this course |

The bridge does not take motor current from `V`. Later the servo and the sensors will, and that is still the Uno 5 V pin’s limit.

## Construction and pinout

![Each Uno pin is G, V, S](../../../inventory/notes/images/sensor-shield-v5-pinout.svg)

Fit the shield with USB unplugged and the holder off. `D0`…`D13` must line up with the Uno header. One pin off bends the header and can short neighbours.

## How it works, step by step

1. Lift the four `IN` wires off the Uno pins. The holder and the `OUT` screws stay.
2. Press the shield on.
3. `IN1` to `D4` `S`, `IN2` to `D7` `S`, `IN3` to `D8` `S`, `IN4` to `D12` `S`.
4. Bridge ground to any `G`. The drawing uses `D13` `G`. That is the same ground as the holder’s black lead.
5. Leave `V` on those headers empty.
6. Upload the same sketch. Wheels in the air. Switch the holder on.

## Wiring

![Signals on S, ENA and ENB jumpers still on](../images/03-shield-logic-wiring.svg)

| L298N | Shield | Not |
| --- | --- | --- |
| `IN1` | `D4` `S` | not `V` |
| `IN2` | `D7` `S` | not `V` |
| `IN3` | `D8` `S` | not `V` |
| `IN4` | `D12` `S` | not `V` |
| `GND` | `D13` `G`, and holder black | |
| `ENA`, `ENB` | jumpers stay | do not add `D5` or `D6` yet |

## Sample code

The sketch from [lesson 02](02-l298n-motor-driver.md). The pin numbers do not change. The shield does not renumber them.

## What can damage the hardware

- A shield seated one row low. The pin bends and shorts 5 V to a GPIO pin.
- The holder on the blue terminal. With `SEL` on the Uno side that terminal is the 5 V rail. Six volts kills the chip.
- A bridge wire in `V` “so it has power”. `V` is 5 V from USB. The motors already have `+12V`.
- Swapping `G` and `V` on a later sensor. Check the silkscreen with a finger now, before lesson 05 plugs in the HC-SR04.

## Verify

- [ ] The four sketch steps match the wheels, as in lesson 02.
- [ ] The blue terminal is empty and you can see that from above.
- [ ] `ENA`, `ENB`, and `5V_EN` are fitted, and the bridge `+5V` pin is empty.

## Next

[Lesson 04 — First drive](04-4wd-drive-and-pwm.md)
