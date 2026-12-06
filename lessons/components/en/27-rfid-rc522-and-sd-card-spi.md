# Lesson 27 — RFID RC522 & SD Card Modules on the SPI Bus

| Field | Value |
|-------|-------|
| **Stage** | Buses |
| **Status** | Ready |
| **Parts focus** | `rfid-rc522`, `rfid-card`, `rfid-key-fob`, `sd-card-module` |

## Component visual preview

| <img src="../../../inventory/images/rfid-rc522.jpg" width="110" alt="rfid-rc522" /> | <img src="../../../inventory/images/rfid-card.jpg" width="110" alt="rfid-card" /> | <img src="../../../inventory/images/rfid-key-fob.jpg" width="110" alt="rfid-key-fob" /> | <img src="../../../inventory/images/sd-card-module.jpg" width="110" alt="sd-card-module" /> |
|:---:|:---:|:---:|:---:|
| `rfid-rc522` | `rfid-card` | `rfid-key-fob` | `sd-card-module` |

## Goal

Master the high-speed **SPI 4-wire bus** (`D13` SCK, `D11` MOSI, `D12` MISO + one dedicated **Chip Select `CS`** pin per device), protect the strictly **3.3 V** `rfid-rc522` reader from permanent 5 V damage, understand how `sd-card-module` shares the exact same SPI bus using `D4` CS, and build a 13.56 MHz RFID access-control gate with Green (`D7`) and Red (`D6`) LEDs on Arduino Uno.

## Success criteria

- [ ] You **ALWAYS** power `rfid-rc522` from **`3.3V`** — never `5V` (5 V permanently destroys the MFRC522 IC!).
- [ ] You understand why SPI shares `SCK`/`MOSI`/`MISO` across devices while each module gets its own `CS` (`D10` for RC522, `D4` for SD card).
- [ ] Tapping `rfid-card` or `rfid-key-fob` prints its unique 4-byte hex UID in Serial Monitor and flashes Green (`D7`) for an authorized tag or Red (`D6`) for unknown tags.

## Parts

| Preview | Qty | Name | `parts.yaml` id |
|---------|-------|--------|-------------------|
| <img src="../../../inventory/images/arduino-uno-r3.jpg" width="48" alt="arduino-uno-r3" /> | 1 | Arduino Uno R3 | `arduino-uno-r3` |
| <img src="../../../inventory/images/rfid-rc522.jpg" width="48" alt="rfid-rc522" /> | 1 | RFID RC522 reader module (**3.3 V ONLY!**) | `rfid-rc522` |
| <img src="../../../inventory/images/rfid-card.jpg" width="48" alt="rfid-card" /> <img src="../../../inventory/images/rfid-key-fob.jpg" width="48" alt="rfid-key-fob" /> | 1 | White MIFARE card + blue RFID key fob | `rfid-card`, `rfid-key-fob` |
| <img src="../../../inventory/images/sd-card-module.jpg" width="48" alt="sd-card-module" /> | 1 | *(Reference / Shared-bus partner)* SD card SPI module | `sd-card-module` |
| <img src="../../../inventory/images/led-5mm-green.jpg" width="48" alt="led-5mm-green" /> <img src="../../../inventory/images/led-5mm-red.jpg" width="48" alt="led-5mm-red" /> | 2 | 5 mm LEDs (Green + Red) + 2× 220 Ω resistors | `led-5mm-green`, `led-5mm-red`, `resistor-220` |
| <img src="../../../inventory/images/breadboard.jpg" width="48" alt="breadboard" /> <img src="../../../inventory/images/jumper-wires.jpg" width="48" alt="jumper-wires" /> | 1 | Breadboard + jumper wires | `breadboard`, `jumper-wires` |

## Prerequisites

- [20 — LCD 1602 & OLED 128×32 on I2C](20-lcd1602-and-oled-i2c.md)

## Concepts

### How SPI works (and why `CS` matters)
Unlike 2-wire I2C (address-based), **SPI** uses 3 shared clock/data wires plus **1 Chip Select (`CS`/`SS`) wire per slave**:
- **`D13` (`SCK`):** clock driven by Arduino.
- **`D11` (`MOSI`):** Master Out → Slave In (commands to RFID/SD).
- **`D12` (`MISO`):** Master In ← Slave Out (data back to Arduino).
- **`CS` / `SS` (active LOW):** Arduino pulls **only ONE** device's `CS` pin `LOW` at a time (`D10` = `rfid-rc522` labeled **`SDA`** on the PCB!, `D4` = `sd-card-module` `CS`).
- **CRITICAL 3.3 V WARNING:**
  - **`rfid-rc522`:** **`3.3V` power ONLY!** Connecting `VCC` to `5V` kills the chip immediately.
  - **`sd-card-module`:** SD cards are 3.3 V internally. Check your board: full-size SD / microSD modules with an onboard 3.3 V LDO + level-shifter buffer IC (`74LVC125A`) accept `5V` on `VCC` and 5 V SPI; bare passive SD sockets require `3.3V` + level shifting! Always format SD cards as **FAT16 or FAT32** (≤ 32 GB) and keep filenames in short `8.3` format (`LOG.TXT`).

## Wiring

