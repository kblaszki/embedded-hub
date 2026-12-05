# Battery holder

## Basic information

- Name: the battery holder from the ESP32 kit.
- Model: a holder whose cell count is not fixed in the kit notes. Count the bays before you assume a voltage.
- Type: power.
- Use: a source for VIN or for a converter, after you measure it.
- How it works: cells in series. The voltage is the cell count times about 1.5 V for alkaline cells. Red is plus. You do not connect this to the 5 V pin or to 3V3.
- Manufacturer: a kit part.

## Technical specification

| Parameter | Value |
| --- | --- |
| Voltage | 1.5 V times the number of bays, alkaline. Measure it |
| Wires | red plus, black minus |
| Where | VIN, when it is about 7–12 V. A converter, when you want 5.00 V. Not onto 5 V and not onto 3V3 |

## Construction and pinout

Two wires. The bays in the holder have a plus and minus drawing.

## How it works, step by step

1. You count the bays and insert the cells matching the drawing.
2. You measure the voltage on the open wires.
3. You choose VIN or a converter from that number.

## Wiring

![After measuring, to VIN or a converter](../images/battery-holder-wiring.svg)

After you measure. Common ground with the board, if the grounds are supposed to meet.

| Koszyk | Battery holder | Notes |
| --- | --- | --- |
| czerwony | VIN albo IN+ | after you measure |
| czarny | GND | common ground |

Wiring and schematic: [lesson 04](/en/components/04-power-boards-and-buck/).

## Sample code

No code.

The meter shows about 1.5 V per bay. Much less: one cell backwards, or an empty bay. Do not connect it until you know that number.

## Limitations and problems

- Guessing the voltage from the wire color puts 9 V or 6 V on the wrong pin.
- Shorting the wires heats the cells.

## Applications

- Power for the board or a converter, off USB.

## Sources

- Lesson in this repository: [lesson 04](/en/components/04-power-boards-and-buck/).
