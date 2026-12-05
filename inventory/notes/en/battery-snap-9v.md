# 9 V battery snap

## Basic information

- Name: a snap for a 9 V battery.
- Model: two snaps, red plus, black minus.
- Type: power.
- Use: feeding VIN on the Uno, or a converter input.
- How it works: it only joins the battery poles to the wires. A 9 V battery has a high internal resistance. On the Uno VIN, at a small load, it fits. On a TT motor it collapses.
- Manufacturer: a kit part.

## Technical specification

| Parameter | Value |
| --- | --- |
| Voltage | about 9 V from a fresh battery, and it sags under load |
| Plus | the red wire |
| Where | VIN, or the converter IN+. Not to the 5 V pin |

## Construction and pinout

![9 V snap: red and black](../images/battery-snap-9v-pinout.svg)

The larger snap on the battery is plus, and it goes into the smaller ring on the clip, which is on the red wire. A reversed clip does not seat fully.

| Pin | Where to find it | Function |
| --- | --- | --- |
| + | red | battery plus |
| − | black | minus |

## How it works, step by step

1. The clip seats on the battery.
2. Red goes to VIN or to the converter IN+.
3. Black goes to GND, common with the rest of the circuit.

## Wiring

![Red to VIN](../images/battery-snap-9v-wiring.svg)

Do not put red on the 5 V pin. That pin is an output.

| 9 V | Uno VIN | Notes |
| --- | --- | --- |
| czerwony | VIN | or the converter IN+ |
| czarny | GND | common ground |

Wiring and schematic: [lesson 04](/en/components/04-power-boards-and-buck/).

## Sample code

No code.

The Uno comes up from the battery after you unplug USB, and the 5 V pin reads about 5 V. If the 5 V pin reads 9 V, red is on the wrong pin: disconnect it. The motor does not start and the battery voltage sags below 7 V: this battery is not for a motor.

## Limitations and problems

- The 5 V pin is not an input.
- A motor's high current collapses the voltage and resets the board.
- Reversed polarity on VIN can burn a trace if the clone has no diode.

## Applications

- An Uno without USB, with sensors.
- The input of `buck-mp1584`.

## Sources

- Lesson in this repository: [lesson 04](/en/components/04-power-boards-and-buck/).
