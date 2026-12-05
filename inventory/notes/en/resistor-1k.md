# 1 kΩ resistor

## Basic information

- Name: 1 kΩ resistor.
- Model: a kit resistor.
- Type: passive.
- Use: base current for an S8050 or S8550.
- How it works: it limits the current between a GPIO and the base. At 5 V, with a base-emitter drop of about 0.7 V, about 4.3 mA remains.
- Manufacturer: a kit part.

## Technical specification

| Parameter | Value |
| --- | --- |
| Resistance | 1 kΩ |
| Bands | brown, black, red, gold |
| Base current from 5 V | about 4.3 mA |
| Polarity | none |

## Construction and pinout

![1 kΩ resistor](../images/resistor-1k-pinout.svg)

Two legs. In the base circuit one goes to the GPIO and the other to the base. The resistor's direction does not matter.

| Pin | Where to find it | Function |
| --- | --- | --- |
| 1 | from the GPIO | D5 in the motor lesson |
| 2 | to the base | the middle TO-92 leg |

## How it works, step by step

1. HIGH on the GPIO feeds current through 1 kΩ into the base.
2. The transistor conducts a much larger collector current.

## Formulas

`Ib ≈ (5.0 - 0.7) / 1000 = 4.3 mA`. That is enough for an S8050 to switch a small motor, and it is safe for the pin.

## Wiring

![1 kΩ between D5 and the base](../images/resistor-1k-wiring.svg)

Between D5 and the base. Not instead of the transistor.

| Arduino Uno | 1 kΩ resistor | Notes |
| --- | --- | --- |
| D5 | nóżka od GPIO | signal |
| baza | druga nóżka | S8050 or S8550 |

Wiring and schematic: [lesson 06](/en/components/06-transistors-and-dc-motors/).

## Sample code

The code is with `transistor-s8050` and `dc-motor-130`.

The motor runs, and the pin is not hot. The motor sits still while the base is 0.7 V above the emitter: the resistor is there, and the transistor is off for another reason. A base at 5 V with no drop means the resistor is not in series.

## Limitations and problems

- 1 Ω instead of 1 kΩ, from a misread band, overloads the pin.
- For an LED, 1 kΩ makes a dim dot. For an LED, keep 220 Ω.

## Applications

- The base resistor for the S8050 and S8550.

## Sources

- Lesson in this repository: [lesson 06](/en/components/06-transistors-and-dc-motors/).
