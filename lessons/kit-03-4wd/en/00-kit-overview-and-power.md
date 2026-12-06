# Lesson 00 — Power before any wire

**Source:** [4WD Kit (AliExpress)](https://pl.aliexpress.com/item/1005006682320516.html) · **Also in:** [Polski](../pl/00-kit-overview-and-power.md)

## Goal

Fix the power rules before a battery lead touches a screw. This lesson does not ask you to connect anything.

## Success criteria

- [ ] You can say what sits on the lower deck and what sits on the upper deck.
- [ ] You can point to the only place the 4×AA red lead may go: the `+12V` screw on `l298n-motor-driver`.
- [ ] You know the module `+5V` pin stays empty while the `5V_EN` jumper is on.
- [ ] You know the shield’s blue terminal stays empty for the whole course.

## Parts

The full list is the [kit-03 manifest](../../../inventory/kits/kit-03-4wd.md). Look, don’t wire yet:

| Qty | Part | id |
| --- | --- | --- |
| 1 | Arduino Uno | `arduino-uno-r3` |
| 1 | Sensor Shield V5 | `sensor-shield-v5` |
| 1 | L298N bridge | `l298n-motor-driver` |
| 4 | TT gear motor | `gear-motor-tt` |
| 1 | 4×AA holder | `battery-holder-4aa` |
| 1 | SG90 servo | `servo-sg90` |
| 1 | HC-SR04 | `ultrasonic-hcsr04` |
| 3 | Line sensor | `line-tracker-module` |

Notes: [L298N](../../../inventory/notes/en/l298n-motor-driver.md), [holder](../../../inventory/notes/en/battery-holder-4aa.md), [shield](../../../inventory/notes/en/sensor-shield-v5.md), [motor](../../../inventory/notes/en/gear-motor-tt.md), [servo](../../../inventory/notes/en/servo-sg90.md), [HC-SR04](../../../inventory/notes/en/ultrasonic-hcsr04.md), [line sensor](../../../inventory/notes/en/line-tracker-module.md).

## Basic information

The finished robot has four wheels, the bridge, an Uno with the shield, a head (servo + HC-SR04), and three line sensors. One sketch avoids obstacles. One follows a line. From lesson 04 the pin map only grows. You do not move the old wires.

Logic (Uno, sensors, servo signal) comes from USB. Motor current comes from four AA cells and enters only the bridge. The two supplies meet at ground and nowhere else.

## Technical specification

| Rail | From | To | Do not |
| --- | --- | --- | --- |
| Motors | 4×AA alkaline, about 6 V | L298N `+12V` and `GND` | not to `5V`, not to `VIN`, not to the shield’s blue terminal |
| Logic | USB, 5 V | Uno, then sensors and the servo through the shield | not from the bridge `+5V` pin while its jumper is on |
| GPIO | 5 V, about 20 mA | bridge inputs, TRIG, servo signal | does not feed a motor or a servo |

Four stalled TT motors can pull several amps for a moment. An Uno pin will not survive that. The bridge takes that current from the battery.

The L298N drops about 2 V. Six volts in leaves about 4 V for the motors. Four NiMH cells are about 4.8 V in, and the car may not start on carpet. Use fresh alkaline cells for this course.

## Construction and pinout

![The only power wiring this course uses](../images/00-power-wiring.svg)

![L298N pinout](../../../inventory/notes/images/l298n-motor-driver-pinout.svg)

The `+12V` label is historical. With four AA cells the red lead still goes there. Black goes to `GND` beside it. The third screw, `+5V`, stays empty in this course.

## How it works, step by step

1. The holder feeds the motors through the bridge. The Uno cannot see those signals until the grounds are tied.
2. USB feeds 5 V to the Uno, the sensors, and the servo signal.
3. The `5V_EN` jumper feeds the bridge’s own logic from its regulator. At 6 V that regulator is weak, but on a USB bench it is usually enough for the bridge logic alone.
4. If the bridge LED is on and the `IN` pins are ignored: unplug USB and the battery, **remove** `5V_EN`, and only then connect shield 5 V to the `+5V` pin. Jumper and Uno wire together tie two 5 V sources.
5. The shield does not raise the 5 V pin’s current limit. The blue `EXT` terminal stays empty. Leave `SEL` so each header `V` comes from the Uno, not from that terminal.

## Wiring

Do not tighten any screw yet. The later lessons keep this table.

| From | To | For good |
| --- | --- | --- |
| holder red | L298N `+12V` | yes |
| holder black | L298N `GND` | yes |
| Uno `GND` | L298N `GND` | yes, its own wire |
| USB | Uno socket | yes, for every bench lesson |
| L298N `+5V` | nothing | while `5V_EN` is on |
| shield blue terminal | nothing | the whole course |

Pin map from lesson 04 onward:

| Function | Shield pin |
| --- | --- |
| Left speed `ENA` | `D5` `S` |
| Left direction `IN1` / `IN2` | `D4` `S` / `D7` `S` |
| Right speed `ENB` | `D6` `S` |
| Right direction `IN3` / `IN4` | `D8` `S` / `D12` `S` |
| Servo | `D9` `G` `V` `S` |
| HC-SR04 TRIG / ECHO | `D10` `S` / `D11` `S` |
| Line left / center / right | `A0` / `A1` / `A2` |

`D5` and `D6` are Timer0 PWM. `Servo.h` takes Timer1 and kills PWM on `D9` and `D10`. The servo therefore sits on `D9`, and the wheels stay on `D5` and `D6`. `TRIG` on `D10` is a plain pulse, not `analogWrite`.

## Sample code

No sketch in this lesson. A meter on the holder, before any screw, should read about 6 V with red as plus. One cell backwards reads about 3 V or less.

## What can damage the hardware

- Battery plus on the Uno `5V` pin or on a shield `V` pin kills the ATmega and the sensors. 6 V is too much for the 5 V rail.
- Battery plus on the blue terminal while `SEL` is fitted does the same thing, because that terminal is then tied to the 5 V rail.
- `5V_EN` fitted and a wire from Uno `5V` to the bridge `+5V` pin at the same time. The jumper comes off first.
- A motor wired straight to a GPIO pin. A stalled TT motor can draw about an amp.
- A metal desk or a loose M3 screw under the Uno. Acrylic insulates. The screw does not.
- A short between the holder’s red and black leads. The cells get hot. Disconnect them before you go looking for the smell.

## Verify

- [ ] On the drawing, holder plus enters `+12V` only.
- [ ] The bridge `+5V` pin has no wire.
- [ ] You can point at `D5`, `D6`, and `D9` and say why the servo is not on `D5`.

## Next

[Lesson 01 — Chassis](01-chassis-assembly.md)
