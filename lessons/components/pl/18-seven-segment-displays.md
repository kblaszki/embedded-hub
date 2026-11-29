# Lekcja 18 — Wyświetlacze 7-segmentowe (1- i 4-cyfrowe)

| Pole | Wartość |
|------|---------|
| **Stage** | Displays |
| **Etap (PL)** | Wyświetlacze |
| **Status** | Ready |
| **Parts focus** | `7seg-1digit`, `7seg-common-cathode`, `7seg-4digit` |

## Podgląd komponentów

| <img src="../../../inventory/images/7seg-1digit.jpg" width="110" alt="7seg-1digit" /> | <img src="../../../inventory/images/7seg-common-cathode.jpg" width="110" alt="7seg-common-cathode" /> | <img src="../../../inventory/images/7seg-4digit.jpg" width="110" alt="7seg-4digit" /> |
|:---:|:---:|:---:|
| `7seg-1digit` | `7seg-common-cathode` | `7seg-4digit` |

## Cel

Opanować budowę wyświetlaczy 7-segmentowych (`a`–`g` + kropka `DP`), zrozumieć, dlaczego **każdy segment** wymaga własnego rezystora 220 Ω (a nie jednego wspólnego na katodzie!), poznać zasadę **multipleksowania** wyświetlacza 4-cyfrowego (oraz wariant 2-przewodowy TM1637) i uruchomić licznik `0–9` na Arduino Uno.

## Kryteria sukcesu

- [ ] Potrafisz wskazać segmenty `a`–`g`, kropkę `DP` oraz dwa środkowe piny wspólnej katody (`Pin 3` i `Pin 8` w typowej kostce 10-pinowej).
- [ ] Wstawiasz **rezystor 220 Ω na każdą linię segmentu (`a`–`g`, `DP`)**, dzięki czemu `1` i `8` świecą jednakowo jasno.
- [ ] Wyświetlacz 1-cyfrowy czysto liczy `0`–`9`, a Ty wiesz, jak podłączyć `7seg-4digit` (multipleksowanie lub TM1637).

## Części

| Podgląd | Ilość | Nazwa | `parts.yaml` id |
|---------|---------|---------|-------------------|
| <img src="../../../inventory/images/arduino-uno-r3.jpg" width="48" alt="arduino-uno-r3" /> | 1 | Arduino Uno R3 | `arduino-uno-r3` |
| <img src="../../../inventory/images/7seg-1digit.jpg" width="48" alt="7seg-1digit" /> <img src="../../../inventory/images/7seg-common-cathode.jpg" width="48" alt="7seg-common-cathode" /> | 1 | Wyświetlacz 7-segmentowy 1-cyfrowy (wspólna katoda) | `7seg-1digit` lub `7seg-common-cathode` |
| <img src="../../../inventory/images/resistor-220.jpg" width="48" alt="resistor-220" /> | 8 | Rezystory 220 Ω *(po 1 na segment `a..g` + `DP`)* | `resistor-220` |
| <img src="../../../inventory/images/7seg-4digit.jpg" width="48" alt="7seg-4digit" /> | 1 | *(Dla porównania)* Wyświetlacz 4-cyfrowy | `7seg-4digit` |
| <img src="../../../inventory/images/breadboard.jpg" width="48" alt="breadboard" /> <img src="../../../inventory/images/jumper-wires.jpg" width="48" alt="jumper-wires" /> | 1 | Płytka stykowa + przewody | `breadboard`, `jumper-wires` |

## Wymagania wstępne

- [01 — Płytka stykowa, LED i rezystor](01-breadboard-led-resistor.md)

## Pojęcia

### Standardowy układ 10 nóżek (5 u góry, 5 u dołu)
Patrząc z przodu (kropka `DP` w prawym dolnym rogu):
- **Górny rząd (od lewej):** `g`, `f`, **`COM` (Pin 8)**, `a`, `b`
- **Dolny rząd (od lewej):** `e`, `d`, **`COM` (Pin 3)**, `c`, `DP`
- **Wspólna Katoda (`7seg-common-cathode`):** `COM` → `GND`; stan `HIGH` zapala segment. *(Dla Wspólnej Anody: `COM` → `5V`, zapala stan `LOW`.)*

