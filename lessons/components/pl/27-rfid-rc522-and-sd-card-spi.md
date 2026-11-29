# Lekcja 27 — Czytnik RFID RC522 i moduł karty SD na magistrali SPI

| Pole | Wartość |
|------|---------|
| **Stage** | Buses |
| **Etap (PL)** | Magistrale |
| **Status** | Ready |
| **Parts focus** | `rfid-rc522`, `rfid-card`, `rfid-key-fob`, `sd-card-module` |

## Podgląd komponentów

| <img src="../../../inventory/images/rfid-rc522.jpg" width="110" alt="rfid-rc522" /> | <img src="../../../inventory/images/rfid-card.jpg" width="110" alt="rfid-card" /> | <img src="../../../inventory/images/rfid-key-fob.jpg" width="110" alt="rfid-key-fob" /> | <img src="../../../inventory/images/sd-card-module.jpg" width="110" alt="sd-card-module" /> |
|:---:|:---:|:---:|:---:|
| `rfid-rc522` | `rfid-card` | `rfid-key-fob` | `sd-card-module` |

## Cel

Opanować szybką 4-przewodową magistralę **SPI** (`D13` SCK, `D11` MOSI, `D12` MISO + osobny pin **Chip Select `CS`** dla każdego modułu), ochronić ściśle **3,3-woltowy** czytnik `rfid-rc522` przed trwałym spaleniem napięciem 5 V, zrozumieć współdzielenie SPI z `sd-card-module` (`D4`) oraz zbudować kontrolę dostępu RFID z diodą Zieloną (`D7`) i Czerwoną (`D6`) na Arduino Uno.

## Kryteria sukcesu

- [ ] **ZAWSZE** zasilasz `rfid-rc522` z **`3.3V`** — nigdy z `5V` (5 V trwale niszczy układ MFRC522!).
- [ ] Rozumiesz, że w SPI linie `SCK`/`MOSI`/`MISO` są wspólne, a każde urządzenie ma własny pin `CS` (`D10` dla RC522, `D4` dla karty SD).
- [ ] Przyłożenie `rfid-card` lub `rfid-key-fob` wypisuje unikalny 4-bajtowy UID w Serial Monitorze i zapala Zieloną LED (`D7`) dla uprawnionej karty lub Czerwoną (`D6`) dla nieznanej.

## Części

| Podgląd | Ilość | Nazwa | `parts.yaml` id |
|---------|---------|---------|-------------------|
| <img src="../../../inventory/images/arduino-uno-r3.jpg" width="48" alt="arduino-uno-r3" /> | 1 | Arduino Uno R3 | `arduino-uno-r3` |
| <img src="../../../inventory/images/rfid-rc522.jpg" width="48" alt="rfid-rc522" /> | 1 | Moduł czytnika RFID RC522 (**TYLKO 3,3 V!**) | `rfid-rc522` |
| <img src="../../../inventory/images/rfid-card.jpg" width="48" alt="rfid-card" /> <img src="../../../inventory/images/rfid-key-fob.jpg" width="48" alt="rfid-key-fob" /> | 1 | Biała karta MIFARE + niebieski brelok RFID | `rfid-card`, `rfid-key-fob` |
| <img src="../../../inventory/images/sd-card-module.jpg" width="48" alt="sd-card-module" /> | 1 | *(Dla porównania / wspólna magistrala)* Moduł karty SD SPI | `sd-card-module` |
| <img src="../../../inventory/images/led-5mm-green.jpg" width="48" alt="led-5mm-green" /> <img src="../../../inventory/images/led-5mm-red.jpg" width="48" alt="led-5mm-red" /> | 2 | Diody LED 5 mm (Zielona + Czerwona) + 2× 220 Ω | `led-5mm-green`, `led-5mm-red`, `resistor-220` |
| <img src="../../../inventory/images/breadboard.jpg" width="48" alt="breadboard" /> <img src="../../../inventory/images/jumper-wires.jpg" width="48" alt="jumper-wires" /> | 1 | Płytka stykowa + przewody | `breadboard`, `jumper-wires` |

## Wymagania wstępne

- [20 — Wyświetlacze LCD 1602 i OLED 128×32 na magistrali I2C](20-lcd1602-and-oled-i2c.md)

## Pojęcia

