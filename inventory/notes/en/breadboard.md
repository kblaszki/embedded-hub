# Breadboard

## Basic information

- Name: a solderless breadboard.
- Model: the kit board, with a groove down the middle.
- Type: connections.
- Use: building the circuits in these notes without a soldering iron.
- How it works: five holes in a row are shorted together. The centre groove splits the row, which is why a chip sits with its legs on opposite sides. The rails on the sides, red and blue, run lengthwise and are not connected to the rows until you short them yourself.
- Manufacturer: a kit board.

## Technical specification

| Parameter | Value |
| --- | --- |
| Row | 5 holes, one node |
| Groove | splits a row into two groups of five |
| Rails | red and blue along the edge. Sometimes broken at half the length |
| Current | the contacts are not for a TT motor. For signals and LEDs, yes |

## Construction and pinout

![Breadboard: rows and rails](../images/breadboard-pinout.svg)

A hole has no pin name. The row matters. Two legs in the same group of five holes are shorted. Two legs on opposite sides of the groove are not.

| Pin | Where to find it | Function |
| --- | --- | --- |
| rząd | five holes | one node |
| rów | the centre | the gap under a chip |
| czerwona | the edge | a rail you connect to 5 V yourself |
| niebieska | the edge | ground rail |

## How it works, step by step

1. You connect the red rail to 5 V and the blue rail to GND.
2. You put component legs in one row when they should be shorted, or in neighbouring rows when a wire should continue.
3. A chip sits on the groove.

## Wiring

![5 V and GND to the rails](../images/breadboard-wiring.svg)

From the Uno: 5 V to red, GND to blue. The rest of the circuit uses those rails.

| Arduino Uno | Breadboard | Notes |
| --- | --- | --- |
| 5V | czerwona szyna | plus |
| GND | niebieska szyna | ground |

Wiring and schematic: [lesson 01](/en/components/01-breadboard-led-resistor/).

## Sample code

No code.

An LED and resistor between the red rail and the blue rail light when the rails have power. They stay dark while the 5 V pin has voltage: the rail is broken halfway, or the wire is in a different row from the leg.

## Limitations and problems

- Worn contacts hold a leg weakly, and the circuit works until the table moves.
- A thick lab-plug pin spreads the contact.
- A rail split in the middle looks like one wire, and it is not.

## Applications

- Every circuit in these notes, before any soldering.

## Sources

- Lesson in this repository: [lesson 01](/en/components/01-breadboard-led-resistor/).