![RFID RC522 (3.3 V) & SD Card Shared SPI Bus Schematic](../images/wiring/27-rfid-rc522-and-sd-card-spi.svg)

| Arduino Uno | `rfid-rc522` (**3.3 V!**) | `sd-card-module` *(optional shared SPI)* |
|-------------|---------------------------|------------------------------------------|
| **`3.3V`** | **`3.3V`** (**NEVER 5V!**) | *(use `5V` ONLY if onboard LDO+buffer present)* |
| `GND` | `GND` | `GND` |
| `D13` (SCK) | `SCK` | `SCK` |
| `D11` (MOSI) | `MOSI` | `MOSI` |
| `D12` (MISO) | `MISO` | `MISO` |
| `D10` (SS) | **`SDA`** *(this is RC522 CS!)* | — |
| `D9` | **`RST`** | — |
| `D4` | — | **`CS`** *(SD Chip Select)* |
| `D7` / `D6` | `220 Ω` → Green LED (`D7`), Red LED (`D6`) → `GND` | Access granted / denied feedback |

*(Note: leave `IRQ` on `rfid-rc522` unconnected. For production reliability on 5 V Uno, 1 kΩ/2 kΩ voltage dividers on Uno→RC522 `MOSI`/`SCK`/`CS`/`RST` keep data pins at 3.3 V too.)*

## Electrical schematic

![Electrical schematic — Lesson 27 — RFID RC522 & SD Card Modules on the SPI Bus](../images/schematics/27-rfid-rc522-and-sd-card-spi.png)

## Minimal sketch (RFID UID reader + Authorized card check)

```cpp
// Lesson 27 - RFID RC522 access check (3.3V ONLY!) with Green (D7) & Red (D6) LEDs
// Install via Arduino Library Manager: "MFRC522" by GithubCommunity
#include <SPI.h>
#include <MFRC522.h>

constexpr uint8_t SS_PIN    = 10; // RC522 "SDA" pin
constexpr uint8_t RST_PIN   = 9;
constexpr uint8_t GREEN_LED = 7;
constexpr uint8_t RED_LED   = 6;

// Step 1: Upload, tap your rfid-card, copy its 4-byte hex UID from Serial into here!
const uint8_t ALLOWED_UID[4] = { 0xDE, 0xAD, 0xBE, 0xEF };

MFRC522 rfid(SS_PIN, RST_PIN);

void setup() {
  Serial.begin(9600);
  pinMode(GREEN_LED, OUTPUT);
  pinMode(RED_LED, OUTPUT);
  SPI.begin();
  rfid.PCD_Init();
  Serial.println("Tap rfid-card or rfid-key-fob on the RC522 antenna...");
}

void loop() {
  if (!rfid.PICC_IsNewCardPresent() || !rfid.PICC_ReadCardSerial()) return;

  bool match = (rfid.uid.size == 4);
  Serial.print("Tag UID:");
  for (uint8_t i = 0; i < rfid.uid.size; i++) {
    Serial.print(" 0x");
    if (rfid.uid.uidByte[i] < 0x10) Serial.print('0');
    Serial.print(rfid.uid.uidByte[i], HEX);
    if (i < 4 && rfid.uid.uidByte[i] != ALLOWED_UID[i]) match = false;
  }
  Serial.println(match ? "  -> ACCESS GRANTED" : "  -> DENIED (copy UID into ALLOWED_UID!)");

  digitalWrite(match ? GREEN_LED : RED_LED, HIGH);
  delay(800);
  digitalWrite(GREEN_LED, LOW);
  digitalWrite(RED_LED, LOW);

  rfid.PICC_HaltA();
  rfid.PCD_StopCrypto1();
}
```

> **Adding `sd-card-module` logging on `D4`:** include `<SD.h>`, set both CS pins (`D10` & `D4`) `HIGH` before `SD.begin(4)`, open `"LOG.TXT"` with `FILE_WRITE`, `println(...)`, and always call `file.close()`! *(Note: some cheap microSD boards fail to release `MISO` when `CS` is `HIGH`, blocking RC522 on the same bus — test each module alone first!)*

## Common mistakes

- **Plugging `rfid-rc522` into `5V`:** permanently fries the MFRC522 chip!
- **Confusing the `SDA` label on RC522 with I2C `A4`:** on RC522 in SPI mode, the pin printed `SDA` is actually **SPI Chip Select (`D10`)**!
- **Unsoldered header pins on `rfid-rc522`:** loosely resting the module on male headers gives intermittent contact — solder the 8-pin header cleanly.

## Verify

1. Tap `rfid-card` and `rfid-key-fob` → each prints its unique 4-byte hex UID and flashes Red (`D6`) initially.
2. Paste your card's 4 hex bytes into `ALLOWED_UID`, re-upload → your card flashes **Green (`D7`)** while the other fob flashes **Red (`D6`)**!

## Next

1. [28 — SG90 micro servo & 28BYJ-48 stepper motor (ULN2003)](28-servo-sg90-and-stepper-28byj48.md) — precision angular motion!

---

### See also

Optional: [projects/12-rfid-servo](../../../projects/12-rfid-servo/).

---

**Also available in:** [Polski](../pl/27-rfid-rc522-and-sd-card-spi.md)
