# Lekcja 20 — Wyświetlacze I2C: LCD 1602 i OLED 128×32 (SSD1306)

| Pole | Wartość |
|------|---------|
| **Stage** | Displays |
| **Etap (PL)** | Wyświetlacze |
| **Status** | Ready |
| **Parts focus** | `lcd1602-i2c`, `lcd128x32-i2c` |

## Podgląd komponentów

| <img src="../../../inventory/images/lcd1602-i2c.jpg" width="110" alt="lcd1602-i2c" /> | <img src="../../../inventory/images/lcd128x32-i2c.jpg" width="110" alt="lcd128x32-i2c" /> |
|:---:|:---:|
| `lcd1602-i2c` | `lcd128x32-i2c` |

## Cel

Poznać 2-przewodową magistralę **I2C** (`A4 = SDA`, `A5 = SCL`), wykrywać adresy urządzeń wbudowanym skanerem I2C, wyregulować kontrast niebieskim potencjometrem na `lcd1602-i2c`, poznać wymagania napięciowe `lcd128x32-i2c` (OLED SSD1306) i wyświetlać tekst / licznik czasu na Arduino Uno.

## Kryteria sukcesu

- [ ] Rozumiesz, że wiele urządzeń I2C może dzielić te same dwa przewody **`A4` (SDA) i `A5` (SCL)**, o ile mają różne 7-bitowe adresy hex (`0x27`/`0x3F` dla LCD, `0x3C` dla OLED).
- [ ] Potrafisz rozwiązać najczęstszy problem `lcd1602-i2c` (pusty ekran lub same kwadraciki) kręcąc **niebieskim potencjometrem kontrastu** z tyłu płytki PCF8574.
- [ ] LCD (lub OLED) wyświetla licznik sekund czysto i bez migotania.

## Części

| Podgląd | Ilość | Nazwa | `parts.yaml` id |
|---------|---------|---------|-------------------|
| <img src="../../../inventory/images/arduino-uno-r3.jpg" width="48" alt="arduino-uno-r3" /> | 1 | Arduino Uno R3 | `arduino-uno-r3` |
| <img src="../../../inventory/images/lcd1602-i2c.jpg" width="48" alt="lcd1602-i2c" /> | 1 | Wyświetlacz tekstowy LCD 1602 z konwerterem I2C (`0x27`/`0x3F`) | `lcd1602-i2c` |
| <img src="../../../inventory/images/lcd128x32-i2c.jpg" width="48" alt="lcd128x32-i2c" /> | 1 | *(Opcjonalnie / Zamiennie)* Wyświetlacz OLED 0,91" 128×32 I2C (`0x3C`) | `lcd128x32-i2c` |
| <img src="../../../inventory/images/jumper-wires.jpg" width="48" alt="jumper-wires" /> | 4 | Przewody połączeniowe | `jumper-wires` |

## Wymagania wstępne

- [02 — Miganie wyjścia cyfrowego](02-digital-output-blink.md)

## Pojęcia

### Porównanie Twoich dwóch wyświetlaczy I2C

| Cecha | `lcd1602-i2c` (HD44780 + PCF8574) | `lcd128x32-i2c` (OLED SSD1306) |
|-------|-----------------------------------|--------------------------------|
| Zasilanie `VCC` | **5 V** (wymagane dla kontrastu i podświetlenia!) | **3,3 V** *(większość płytek ma LDO 3,3–5 V, ale 3,3 V jest zawsze bezpieczne!)* |
| Typowy adres I2C | **`0x27`** (czasem `0x3F`) | **`0x3C`** (rzadko `0x3D`) |
| Rozdzielczość | 16 znaków × 2 wiersze | 128 × 32 samoświecące piksele (grafika + czcionki!) |
| Biblioteka Arduino | `LiquidCrystal I2C` (Frank de Brabander) | `Adafruit SSD1306` + `Adafruit GFX` |
| Kluczowa uwaga | **Niebieski potencjometr kontrastu** + zworka podświetlenia z tyłu! | Zajmuje **512 B RAM Uno** na bufor ekranu (unikaj ciężkich obiektów `String`!). |

- **Jak działa I2C?** Dwie linie: **`SDA`** (dane, `A4` w Uno) i **`SCL`** (zegar, `A5` w Uno). Uno wysyła na początku 7-bitowy adres urządzenia — dlatego `lcd1602-i2c` (`0x27`), `lcd128x32-i2c` (`0x3C`) i `gyro-module` (`0x68`) mogą pracować równocześnie na dokładnie tych samych pinach `A4`/`A5`!