### Jak działa SPI (i po co jest `CS`)
W przeciwieństwie do 2-przewodowego I2C (adresowego), **SPI** używa 3 wspólnych linii + **1 pinu wyboru `CS`/`SS` na każde urządzenie**:
- **`D13` (`SCK`):** zegar z Arduino.
- **`D11` (`MOSI`):** dane z Arduino do modułu.
- **`D12` (`MISO`):** dane z modułu do Arduino.
- **`CS` / `SS` (active LOW):** Arduino ściąga w stan `LOW` pin `CS` **tylko jednego** modułu naraz (`D10` = `rfid-rc522`, podpisany myląco **`SDA`** na PCB!, `D4` = `sd-card-module` `CS`).
- **KRYTYCZNE OSTRZEŻENIE 3,3 V:**
  - **`rfid-rc522`:** wyłącznie **`3.3V`**! Podanie `5V` błyskawicznie niszczy układ.
  - **`sd-card-module`:** karty SD działają wewnętrznie na 3,3 V. Sprawdź płytkę: moduły z wbudowanym stabilizatorem 3,3 V i buforem konwersji poziomów (`74LVC125A`) przyjmują `5V`; gołe gniazda wymagają `3.3V` + konwertera! Kartę formatuj jako **FAT16/FAT32** (≤ 32 GB) i używaj krótkich nazw `8.3` (`LOG.TXT`).

## Okablowanie

![Schemat: czytnik RFID RC522 (3.3 V!) i moduł SD na wspólnej magistrali SPI z diodami D7/D6](../images/wiring/27-rfid-rc522-and-sd-card-spi.jpg)

| Arduino Uno | `rfid-rc522` (**3,3 V!**) | `sd-card-module` *(opcja wspólne SPI)* |
|-------------|---------------------------|----------------------------------------|
| **`3.3V`** | **`3.3V`** (**NIGDY 5V!**) | *(daj `5V` TYLKO jeśli ma LDO + bufor)* |
| `GND` | `GND` | `GND` |
| `D13` (SCK) | `SCK` | `SCK` |
| `D11` (MOSI) | `MOSI` | `MOSI` |
| `D12` (MISO) | `MISO` | `MISO` |
| `D10` (SS) | **`SDA`** *(to jest CS dla RC522!)* | — |
| `D9` | **`RST`** | — |
| `D4` | — | **`CS`** *(Chip Select karty SD)* |
| `D7` / `D6` | `220 Ω` → Zielona LED (`D7`), Czerwona (`D6`) → `GND` | Dostęp przyznany / odmowa |

*(Pin `IRQ` w `rfid-rc522` zostaw niepodłączony. Dla pełnej ochrony logiki 3,3 V na 5 V Uno możesz wstawić dzielniki 1 kΩ/2 kΩ na `MOSI`/`SCK`/`CS`/`RST`.)*

## Schemat ideowy

![Schemat ideowy — Lekcja 27 — Czytnik RFID RC522 i moduł karty SD na magistrali SPI](../images/schematics/pl/27-rfid-rc522-and-sd-card-spi.png)

## Minimalny szkic (czytnik UID RFID + kontrola dostępu)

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

> **Dodawanie zapisu na `sd-card-module` (`D4`):** dodaj `#include <SD.h>`, ustaw oba piny `CS` (`D10` i `D4`) na `HIGH` przed `SD.begin(4)`, otwieraj `"LOG.TXT"` w trybie `FILE_WRITE` i zawsze wywołuj `file.close()`! *(Uwaga: część tanich czytników microSD nie zwalnia linii `MISO`, blokując RC522 na wspólnej magistrali — najpierw przetestuj każdy moduł osobno!)*

## Częste błędy

- **Podpięcie `rfid-rc522` pod `5V`:** trwale niszczy układ MFRC522!
- **Pomylenie opisu `SDA` na RC522 z magistralą I2C `A4`:** w trybie SPI pin `SDA` to **Chip Select (`D10`)**!
- **Nielutowane goldpiny w `rfid-rc522`:** luźno włożona listwa nie łączy stabilnie — przylutuj ją czysto cyną.

## Weryfikacja

1. Przyłóż `rfid-card` oraz `rfid-key-fob` → każdy wyświetla inny 4-bajtowy kod UID i początkowo mruga Czerwoną LED (`D6`).
2. Wpisz 4 bajty swojej karty do `ALLOWED_UID` i wgraj szkic → karta zapala **Zieloną LED (`D7`)**, a brelok **Czerwoną (`D6`)**!

## Dalej

1. [28 — Serwo SG90 i silnik krokowy 28BYJ-48 (ULN2003)](28-servo-sg90-and-stepper-28byj48.md) — precyzyjny ruch kątowy!

---

### Zobacz też

Opcjonalnie: [projects/12-rfid-servo](../../../projects/12-rfid-servo/).

---

**Dostępne też:** [English](../en/27-rfid-rc522-and-sd-card-spi.md)
