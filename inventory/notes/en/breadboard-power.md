# Breadboard power supply

## Basic information

- Name: a supply that plugs into a breadboard.
- Model: MB102 class.
- Type: power.
- Use: separate 5 V and 3.3 V rails, when the Uno's 5 V pin is not enough.
- How it works: the module takes voltage from a DC jack or USB and puts on the rails whatever the jumper selects: 5 V, off, or 3.3 V. It does not regulate “by itself” to a potentiometer value. There is no potentiometer.
- Manufacturer: a kit module, with no single brand.

## Technical specification

| Parameter | Value |
| --- | --- |
| Input | about 6.5–12 V on the DC jack, or USB |
| Output | a jumper for 5 V, OFF, or 3.3 V, separately on each rail |
| Current | a few hundred milliamps combined. This is not the 4WD motor supply |
| Polarity | the module plus on the breadboard's red stripe |

## Construction and pinout

![MB102: 5 V / OFF / 3.3 V jumpers](../images/breadboard-power-pinout.svg)

Two rows of pins go into the breadboard rails. The jumper by each rail has three positions. The + mark on the module has to meet the red stripe. Inserted backwards, the module puts plus on the blue rail.

| Pin | Where to find it | Function |
| --- | --- | --- |
| DC | the barrel jack | 6.5–12 V input |
| USB | the USB jack, if fitted | the other input |
| zworka | by each rail | 5 V, OFF, 3.3 V |
| + | the pins by the red stripe | the jumper's output |

## How it works, step by step

1. You plug the module in so plus is on the red rail.
2. You set the jumper to OFF, apply the input, and measure the rail.
3. Only then do you move the jumper to 5 V or 3.3 V and connect the circuit.

## Wiring

![DC input and the breadboard rails](../images/breadboard-power-wiring.svg)

The rail ground has to be common with the Uno ground if a signal from the rail goes to A0 or to a GPIO.

| Zasilanie | Breadboard power supply | Notes |
| --- | --- | --- |
| gniazdo DC | wejście modułu | 6.5–12 V, plus in the centre of a typical plug |
| szyna + | układ | after you measure |
| szyna − | GND Uno | common ground |

Wiring and schematic: [lesson 04](/en/components/04-power-boards-and-buck/).

## Sample code

The module has no code. If the Uno should watch the rail voltage, you measure it through a divider, not directly, when the rail can sit above 5 V.

A multimeter on the rail shows about 5.0 V or 3.3 V matching the jumper. 0 V with the module LED on means the jumper is OFF, or plus is on the blue rail.

## Limitations and problems

- Inserting it backwards swaps the rails.
- An input above about 12 V heats the regulators.
- TT motors on this module collapse the voltage at startup.

## Applications

- A 3.3 V rail next to an Uno, whose own 3.3 V pin is weak.
- Powering part of the circuit from the module USB and the logic from the Uno, with a common ground.

## Sources

- Lesson in this repository: [lesson 04](/en/components/04-power-boards-and-buck/).
