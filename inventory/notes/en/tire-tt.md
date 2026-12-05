# TT tyre

## Basic information

- Name: a tyre for the TT motor.
- Model: a plastic tyre about 65 mm across, pressed onto the gearbox shaft.
- Type: mechanical part.
- Use: a wheel on the 4WD robot.
- How it works: there is no electricity. Friction on the floor turns shaft rotation into travel. The diameter goes into the distance calculation.
- Manufacturer: a part from the 4WD kit.

## Technical specification

| Parameter | Value |
| --- | --- |
| Diameter | about 65 mm |
| Circumference | about 20.4 cm. Measure yours, because the tread differs |
| Mount | a press fit on the `gear-motor-tt` shaft |
| Interface | none |

## Construction and pinout

No pins. The hub bore fits the flattened shaft of the yellow gearbox. Push it on fully, or the tyre walks off at the first turn.

## How it works, step by step

1. The shaft enters the hub.
2. Shaft rotation turns the tyre.
3. The distance per turn is the circumference, diameter times pi.

## Formulas

`distance_cm = turns * diameter_cm * 3.1416`

At 6.5 cm, one turn is about 20.4 cm. Slip on a smooth floor shortens the real distance.

## Wiring

You do not wire it to the board. It sits on the `gear-motor-tt`.

Wiring and schematic: [lesson 29](/en/components/29-l298n-tt-motors-and-shield/).

## Sample code

The tyre has no code. You compute distance from motor turns, if you have a disc and a slot sensor.

A tyre that rubs the frame brakes the motor and heats the bridge. After mounting, spin the wheel with a finger. It should turn freely.

## Limitations and problems

- A smooth floor and hard plastic slip. The computed distance is too long.
- A tyre that is not fully seated comes off the shaft.

## Applications

- The four wheels of the 4WD kit.

## Sources

- Lesson in this repository: [lesson 29](/en/components/29-l298n-tt-motors-and-shield/).
