# 220 Ω resistor

## Basic information

- Name: 220 Ω resistor.
- Model: a kit resistor, usually 0.25 W.
- Type: passive.
- Use: limiting LED current at 5 V.
- How it works: the current through it is the voltage across it divided by 220 Ω. With an LED it takes the difference between 5 V and Vf.
- Manufacturer: a kit part.

## Technical specification

| Parameter | Value |
| --- | --- |
| Resistance | 220 Ω |
| Bands | red, red, brown, gold at 5% |
| Power | usually 0.25 W. At 5 V across the resistor alone that would be too much, but with an LED it is about 0.05 W |
| Polarity | none |

## Construction and pinout

![220 Ω resistor](../images/resistor-220-pinout.svg)

Two legs, either way around. You read the bands from the end closer to the edge. The gold band is usually last.

| Pin | Where to find it | Function |
| --- | --- | --- |
| 1 | one leg | to a GPIO or 5 V |
| 2 | the other leg | to the LED anode |

## How it works, step by step

1. The voltage across the resistor is 5 V minus the LED Vf.
2. The current is the same in the resistor and the LED, because they are in series.

## Formulas

`I = (Vcc - Vf) / 220`. For a red LED and 2 V: `(5 - 2) / 220 ≈ 14 mA`.

## Wiring

![220 Ω in series with an LED](../images/resistor-220-wiring.svg)

In series with an LED. The resistor alone between 5 V and ground runs hotter than it does as an LED limiter, and that is not its job in these kits.

| Arduino Uno | 220 Ω resistor | Notes |
| --- | --- | --- |
| D8 | nóżka 1 | source |
| anoda LED | nóżka 2 | series |

Wiring and schematic: [lesson 01](/en/components/01-breadboard-led-resistor/).

## Sample code

The resistor has no code. The sketch is with the LED.

An LED at a normal brightness means the 220 Ω is in series. A blinding, hot LED means a short around the resistor, or a much smaller value.

## Limitations and problems

- A mix-up with 220 kΩ gives an LED that barely lights. The gold band and the lack of two extra zeros tell 220 Ω from 220 kΩ.
- It is not a fuse.

## Applications

- Every 5 mm LED in this kit at 5 V.

## Sources

- Lesson in this repository: [lesson 01](/en/components/01-breadboard-led-resistor/).
