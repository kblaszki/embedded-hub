# 28BYJ-48 stepper

## Basic information

- Name: geared stepper motor.
- Model: 28BYJ-48, the 5 V version.
- Type: actuator.
- Use: a slow, repeatable turn: a blind, a pointer, a feeder.
- How it works: the motor does not spin from voltage on two wires. It has four coils and a common lead. It turns when you energise the coils in order. You count rotation from steps, not from an encoder.
- Manufacturer: a 28BYJ-48-class motor. The kit does not name a single brand.

## Technical specification

| Parameter | Value |
| --- | --- |
| Coil voltage | 5 V |
| Current | about 200–300 mA with two phases on. Not from a GPIO pin |
| Steps | 32 steps per revolution inside, gearing about 64:1, in practice about 2048 half-steps per shaft revolution |
| Connector | five wires to the ULN2003 board |

## Construction and pinout

![28BYJ-48: five wires, red common](../images/stepper-28byj-48-pinout.svg)

The plug has five conductors. The red one in the middle is the coils' common 5 V. Two on the left and two on the right are the coil ends. Do not plug this into GPIO. The plug goes into the socket on the `uln2003-stepper-driver` board.

| Pin | Where to find it | Function |
| --- | --- | --- |
| COM | red, the middle of the plug | common 5 V of the coils |
| Cewki | the other four colours | phase ends, through the ULN2003 |

## How it works, step by step

1. The ULN2003 switches one or two coils to ground.
2. The phase order moves the rotor by a fraction of a degree.
3. Reversing the order turns the shaft the other way.
4. Stopping with a coil on heats the motor and holds position. Turning the coils off releases the shaft.

## Formulas

With the Stepper library and 2048 steps per revolution:

`steps = revolutions * 2048`

A cheap gearbox is sometimes closer to 2038 than 2048. For a full turn, measure once how many steps return to a mark.

## Wiring

![The motor plugs into the ULN2003 board](../images/stepper-28byj-48-wiring.svg)

You plug the motor into the ULN2003. The driver board is powered from 5 V, and IN1–IN4 get D4–D7. The driver pin details are in the `uln2003-stepper-driver` note.

| 28BYJ-48 | ULN2003 | Notes |
| --- | --- | --- |
| wtyczka silnika | gniazdo ULN2003 | five wires, red into the middle of the socket |

Wiring and schematic: [lesson 28](/en/components/28-servo-sg90-and-stepper-28byj48/).

## Sample code

The sketch is on the driver pins, because the motor itself has no logic. The Stepper library ships with the Arduino IDE. The pin order 8, 10, 9, 11 in older examples does not match this lesson. Here it is D4, D6, D5, D7, because that is how half-steps land on IN1–IN4.

```cpp
#include <Stepper.h>

Stepper motor(2048, 4, 6, 5, 7);

void setup() {
  motor.setSpeed(10);
  motor.step(2048);
}

void loop() {}
```

One shaft turn and a stop means the plug and the IN order are right. Buzzing with no motion is the wrong pin order or `setSpeed` set too high. A warm motor after standing with the coils on is normal. Drop the phases when it should stand for a long time.

## Limitations and problems

- Uno GPIO cannot carry the coils. Do not connect the motor without the ULN2003.
- A speed above a few tens of revolutions per minute drops steps.
- The gearbox has backlash. A step backward does not return exactly.
- You can turn the shaft by hand, but not while the coils are on.

## Applications

- A blind or a pointer to a set angle.
- A slow turntable.

## Sources

- Lesson in this repository: [lesson 28](/en/components/28-servo-sg90-and-stepper-28byj48/).
