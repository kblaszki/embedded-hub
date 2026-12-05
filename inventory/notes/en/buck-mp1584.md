# MP1584 buck converter

## Basic information

- Name: step-down converter.
- Model: a module on the MP1584EN.
- Type: power.
- Use: turning 9–12 V into 5.00 V or 3.30 V for a circuit, with less heat than a linear regulator.
- How it works: the chip switches an inductor and averages the voltage. The potentiometer on the board sets the output. It leaves the factory in a random position. You measure the output before you connect anything to it.
- Manufacturer: a kit module, with no single brand.

## Technical specification

| Parameter | Value |
| --- | --- |
| Input | typically 4.5–28 V |
| Output | adjustable, roughly 0.8–20 V, always below the input |
| Current | about 1–2 A continuous, depending on the piece and the cooling. Do not trust a 3 A sticker without a temperature check |
| Potentiometer | multi-turn. One turn is a large voltage change |

## Construction and pinout

![MP1584: IN+, IN−, OUT+, OUT−](../images/buck-mp1584-pinout.svg)

Four pads: IN+, IN−, OUT+, OUT−. The potentiometer is small, next to the inductor. You do not put battery plus on OUT.

| Pin | Where to find it | Function |
| --- | --- | --- |
| IN+ | labeled IN+ | source plus |
| IN− | labeled IN− | source minus |
| OUT+ | labeled OUT+ | regulated plus |
| OUT− | labeled OUT− | output ground, common with the source |

## How it works, step by step

1. You connect only the input.
2. You measure OUT+ against OUT−.
3. You turn the potentiometer until the meter reads 5.00 V or 3.30 V.
4. Only then do you connect the load.

## Wiring

![Battery on the input, rail on the output](../images/buck-mp1584-wiring.svg)

A 9 V battery on IN. The output to a rail. Output ground common with the Uno, if signals run between them.

| Bateria | MP1584 buck converter | Notes |
| --- | --- | --- |
| bateria + | IN+ | source |
| bateria − | IN− | source |
| szyna + | OUT+ | after you set 5.00 V |
| GND Uno | OUT− | common ground |

Wiring and schematic: [lesson 04](/en/components/04-power-boards-and-buck/).

## Sample code

There is no code. You check the voltage with a meter, not a sketch, before you connect the circuit.

5.00 V on the meter while you turn the potentiometer means the input is alive. A voltage that jumps by a few volts in one turn is normal with a multi-turn knob near the end of its range. Stop at the value the circuit actually needs.

## Limitations and problems

- Connecting the circuit before you measure can put 12 V on a 5 V module.
- A short on the output heats the chip. Not every piece limits the current well.
- The output is noisy from the switching. For an ADC, add a capacitor at the analog input.

## Applications

- 5 V from a 9 V battery or from 12 V, without heating the Uno regulator.

## Sources

- Lesson in this repository: [lesson 04](/en/components/04-power-boards-and-buck/).