## Okablowanie

![Schemat: wyświetlacz LCD 1602 i OLED 128x32 na wspólnej magistrali I2C A4/A5](../images/wiring/20-lcd1602-and-oled-i2c.jpg)

| Arduino Uno | `lcd1602-i2c` | `lcd128x32-i2c` (OLED) | Uwagi |
|-------------|---------------|------------------------|-------|
| `5V` | `VCC` | — | LCD wymaga 5 V |
| `3.3V` | — | `VCC` | Najbezpieczniej dla OLED |
| `GND` | `GND` | `GND` | Wspólna masa |
| `A4` (lub `SDA`) | `SDA` | `SDA` | Dane I2C |
| `A5` (lub `SCL`) | `SCL` | `SCL` | Zegar I2C |

## Schemat ideowy

![Schemat ideowy — Lekcja 20 — Wyświetlacze I2C: LCD 1602 i OLED 128×32 (SSD1306)](../images/schematics/pl/20-lcd1602-and-oled-i2c.png)

## Minimalny szkic (skaner I2C + licznik czasu na `lcd1602-i2c`)

```cpp
// Lesson 20 - I2C bus scanner + live uptime counter on lcd1602-i2c
// Install via Library Manager: "LiquidCrystal I2C" by Frank de Brabander
#include <Wire.h>
#include <LiquidCrystal_I2C.h>

// Change to 0x3F if the Serial I2C scanner reports 0x3F instead of 0x27!
LiquidCrystal_I2C lcd(0x27, 16, 2);

void scanI2C() {
  Serial.println("Scanning I2C bus (A4=SDA, A5=SCL)...");
  for (uint8_t addr = 1; addr < 127; addr++) {
    Wire.beginTransmission(addr);
    if (Wire.endTransmission() == 0) {
      Serial.print("  Found device at 0x");
      Serial.println(addr, HEX);
    }
  }
}

void setup() {
  Serial.begin(9600);
  Wire.begin();
  scanI2C();

  lcd.init();
  lcd.backlight();
  lcd.setCursor(0, 0);
  lcd.print("Embedded Hub I2C");
}

void loop() {
  lcd.setCursor(0, 1);
  lcd.print("Uptime: ");
  lcd.print(millis() / 1000);
  lcd.print(" s   "); // Trailing spaces erase old digits without flicker!
  delay(250);
}
```

> **Szybka wskazówka dla `lcd128x32-i2c` (SSD1306):** zainstaluj `Adafruit SSD1306` + `Adafruit GFX`, wywołaj `display.begin(SSD1306_SWITCHCAPVCC, 0x3C)`, wypisz tekst przez `display.print(...)` i ZAWSZE na końcu wywołaj **`display.display()`**, żeby wysłać bufor na ekran!

## Częste błędy

- **Ekran świeci samymi białymi prostokątami albo jest pusty (`lcd1602-i2c`):** weź mały śrubokręt i przekręć **niebieski potencjometr kontrastu** z tyłu płytki!
- **Zły adres I2C (`0x27` vs `0x3F`):** otwórz Serial Monitor (9600) — funkcja `scanI2C()` poda dokładny adres znalezionego ekranu!
- **Zamienione `SDA` (`A4`) i `SCL` (`A5`):** skaner zwróci 0 urządzeń.
- **Wywoływanie `lcd.clear()` w każdej iteracji `loop()`:** ekran migocze — zamiast tego nadpisuj tekst ze spacjami na końcu (`"   "`).

## Weryfikacja

1. Serial Monitor wypisuje `Found device at 0x27` (lub `0x3F` / `0x3C`).
2. Na `lcd1602-i2c` w 1. linii widać `Embedded Hub I2C`, a w 2. płynnie rośnie `Uptime: N s`.

## Dalej

1. [21 — Czujniki światła (LDR), płomienia i dźwięku](21-light-flame-and-sound-sensors.md) — pomiary środowiskowe (analog + próg).

---

### Zobacz też

Opcjonalnie: [projects/08-lcd-sensors](../../../projects/08-lcd-sensors/).

---

**Dostępne też:** [English](../en/20-lcd1602-and-oled-i2c.md)
