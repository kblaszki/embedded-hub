# SG90 servo

## Basic information

- Name: micro servo.
- Model: SG90 class, about 9 g.
- Type: actuator.
- Use: a horn angle, moving a sensor, a latch.
- How it works: the servo holds the angle itself. You send a pulse every 20 ms. About 1 ms is one end, about 2 ms is the other. The middle is about 1.5 ms.
- Manufacturer: an SG90-class servo. The kits do not name a single brand.

## Technical specification

| Parameter | Value |
| --- | --- |
| Voltage | 4.8–6 V. On the bench, 5 V |
| Current | tens of mA while moving, a spike at start and when the horn is blocked. The USB 5 V pin will carry one light servo |
| Signal | a 1–2 ms pulse every 20 ms, 5 V level |
| Travel | typically about 180°. The mechanical stop arrives before 0 and 180 in code |

## Construction and pinout

![SG90: brown, red, orange](../images/servo-sg90-pinout.svg)

Three wires at the plug. Brown or black is ground, red is 5 V, orange or yellow is the signal. A cheap servo's colours vary. The signal is the one that goes to a GPIO, not to the supply rail.

| Pin | Where to find it | Function |
| --- | --- | --- |
| GND | brown or black | ground shared with the board |
| +5V | red | supply for the motor inside |
| SIG | orange or yellow | angle pulse |

## How it works, step by step

1. Every 20 ms the signal pin goes HIGH.
2. The HIGH time chooses the angle, from about 1000 µs to about 2000 µs.
3. The electronics in the servo compare that with the potentiometer on the shaft and run the motor until they agree.
4. When the pulses stop, a cheap SG90 lets go of the position.

## Formulas

The Servo library computes the pulse from the angle. By hand:

`us = 1000 + angle * 1000 / 180`

`angle` 0 gives 1000 µs, 180 gives 2000 µs. The mechanical stop is often near 10° and 170°. Do not drive the horn into the end of travel.

## Wiring

![Uno: D9 to the servo signal](../images/servo-sg90-wiring.svg)

Signal on D9. The servo ground has to be the Uno ground. With two servos, or with a loaded horn, take the supply from a separate 5 V rail, not from the 5 V pin.

| Arduino Uno | SG90 servo | Notes |
| --- | --- | --- |
| D9 | SIG | orange |
| 5V | +5V | red. A separate rail when the servo works hard |
| GND | GND | brown, common ground |

Wiring and schematic: [lesson 28](/en/components/28-servo-sg90-and-stepper-28byj48/).

## Sample code

The Servo library ships with the Arduino IDE. `tone()` on the same timer can disturb it. On an Uno, avoid `tone()` together with a servo.

```cpp
#include <Servo.h>

Servo arm;

void setup() {
  arm.attach(9);
  arm.write(90);
}

void loop() {}
```

A horn at mid-travel means the signal and ground are right. Buzzing at 0 or 180 means the command is against the stop. Silence and no motion means the signal is on the supply wire, or the grounds are not common.

## Limitations and problems

- A stalled horn heats the motor and resets USB.
- An SG90 does not hold much torque. It is not a wheel drive.
- On an ESP32 the Uno Servo library often does not work. You use `ledc` or an ESP32 library, and the signal stays at 3.3 V, which most SG90s accept.

## Applications

- Panning a distance sensor.
- A latch on the horn.

## Sources

- Lesson in this repository: [lesson 28](/en/components/28-servo-sg90-and-stepper-28byj48/).
