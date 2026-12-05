# RFID card

## Basic information

- Name: proximity card.
- Model: a 13.56 MHz card that matches the RC522, usually MIFARE Classic.
- Type: a tag, with no pins.
- Use: a key the reader recognises by UID.
- How it works: the card holds an antenna and a chip with no battery. The reader field powers it. The chip sends the UID back. The card itself does not light up and has no connector.
- Manufacturer: a kit card, with no single brand.

## Technical specification

| Parameter | Value |
| --- | --- |
| Frequency | 13.56 MHz |
| Supply | from the reader field, no battery |
| UID | usually 4 bytes, sometimes 7 |
| Interface | no pins. It talks only to `rfid-rc522` |

## Construction and pinout

No pins. You hold the card flat on the antenna, print upward, within a few centimetres.

## How it works, step by step

1. The card enters the 13.56 MHz field.
2. The chip in the card wakes and sends the UID.
3. The reader prints that number. You decide whether to accept it.

## Wiring

You do not wire the card. The wiring is on `rfid-rc522`.

Wiring and schematic: [lesson 27](/en/components/27-rfid-rc522-and-sd-card-spi/).

## Sample code

The code is in the reader. This fragment only shows that the card UID is bytes you compare.

```cpp
bool sameUid(byte *uid, byte size) {
  const byte mine[4] = {0xDE, 0xAD, 0xBE, 0xEF};
  if (size != 4) return false;
  for (byte i = 0; i < 4; i++) if (uid[i] != mine[i]) return false;
  return true;
}
```

Put the UID printed from your card here, not the sample DE AD BE EF. `true` means that one card. The kit's other card has a different number.

## Limitations and problems

- Bending the card breaks the antenna inside and the reader goes quiet.
- Two cards at once produce a random read.
- The UID is not a password. It can be copied onto another card.

## Applications

- A key for an RC522 lock.

## Sources

- Lesson in this repository: [lesson 27](/en/components/27-rfid-rc522-and-sd-card-spi/).
