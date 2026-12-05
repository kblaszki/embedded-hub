# SD card module

## Basic information

- Name: microSD card reader.
- Model: a small SPI board with a socket.
- Type: storage.
- Use: a log that will not fit in the Uno's SRAM.
- How it works: the card speaks SPI. Each device on that bus has its own chip select. You finish a write with `close()`, or the last bytes stay in the buffer.
- Manufacturer: a kit module, with no single brand.

## Technical specification

| Parameter | Value |
| --- | --- |
| Voltage | 3.3 V logic. Some boards have a regulator, and then VCC can be 5 V. Check whether the board has an AMS1117 or similar |
| Interface | SPI, chip select separate from the RC522 |
| Filesystem | FAT16 or FAT32. Format a new card as FAT |
| Current | tens of mA while writing |

## Construction and pinout

![SD module: CS, MOSI, MISO, SCK, VCC, GND](../images/sd-card-module-pinout.svg)

The pins are labeled CS, MOSI, MISO, SCK, VCC, GND. The order on the header is often different from the RC522. Read the labels.

| Pin | Where to find it | Function |
| --- | --- | --- |
| VCC | labeled VCC | 3.3 V, or 5 V when a regulator is fitted |
| GND | labeled GND | ground |
| CS | labeled CS | card select, D4 when the RC522 sits on D10 |
| MOSI | labeled MOSI | D11 |
| MISO | labeled MISO | D12 |
| SCK | labeled SCK or CLK | D13 |

## How it works, step by step

1. Before `SD.begin` you raise chip select on every other SPI device, so they do not talk at once.
2. `SD.begin(cs)` mounts FAT.
3. You open a file, write, and close.

## Wiring

![Uno: SPI, CS on D4](../images/sd-card-module-wiring.svg)

CS on D4, so it does not fight the RFID reader's chip select on D10. SCK, MOSI, and MISO are shared.

| Arduino Uno | SD card module | Notes |
| --- | --- | --- |
| 5V albo 3.3V | VCC | 5V only with a regulator on the board |
| GND | GND | common ground |
| D13 | SCK | shared SPI |
| D11 | MOSI | shared SPI |
| D12 | MISO | shared SPI |
| D4 | CS | separate from the RC522 |

Wiring and schematic: [lesson 27](/en/components/27-rfid-rc522-and-sd-card-spi/).

## Sample code

The SD library ships with the Arduino IDE. `file.close()` is part of the write, not a courtesy at the end of the program.

```cpp
#include <SPI.h>
#include <SD.h>

void setup() {
  Serial.begin(9600);
  pinMode(10, OUTPUT);
  digitalWrite(10, HIGH);
  if (!SD.begin(4)) {
    Serial.println("no card");
    return;
  }
  File file = SD.open("LOG.TXT", FILE_WRITE);
  if (file) {
    file.println("ok");
    file.close();
  }
}

void loop() {}
```

`no card` means the wrong chip select, a bad card, the wrong FAT, or no supply. A `LOG.TXT` file with a line `ok` means the write finished. An empty file after a reset during `print` without `close` is a truncated buffer.

## Limitations and problems

- A card formatted exFAT or NTFS will not come up with this library.
- Pulling the card during a write breaks the filesystem.
- Some boards do not release MISO and block the RC522 on the same bus.
- 5 V on a board with no level shifter destroys the card.

## Applications

- A temperature log.
- Storing a UID next to the reader, once the bus already works alone.

## Sources

- Lesson in this repository: [lesson 27](/en/components/27-rfid-rc522-and-sd-card-spi/).
