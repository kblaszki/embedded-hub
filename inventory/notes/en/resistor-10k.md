# 10 kΩ resistor

## Basic information

- Name: 10 kΩ resistor.
- Model: a kit resistor.
- Type: passive.
- Use: the bottom of a divider with a photoresistor or a thermistor, a pull-up when the pin has none of its own.
- How it works: with a second 10 kΩ part it makes half the voltage at the middle node, when both have the same ohms. A 10 kΩ thermistor at 25 °C is exactly that case.
- Manufacturer: a kit part.

## Technical specification

| Parameter | Value |
| --- | --- |
| Resistance | 10 kΩ |
| Bands | brown, black, orange, gold |
| Role | a divider or a pull-up. Too large to limit an LED to a decent brightness |
| Polarity | none |

## Construction and pinout

![10 kΩ resistor](../images/resistor-10k-pinout.svg)

Two legs. In a divider one is on the node with A0, the other on ground, when the fixed resistor is on the bottom.

| Pin | Where to find it | Function |
| --- | --- | --- |
| 1 | the node | A0 and the other part |
| 2 | ground or supply | bottom or top of the divider |

## How it works, step by step

1. Two parts in series share the voltage in proportion to resistance.
2. The node goes to A0, which draws almost no current.

## Formulas

When the lower resistor is 10 kΩ and the upper part has resistance R: `Vnode = 5.0 * 10000 / (R + 10000)`.

## Wiring

![10 kΩ from A0 to GND](../images/resistor-10k-wiring.svg)

With the LDR and NTC in these notes: 10 kΩ between A0 and GND.

| Arduino Uno | 10 kΩ resistor | Notes |
| --- | --- | --- |
| A0 | węzeł | middle of the divider |
| GND | druga nóżka | bottom |

Wiring and schematic: [lesson 21](/en/components/21-light-flame-and-sound-sensors/).

## Sample code

The read is with `photoresistor` and `thermistor-10k`.

About 512 on A0 with two equal 10 kΩ parts means the divider is built. An end of the scale means a leg is on a rail instead of on the node.

## Limitations and problems

- 10 kΩ in series with an LED gives a barely visible light.
- As a pull-up it is right. As a motor limiter it is useless.

## Applications

- The LDR and NTC divider.
- A button pull-up, when you are not using `INPUT_PULLUP`.

## Sources

- Lesson in this repository: [lesson 21](/en/components/21-light-flame-and-sound-sensors/).
