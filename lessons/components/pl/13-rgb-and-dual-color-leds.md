# Lekcja 13 — Diody RGB, dwukolorowe i dioda samo-migająca

| Pole | Wartość |
|------|---------|
| **Stage** | Outputs |
| **Etap (PL)** | Wyjścia |
| **Status** | Ready |
| **Parts focus** | `rgb-led-cc`, `rgb-led-module`, `rgb-led-smd`, `led-dual-3mm-cc`, `led-dual-color`, `led-blink-auto` |

## Podgląd komponentów

| <img src="../../../inventory/images/rgb-led-cc.jpg" width="110" alt="rgb-led-cc" /> | <img src="../../../inventory/images/rgb-led-module.jpg" width="110" alt="rgb-led-module" /> | <img src="../../../inventory/images/rgb-led-smd.jpg" width="110" alt="rgb-led-smd" /> | <img src="../../../inventory/images/led-dual-3mm-cc.jpg" width="110" alt="led-dual-3mm-cc" /> | <img src="../../../inventory/images/led-dual-color.jpg" width="110" alt="led-dual-color" /> | <img src="../../../inventory/images/led-blink-auto.jpg" width="110" alt="led-blink-auto" /> |
|:---:|:---:|:---:|:---:|:---:|:---:|
| `rgb-led-cc` | `rgb-led-module` | `rgb-led-smd` | `led-dual-3mm-cc` | `led-dual-color` | `led-blink-auto` |

## Cel

Poznać wszystkie sześć wielokolorowych i specjalnych diod LED z inwentarza — dyskretną RGB ze wspólną katodą, moduły RGB/SMD, diody dwukolorowe i samo-migającą — oraz mieszać płynne kolory na Arduino Uno trzema kanałami PWM (`D9`, `D10`, `D11`).

## Kryteria sukcesu

- [ ] Wiesz, dlaczego dyskretna `rgb-led-cc` wymaga **trzech osobnych rezystorów 220 Ω** (po jednym na R, G, B), a nigdy jednego wspólnego na katodzie.
- [ ] Potrafisz rozróżnić Wspólną Katodę (`-` → `GND`, `255` = jasno) od Wspólnej Anody (`+` → `5V`, `0` = jasno) na modułach PCB.
- [ ] Dioda przechodzi czysto przez Czerwony → Zielony → Niebieski → Żółty → Cyjan → Magenta → Biały na `D9/D10/D11`.

## Części

| Podgląd | Ilość | Nazwa | `parts.yaml` id |
|---------|---------|---------|-------------------|
| <img src="../../../inventory/images/arduino-uno-r3.jpg" width="48" alt="arduino-uno-r3" /> | 1 | Arduino Uno R3 | `arduino-uno-r3` |
| <img src="../../../inventory/images/rgb-led-cc.jpg" width="48" alt="rgb-led-cc" /> <img src="../../../inventory/images/rgb-led-module.jpg" width="48" alt="rgb-led-module" /> | 1 | Dioda RGB (dyskretna lub moduł PCB) | `rgb-led-cc`, `rgb-led-module` lub `rgb-led-smd` |
| <img src="../../../inventory/images/resistor-220.jpg" width="48" alt="resistor-220" /> | 3 | Rezystory 220 Ω *(dla gołej LED / modułów bez SMD R)* | `resistor-220` |
| <img src="../../../inventory/images/led-dual-3mm-cc.jpg" width="48" alt="led-dual-3mm-cc" /> <img src="../../../inventory/images/led-dual-color.jpg" width="48" alt="led-dual-color" /> | 1 | (Dla porównania) Diody dwukolorowe / auto-blink | `led-dual-3mm-cc`, `led-dual-color`, `led-blink-auto` |
| <img src="../../../inventory/images/breadboard.jpg" width="48" alt="breadboard" /> <img src="../../../inventory/images/jumper-wires.jpg" width="48" alt="jumper-wires" /> | 1 | Płytka stykowa + przewody | `breadboard`, `jumper-wires` |

## Wymagania wstępne

- [05 — Potencjometr jako wejście analogowe](05-potentiometer-analog-input.md)

## Pojęcia

### Wszystkie warianty LED w Twoim inwentarzu (5 V)

