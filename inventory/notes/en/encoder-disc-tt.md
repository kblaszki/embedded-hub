# TT encoder disc

## Basic information

- Name: a slotted disc for the TT motor shaft.
- Model: a plastic disc from the 4WD kit, with no electronics.
- Type: mechanical part.
- Use: counting wheel revolutions together with `optical-break`.
- How it works: the disc measures nothing by itself. The slots break a slot sensor's beam. The number of edges per turn is the number of slots.
- Manufacturer: a part from the 4WD kit.

## Technical specification

| Parameter | Value |
| --- | --- |
| Interface | none. `optical-break` reads it |
| Mount | on the `gear-motor-tt` shaft, so the teeth enter the slot |
| Resolution | as many pulses per turn as there are slots. Count them once |

## Construction and pinout

No pins. The centre hole goes on the shaft. You set the slot sensor so the disc material passes between the diodes, not beside them.

## How it works, step by step

1. The disc turns with the shaft.
2. Each slot breaks the beam.
3. The interrupt on D2 increments a counter.

## Formulas

`turns = pulses / slot_count`

You then compute distance from the `tire-tt` circumference.

## Wiring

You do not wire the disc. You wire `optical-break`, as in its note, and aim it at this disc.

Wiring and schematic: [lesson 29](/en/components/29-l298n-tt-motors-and-shield/).

## Sample code

The code is with `optical-break`. The reminder here: count edges, and count the slots by hand.

A counter that stays put while the wheel turns means the disc passes the sensor on the side. A counter that climbs twice too fast is catching both edges or bounce.

## Limitations and problems

- A disc without a sensor does not give you speed.
- A warped disc rubs the sensor housing and brakes the wheel.

## Applications

- Measuring how far the robot went.
- Matching left and right wheel speed.

## Sources

- Lesson in this repository: [lesson 29](/en/components/29-l298n-tt-motors-and-shield/).
