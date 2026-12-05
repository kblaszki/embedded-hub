# Resistor assortment

## Basic information

- Name: a mixed pack of resistors.
- Model: a bag from the Uno kit, typically from 220 Ω upward. There is no single value.
- Type: passive.
- Use: picking a value that is not in the separate 220 Ω, 1 kΩ, and 10 kΩ bags.
- How it works: every resistor in the bag is an ordinary resistor. Before you insert it, you read the bands. The bag does not make you pick the right one.
- Manufacturer: a kit pack, with no single brand.

## Technical specification

| Parameter | Value |
| --- | --- |
| Contents | mixed values, usually 0.25 W |
| Tolerance | usually 5%, a gold band |
| Identification | the bands, not the place in the bag |

## Construction and pinout

There is no shared pinout. Each part has two legs and bands.

## How it works, step by step

1. You read the bands from the end closer to the edge.
2. The first two digits, the third band is the number of zeros, gold is 5%.
3. If you are unsure, you measure with an ohmmeter.

## Wiring

The value comes from the circuit: 220 Ω at an LED, 1 kΩ at a base, 10 kΩ in a divider.

Wiring and schematic: [lesson 01](/en/components/01-breadboard-led-resistor/).

## Sample code

No code.

An ohmmeter agrees with the bands before the part goes into the circuit. A miss by a factor of ten is the bands read from the wrong end.

## Limitations and problems

- The bag mixes values. Do not take “the one at the edge”.
- 0.25 W is not enough where several volts sit across the resistor at a high current.

## Applications

- A stock of values outside the three separate denominations.

## Sources

- Lesson in this repository: [lesson 01](/en/components/01-breadboard-led-resistor/).
