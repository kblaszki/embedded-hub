# 4×AA battery holder

## Basic information

- Name: a holder for four AA cells.
- Model: the holder from the 4WD kit, two wires.
- Type: power.
- Use: motor power through the L298N.
- How it works: four cells in series. Alkaline cells give about 6 V, NiMH about 4.8 V. That is too low for the Uno VIN, because the regulator wants about 7 V. On the L298N motor terminal it is right.
- Manufacturer: a part from the 4WD kit.

## Technical specification

| Parameter | Value |
| --- | --- |
| Voltage | about 6 V alkaline, about 4.8 V NiMH |
| Current | enough for TT motors for a short time. The cells heat on a long short |
| Where | the L298N motor terminal, not VIN |

## Construction and pinout

![4×AA holder](../images/battery-holder-4aa-pinout.svg)

Red is plus, black is minus. You insert the cells matching the drawing in the holder. One reversed cell subtracts voltage instead of adding it.

| Pin | Where to find it | Function |
| --- | --- | --- |
| + | red | series plus |
| − | black | minus, common ground with the Uno |

## How it works, step by step

1. Four cells, matching the arrows.
2. Red to the bridge terminal marked +12 V, despite the 12 V label.
3. Black to the bridge GND and to the Uno GND.

## Wiring

![Holder to the motor terminal](../images/battery-holder-4aa-wiring.svg)

Common ground is required. Without it the motor directions are random.

| 4×AA | L298N | Notes |
| --- | --- | --- |
| czerwony | L298N +12V | motor supply |
| czarny | GND | bridge and Uno |

Wiring and schematic: [lesson 04](/en/components/04-power-boards-and-buck/), [lesson 29](/en/components/29-l298n-tt-motors-and-shield/).

## Sample code

The code is with the bridge, not with the holder.

A meter on an open holder reads about 6 V. An Uno with this voltage on VIN restarts in a loop. The motors run when the bridge has this rail and a common ground.

## Limitations and problems

- On VIN it is too low.
- Shorted wires heat the cells.
- One cell backwards gives about 3 V or less, and the motors barely move.

## Applications

- Supply for `l298n-motor-driver` on the 4WD robot.

## Sources

- Lesson in this repository: [lesson 04](/en/components/04-power-boards-and-buck/).
- Lesson in this repository: [lesson 29](/en/components/29-l298n-tt-motors-and-shield/).