### Jak działa `7seg-4digit` (policz najpierw piny!)
1. **Goły wyświetlacz 12-pinowy (`8 segmentów + 4 wybory cyfr DIG1..DIG4`):** wszystkie 4 cyfry dzielą linie `a–g, DP`! Arduino włącza tylko **jedną cyfrę naraz** na ~2 ms (`D10–D13`) i przełącza je tak szybko (~125 Hz), że oko widzi stabilną liczbę czterocyfrową (biblioteka **SevSeg**).
2. **Moduł 4-pinowy (`VCC`, `GND`, `CLK`, `DIO`):** ma wbudowany sterownik **TM1637** — nie potrzebuje rezystorów i zajmuje tylko 2 piny Arduino (biblioteka **TM1637Display**).

## Okablowanie

![Schemat: wyświetlacz 7-segmentowy 1-cyfrowy przez 8x 220 Ohm oraz warianty 4-cyfrowe](../images/wiring/18-seven-segment-displays.jpg)

| Arduino Uno | Rezystor 220 Ω → Segment | Numer pinu (10-pin) |
|-------------|--------------------------|---------------------|
| `D2` | `220 Ω` → **`a`** (góra) | Pin 7 |
| `D3` | `220 Ω` → **`b`** (prawa góra) | Pin 6 |
| `D4` | `220 Ω` → **`c`** (prawy dół) | Pin 4 |
| `D5` | `220 Ω` → **`d`** (dół) | Pin 2 |
| `D6` | `220 Ω` → **`e`** (lewy dół) | Pin 1 |
| `D7` | `220 Ω` → **`f`** (lewa góra) | Pin 9 |
| `D8` | `220 Ω` → **`g`** (środek) | Pin 10 |
| `D9` | `220 Ω` → **`DP`** (kropka) | Pin 5 |
| `GND` | **`COM`** (Wspólna Katoda) | Pin 3 i Pin 8 |

## Schemat ideowy

![Schemat ideowy — Lekcja 18 — Wyświetlacze 7-segmentowe (1- i 4-cyfrowe)](../images/schematics/pl/18-seven-segment-displays.png)

## Minimalny szkic (licznik `0`–`9` na wyświetlaczu 1-cyfrowym)

```cpp
// Lesson 18 - 1-digit Common Cathode 7-segment display counter (0..9)
// Segment order: a=D2, b=D3, c=D4, d=D5, e=D6, f=D7, g=D8, DP=D9
const uint8_t SEG_PINS[7] = { 2, 3, 4, 5, 6, 7, 8 };
constexpr uint8_t DP_PIN  = 9;

// Bitmask 0b0gfedcba (1 = ON for Common Cathode)
const uint8_t DIGITS[10] = {
  0b00111111, // 0
  0b00000110, // 1
  0b01011011, // 2
  0b01001111, // 3
  0b01100110, // 4
  0b01101101, // 5
  0b01111101, // 6
  0b00000111, // 7
  0b01111111, // 8
  0b01101111  // 9
};

void showDigit(uint8_t n, bool dot) {
  uint8_t mask = DIGITS[n % 10];
  for (uint8_t i = 0; i < 7; i++) {
    digitalWrite(SEG_PINS[i], (mask >> i) & 1);
  }
  digitalWrite(DP_PIN, dot ? HIGH : LOW);
}

void setup() {
  for (uint8_t p : SEG_PINS) pinMode(p, OUTPUT);
  pinMode(DP_PIN, OUTPUT);
}

void loop() {
  for (uint8_t n = 0; n < 10; n++) {
    showDigit(n, (n % 2 == 0)); // Blink decimal point on even numbers
    delay(600);
  }
}
```

## Częste błędy

- **Jeden wspólny rezystor 220 Ω na `COM`:** wtedy `1` (2 segmenty) świeci bardzo jasno, a `8` (7 segmentów) ledwo się żarzy! Zawsze dawaj osobny rezystor na każdy segment.
- **Wyświetlacz w ogóle nie świeci:** sprawdź, czy nie jest ze Wspólną Anodą (`COM` → `5V`, segment → `GND`).
- **Brak wolnych pinów Uno:** możesz sterować takim wyświetlaczem przez `74hc595` (Lekcja 16) z użyciem zaledwie **3 pinów**!

## Weryfikacja

1. Cyfry `0, 1, 2, 3, 4, 5, 6, 7, 8, 9` wyświetlają się ostro i równomiernie co 0,6 s.
2. Kropka `DP` zapala się przy liczbach parzystych.

## Dalej

1. [19 — Matryca LED 8×8 z MAX7219](19-led-matrix-8x8-max7219.md) — 64 diody LED z zaledwie 3 pinów!

---

**Dostępne też:** [English](../en/18-seven-segment-displays.md)