| `parts.yaml` id | Wyprowadzenia | Czy potrzebne rezystory? | Uwagi |
|-----------------|---------------|--------------------------|-------|
| `rgb-led-cc` | 4 nóżki (`R`, `najdłuższa = GND`, `G`, `B`) | **TAK — 3× 220 Ω!** | Wspólna katoda (`255` = pełna jasność). |
| `rgb-led-module` | `−`, `R`, `G`, `B` (płytka z diodą 5 mm) | Sprawdź płytkę! *(często brak SMD R — wtedy dodaj 3× 220 Ω!)* | Sprawdź nadruk `−` (CC) vs `+` (CA). |
| `rgb-led-smd` | `−`, `R`, `G`, `B` (dioda SMD 5050 na PCB) | Zwykle ma SMD *(sprawdź płytkę!)* | Bardzo jasne, szerokie światło RGB. |
| `led-dual-3mm-cc` / `led-dual-color` | `−`, `R`, `G` (lub `Y`) — 3 piny | Sprawdź SMD R (dodaj 220 Ω jeśli brak) | Mieszanie Czerwony + Zielony → Żółty/Bursztynowy! |
| `led-blink-auto` | 3-pin (`S`, `+`, `−`), używa tylko `+5V` i `GND` | Wbudowane | **Wewnętrzny układ sam zmienia kolory** po podaniu 5 V — bez pinu MCU! |

- **Dlaczego 3 osobne rezystory zamiast 1 na wspólnej nóżce?** Czerwona struktura ma spadek ~2,0 V, a Niebieska/Zielona ~3,1 V. Przy jednym wspólnym rezystorze włączenie Czerwonej obniża napięcie do ~2,0 V i **gasi** Niebieską oraz Zieloną!

## Okablowanie

![Schemat: dioda RGB na D9/D10/D11 przez 3x 220 Ohm](../images/wiring/13-rgb-and-dual-color-leds.jpg)

| Arduino Uno | `rgb-led-cc` / Moduł | Uwagi |
|-------------|----------------------|-------|
| `D9` (`~PWM`) | `220 Ω` → **`R`** | Kanał czerwony (`0–255`) |
| `D10` (`~PWM`) | `220 Ω` → **`G`** | Kanał zielony (`0–255`) |
| `D11` (`~PWM`) | `220 Ω` → **`B`** | Kanał niebieski (`0–255`) |
| `GND` | **Najdłuższa nóżka / `−`** | Wspólna katoda (`5V` przy Wspólnej Anodzie!) |

## Schemat ideowy

![Schemat ideowy — Lekcja 13 — Diody RGB, dwukolorowe i dioda samo-migająca](../images/schematics/pl/13-rgb-and-dual-color-leds.png)

## Minimalny szkic (paleta kolorów PWM)

```cpp
// Lesson 13 - RGB LED PWM color mixing on D9 (R), D10 (G), D11 (B)
constexpr uint8_t PIN_R = 9;
constexpr uint8_t PIN_G = 10;
constexpr uint8_t PIN_B = 11;

// Set true ONLY if your PCB module is Common Anode (common pin tied to 5V)
constexpr bool COMMON_ANODE = false;

void setColor(uint8_t r, uint8_t g, uint8_t b) {
  if (COMMON_ANODE) { r = 255 - r; g = 255 - g; b = 255 - b; }
  analogWrite(PIN_R, r);
  analogWrite(PIN_G, g);
  analogWrite(PIN_B, b);
}

void setup() {
  pinMode(PIN_R, OUTPUT);
  pinMode(PIN_G, OUTPUT);
  pinMode(PIN_B, OUTPUT);
}

void loop() {
  setColor(255,   0,   0); delay(700); // Red
  setColor(  0, 255,   0); delay(700); // Green
  setColor(  0,   0, 255); delay(700); // Blue
  setColor(255, 200,   0); delay(700); // Yellow
  setColor(  0, 255, 255); delay(700); // Cyan
  setColor(255,   0, 255); delay(700); // Magenta
  setColor(255, 255, 255); delay(700); // White
  setColor(  0,   0,   0); delay(400); // Off
}
```

## Częste błędy

- Pominięcie rezystorów przy gołej `rgb-led-cc` (albo przy module KY-016 bez rezystorów SMD!) — zawsze obejrzyj płytkę przed podłączeniem.
- Odwrócone kolory (np. Cyjan zamiast Czerwonego) → moduł ze wspólną anodą; podepnij wspólny pin do `5V` i ustaw `COMMON_ANODE = true`.
- Próba sterowania PWM dla `led-blink-auto` → wymaga tylko stałego `5V`/`GND` (ew. zwykłego włącz/wyłącz `HIGH`/`LOW`).

## Weryfikacja

1. Dioda płynnie przechodzi: Czerwony → Zielony → Niebieski → Żółty → Cyjan → Magenta → Biały → Zgaszona.
2. Dla `led-dual-3mm-cc` / `led-dual-color` podepnij samo `D9` i `D10` — zobaczysz Czerwony → Zielony → Żółty!

## Dalej

1. [14 — Buzzery aktywne i pasywne](14-buzzers-active-and-passive.md) — dodanie dźwięku do sygnalizacji.

---

### Zobacz też

Opcjonalnie: [projects/02-rgb-led](../../../projects/02-rgb-led/).

---

**Dostępne też:** [English](../en/13-rgb-and-dual-color-leds.md)
