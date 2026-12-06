# Lekcja 19 — Matryca LED 8×8 ze sterownikiem MAX7219

| Pole | Wartość |
|------|---------|
| **Stage** | Displays |
| **Etap (PL)** | Wyświetlacze |
| **Status** | Ready |
| **Parts focus** | `led-matrix-8x8` |

## Podgląd komponentów

| <img src="../../../inventory/images/led-matrix-8x8.jpg" width="110" alt="led-matrix-8x8" /> |
|:---:|
| `led-matrix-8x8` |

## Cel

Sterować wszystkimi 64 diodami w module `led-matrix-8x8` za pomocą zaledwie **3 pinów Arduino Uno** (`DIN`, `CS`, `CLK`), pamiętać o podłączaniu zawsze do strony wejściowej `IN` (nigdy `OUT`), pilnować budżetu prądu USB przez `setIntensity` i wyświetlić animowane ikony (serce i uśmiech) na Arduino Uno.

## Kryteria sukcesu

- [ ] Podłączasz Arduino do złącza **`DIN` (wejście)** płytki MAX7219 — nigdy do wyjścia łańcuchowego `DOUT`!
- [ ] Ustawiasz bezpieczną jasność na USB (`setIntensity(0, 3)` — pełna jasność 64 LED to ~320 mA na jeden panel!).
- [ ] Matryca 8×8 płynnie przełącza ikonę serca i uśmiechu przez bibliotekę `LedControl`.

## Części

| Podgląd | Ilość | Nazwa | `parts.yaml` id |
|---------|---------|---------|-------------------|
| <img src="../../../inventory/images/arduino-uno-r3.jpg" width="48" alt="arduino-uno-r3" /> | 1 | Arduino Uno R3 | `arduino-uno-r3` |
| <img src="../../../inventory/images/led-matrix-8x8.jpg" width="48" alt="led-matrix-8x8" /> | 1 | Moduł matrycy LED 8×8 (sterownik SPI MAX7219) | `led-matrix-8x8` |
| <img src="../../../inventory/images/jumper-wires.jpg" width="48" alt="jumper-wires" /> | 5 | Przewody połączeniowe (męsko-żeńskie) | `jumper-wires` |

## Wymagania wstępne

- [16 — Rejestr przesuwny 74HC595](16-74hc595-shift-register.md)

## Pojęcia

### Jak działa sterownik MAX7219
Bez sterownika 64 diody wymagałyby 16 pinów Arduino, 8 rezystorów i ręcznego multipleksowania. Układ **MAX7219** pod czerwoną kostką LED załatwia wszystko za Ciebie:
- **Multipleksowanie 800 Hz ze stabilizacją prądu** (zero migotania, bez zewnętrznych rezystorów!).
- **16-stopniowa regulacja jasności** (`0` najsłabiej → `15` najjaśniej; na USB trzymaj `2–5`!).
- **Interfejs 3-przewodowy (`DIN`, `CS`/`LOAD`, `CLK`):** wysyła 16-bitowe komendy `[rejestr, dane]`, zatrzaskiwane zboczem `CS HIGH`.
- **Łączenie łańcuchowe (daisy-chain):** połącz `DOUT → kolejny DIN` ze wspólnym `CLK`/`CS`/`5V`/`GND`, aby zbudować tablicę 32×8 z tych samych 3 pinów! *(Przy 4+ modułach daj zewnętrzne 5 V.)*
- **Jeśli masz gołą kostkę 16-pinową bez płytki MAX7219:** wymaga 16 pinów i 8× 220 Ω (albo dwóch układów `74hc595`). Moduły z zestawu Kit 01 mają zazwyczaj wbudowaną płytkę MAX7219.

## Okablowanie

![Schemat: matryca LED 8x8 MAX7219 podłączona przez D11 DIN, D10 CS, D13 CLK](../images/wiring/19-led-matrix-8x8-max7219.svg)

| Arduino Uno | `led-matrix-8x8` (**strona WEJŚCIOWA!**) | Uwagi |
|-------------|------------------------------------------|-------|
| `5V` | `VCC` | Trzymaj `setIntensity` ≤ 4 na USB (~100 mA) |
| `GND` | `GND` | Wspólna masa |
| `D11` (MOSI) | **`DIN`** | Wejście danych (**NIE `DOUT`!**) |
| `D10` (SS) | **`CS`** (lub `LOAD`) | Wybór układu / zatrzask |
| `D13` (SCK) | **`CLK`** | Zegar transmisji |

## Schemat ideowy

![Schemat ideowy — Lekcja 19 — Matryca LED 8×8 ze sterownikiem MAX7219](../images/schematics/pl/19-led-matrix-8x8-max7219.png)

## Minimalny szkic (animowane serce i uśmiech)

```cpp
// Lesson 19 - 8x8 MAX7219 LED matrix icons
// Install via Arduino Library Manager: "LedControl" by Eberhard Fahle
#include <LedControl.h>

// Pins: LedControl(DIN=11, CLK=13, CS=10, numDevices=1)
LedControl lc(11, 13, 10, 1);

const uint8_t HEART[8] = {
  0b00000000,
  0b01100110,
  0b11111111,
  0b11111111,
  0b01111110,
  0b00111100,
  0b00011000,
  0b00000000
};

const uint8_t SMILE[8] = {
  0b00111100,
  0b01000010,
  0b10100101,
  0b10000001,
  0b10100101,
  0b10011001,
  0b01000010,
  0b00111100
};

void drawBitmap(const uint8_t img[8]) {
  for (uint8_t row = 0; row < 8; row++) {
    lc.setRow(0, row, img[row]);
  }
}

void setup() {
  lc.shutdown(0, false); // Wake MAX7219 from default power-saving sleep!
  lc.setIntensity(0, 3); // Safe brightness (0..15) for USB 5V
  lc.clearDisplay(0);
}

void loop() {
  drawBitmap(HEART); delay(900);
  drawBitmap(SMILE); delay(900);
}
```

## Częste błędy

- **Podłączenie do `DOUT` zamiast `DIN`:** matryca jest ciemna albo wyświetla losowe piksele.
- **Brak `lc.shutdown(0, false)`:** MAX7219 po włączeniu zasilania domyślnie śpi!
- **Wszystkie 64 LED świecą stale na pełno:** luźny przewód `CS`/`CLK` lub zamienione `DIN` z `CLK`. Popraw kable i zresetuj zasilanie.
- **Kostka LED włożona odwrotnie w podstawkę** (w zestawach do montażu): sprawdź nadruk na PCB przed podłączeniem!

## Weryfikacja

1. Matryca wyraźnie zmienia obraz między sercem a uśmiechem co 0,9 s.
2. Brak migotania i brak losowych kropek w rogach.

## Dalej

1. [20 — Wyświetlacze LCD 1602 i OLED 128×32 na magistrali I2C](20-lcd1602-and-oled-i2c.md) — tekst i grafika na 2 przewodach!

---

**Dostępne też:** [English](../en/19-led-matrix-8x8-max7219.md)
