# IR remote

## Basic information

- Name: infrared remote.
- Model: the kit remote, with a coin cell inside.
- Type: a handheld transmitter.
- Use: keys for `ir-receiver`.
- How it works: a key drives an IR LED in 38 kHz bursts, in the bit pattern of some protocol. The eye does not see it. A phone camera usually sees a purple dot.
- Manufacturer: a kit remote, with no single brand.

## Technical specification

| Parameter | Value |
| --- | --- |
| Supply | a coin cell in the remote |
| Carrier | about 38 kHz |
| Reach | a few metres, aimed at the receiver |
| Interface | no wires to the Uno |

## Construction and pinout

No pins to the board. A dark LED window is on the front. The battery goes in matching the drawing in the compartment.

## How it works, step by step

1. You press a key.
2. The LED in the remote blinks a 38 kHz carrier.
3. The receiver on D2 assembles a button number from that.

## Wiring

You do not solder the remote. You aim it at `ir-receiver`.

Wiring and schematic: [lesson 17](/en/components/17-laser-and-ir-remote/).

## Sample code

The code is on the receiver side, in the `ir-receiver` note.

A phone camera shows a flash in the window when the key works and the battery is good. No flash means an empty battery or a cell inserted backwards.

## Limitations and problems

- A scratched window and sun on the receiver shorten the range. The remote is not the cause.
- Codes from another remote in the house do not match the table you wrote down from this one.

## Applications

- A keypad with no wires, for a setup that has the receiver.

## Sources

- Lesson in this repository: [lesson 17](/en/components/17-laser-and-ir-remote/).
