# RFID key fob

## Basic information

- Name: proximity key fob.
- Model: a 13.56 MHz tag in a round shell, the same kind of chip as the card.
- Type: a tag, with no pins.
- Use: a second key, easier to carry than the card.
- How it works: like the card. The reader field powers the chip, and the chip sends its UID. The number is different from the card in the same kit.
- Manufacturer: a kit fob, with no single brand.

## Technical specification

| Parameter | Value |
| --- | --- |
| Frequency | 13.56 MHz |
| Supply | from the field, no battery |
| UID | its own, different from `rfid-card` |
| Interface | no pins |

## Construction and pinout

No pins. You hold the flat face against the RC522 antenna.

## How it works, step by step

1. The fob enters the field.
2. It sends its UID.
3. You compare it separately from the card, if both should open the lock.

## Wiring

The wiring is only on the reader.

Wiring and schematic: [lesson 27](/en/components/27-rfid-rc522-and-sd-card-spi/).

## Sample code

The same reader as the card. In a lock you keep a list of UIDs, not one number.

The fob UID is stable and different from the card. If both give the same number, you are reading the same object twice.

## Limitations and problems

- A metal keyring beside it shortens the range.
- A cracked shell does not spoil the chip, as long as the antenna inside is intact.

## Applications

- A second key for the same reader.

## Sources

- Lesson in this repository: [lesson 27](/en/components/27-rfid-rc522-and-sd-card-spi/).
