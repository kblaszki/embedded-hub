# RC522

## Basic information

- Name: proximity card reader.
- Model: MFRC522, RC522 board, 13.56 MHz.
- Type: sensor / reader.
- Use: reading the UID of a card or a fob, a simple lock.
- How it works: the reader powers the card with a field and receives its number. It does not know who is holding the card. You get a UID, a serial number. The pin labeled SDA is the SPI chip select on this module, not an I2C bus.
- Manufacturer: an RC522-compatible module. The kit does not name a single brand.

## Technical specification

| Parameter | Value |
| --- | --- |
| Voltage | 3.3 V. 5 V on the supply pin destroys the chip |
| Frequency | 13.56 MHz |
| Interface | SPI. SDA here means CS |
| Reach | a few centimetres, the card flat over the antenna |
| Current | typically 20–40 mA while reading |

## Construction and pinout

![RC522: SDA, SCK, MOSI, MISO, IRQ, GND, RST, 3.3V](../images/rfid-rc522-pinout.svg)

Eight pins in a row. The usual order from the left: SDA, SCK, MOSI, MISO, IRQ, GND, RST, 3.3V. You leave IRQ open. On an Uno the SPI lines are D13 SCK, D11 MOSI, D12 MISO.

| Pin | Where to find it | Function |
| --- | --- | --- |
| SDA | first, labeled SDA | chip select, D10 on an Uno |
| SCK | second | SPI clock, D13 |
| MOSI | third | data to the reader, D11 |
| MISO | fourth | data from the reader, D12 |
| IRQ | fifth | interrupt, leave open |
| GND | sixth | ground |
| RST | seventh | reset, D9 |
| 3.3V | eighth | 3.3 V supply |

5 V on the 3.3V pin ends the reader. On an Uno, take the supply only from the 3.3V pin.

## How it works, step by step

1. The antenna on the board makes a 13.56 MHz field.
2. A card in the field answers with its UID.
3. The microcontroller reads that number over SPI.
4. You compare the UID with the one you read earlier from your own card.

## Wiring

![Uno: SPI and 3.3 V to the RC522](../images/rfid-rc522-wiring.svg)

On an Uno the SPI logic is 5 V and the RC522 is 3.3 V. Many boards tolerate that briefly on the bench. For a permanent build, divide MOSI, SCK, and CS: 1 kΩ from the Uno to the reader pin and 2 kΩ from the reader pin to ground. Leave MISO direct, because the reader drives that toward the Uno.

| Arduino Uno | RC522 | Notes |
| --- | --- | --- |
| 3.3V | 3.3V | never 5V |
| GND | GND | common ground |
| D13 | SCK | clock |
| D11 | MOSI | to the reader |
| D12 | MISO | from the reader |
| D10 | SDA | this is chip select |
| D9 | RST | reset |

Wiring and schematic: [lesson 27](/en/components/27-rfid-rc522-and-sd-card-spi/).

## Sample code

The MFRC522 library. SDA in the constructor is chip select on D10, and the second argument is RST.

```cpp
#include <SPI.h>
#include <MFRC522.h>

MFRC522 rfid(10, 9);

void setup() {
  Serial.begin(9600);
  SPI.begin();
  rfid.PCD_Init();
}

void loop() {
  if (!rfid.PICC_IsNewCardPresent() || !rfid.PICC_ReadCardSerial()) return;
  for (byte i = 0; i < rfid.uid.size; i++) {
    Serial.print(rfid.uid.uidByte[i], HEX);
    Serial.print(" ");
  }
  Serial.println();
  rfid.PICC_HaltA();
}
```

Four or seven HEX bytes are the UID. The same fob gives the same number. A line that stays empty is bad SPI, missing 3.3 V, or the card too far away. A number that changes every read is two cards in the field at once.

## Limitations and problems

- 5 V on the supply destroys the MFRC522.
- Metal under the antenna cuts the range to nothing.
- A shared bus with an SD module can lock up when the SD reader does not release MISO. Bring the RC522 up alone first.
- A UID can be copied. This is not strong authentication.

## Applications

- A lock that accepts one known UID.
- A log of which fob was presented.

## Sources

- Lesson in this repository: [lesson 27](/en/components/27-rfid-rc522-and-sd-card-spi/).
