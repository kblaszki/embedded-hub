# Lekcja 16 — Rejestr przesuwny 74HC595 (3 piny → 8 wyjść)

| Pole | Wartość |
|------|---------|
| **Stage** | Outputs |
| **Etap (PL)** | Wyjścia |
| **Status** | Ready |
| **Parts focus** | `74hc595` |

## Podgląd komponentów

| <img src="../../../inventory/images/74hc595.jpg" width="110" alt="74hc595" /> |
|:---:|
| `74hc595` |

## Cel

Zrozumieć, jak układ scalony `74hc595` (DIP-16, wejście szeregowe → wyjście równoległe SIPO) zamienia **3 piny cyfrowe Arduino** (`DS`, `SHCP`, `STCP`) w **8 niezależnych wyjść** (a po połączeniu łańcuchowym nawet 16, 24…), poprawnie podłączyć wszystkie 16 nóżek wraz z obowiązkowymi `SRCLR` i `OE` oraz uruchomić animację „Knight Rider” i licznik binarny na Arduino Uno.

## Kryteria sukcesu

- [ ] Umiesz odnaleźć nóżkę 1 obudowy DIP-16 (wcięcie u góry → Pin 1 lewy górny, Pin 8 lewy dolny, Pin 9 prawy dolny, Pin 16 prawy górny).
- [ ] Pamiętasz o dwóch obowiązkowych połączeniach: **Pin 10 (`MR`/`SRCLR`) → `5V`** oraz **Pin 13 (`OE`) → `GND`**.
- [ ] Sekwencja `LATCH LOW` → `shiftOut()` → `LATCH HIGH` steruje wszystkimi 8 diodami bez żadnego migotania.

## Części

| Podgląd | Ilość | Nazwa | `parts.yaml` id |
|---------|---------|---------|-------------------|
| <img src="../../../inventory/images/arduino-uno-r3.jpg" width="48" alt="arduino-uno-r3" /> | 1 | Arduino Uno R3 | `arduino-uno-r3` |
| <img src="../../../inventory/images/74hc595.jpg" width="48" alt="74hc595" /> | 1 | Rejestr przesuwny 74HC595 (DIP-16) | `74hc595` |
| <img src="../../../inventory/images/led-5mm-red.jpg" width="48" alt="led-5mm-red" /> <img src="../../../inventory/images/led-5mm-green.jpg" width="48" alt="led-5mm-green" /> | 8 | Diody LED 5 mm *(mieszanka kolorów)* | `led-5mm-red`, `led-5mm-green`, `led-5mm-yellow`, `led-5mm-blue` |
| <img src="../../../inventory/images/resistor-220.jpg" width="48" alt="resistor-220" /> | 8 | Rezystory 220 Ω *(lub 330 Ω dla bezpiecznego prądu całkowitego <70 mA)* | `resistor-220` |
| <img src="../../../inventory/images/breadboard.jpg" width="48" alt="breadboard" /> <img src="../../../inventory/images/jumper-wires.jpg" width="48" alt="jumper-wires" /> | 1 | Płytka stykowa + przewody | `breadboard`, `jumper-wires` |

## Wymagania wstępne

- [01 — Płytka stykowa, LED i rezystor](01-breadboard-led-resistor.md)

## Pojęcia

### Jak działa `74hc595` (Przesuwanie + Zatrzask)
Wewnątrz układu są **dwa** 8-bitowe rejestry:
1. **Rejestr przesuwny (`DS` Pin 14 + `SHCP` Pin 11):** każde narastające zbocze na `SHCP` wsuwa 1 nowy bit z `DS`, przesuwając poprzednie w dół (`Q0 → Q1 → … → Q7`).
2. **Rejestr zatrzaskowy (`STCP` Pin 12):** gdy `STCP` przechodzi `LOW → HIGH`, wszystkie 8 bitów pojawia się **równocześnie** na wyjściach `Q0–Q7`, dzięki czemu diody nie migoczą podczas transmisji!

### Pełny pinout DIP-16 (wcięcie U GÓRY)

| Pin | Nazwa | Połączenie | Pin | Nazwa | Połączenie |
|-----|-------|------------|-----|-------|------------|
| **1** | `Q1` | LED 1 (`+220 Ω`) | **16** | `VCC` | **`5V`** |
| **2** | `Q2` | LED 2 (`+220 Ω`) | **15** | `Q0` | LED 0 (`+220 Ω`) |
| **3** | `Q3` | LED 3 (`+220 Ω`) | **14** | `DS` (SER) | Uno **`D11`** (Dane) |
| **4** | `Q4` | LED 4 (`+220 Ω`) | **13** | `OE` (active LOW) | **`GND`** (włącz wyjścia!) |
| **5** | `Q5` | LED 5 (`+220 Ω`) | **12** | `STCP` (RCLK) | Uno **`D8`** (Zatrzask) |
| **6** | `Q6` | LED 6 (`+220 Ω`) | **11** | `SHCP` (SRCLK) | Uno **`D12`** (Zegar) |
| **7** | `Q7` | LED 7 (`+220 Ω`) | **10** | `MR` / `SRCLR` | **`5V`** (nie kasuj!) |
| **8** | `GND` | **`GND`** | **9** | `Q7'` (QH*) | `DS` kolejnego układu |

- **Limit prądowy:** maksymalnie **70 mA łącznie** przez cały układ `74hc595` (~8 mA na diodę przy 8 włączonych). Nigdy nie napędzaj przekaźników ani silników prosto z `74hc595`!

## Okablowanie

![Schemat: rejestr przesuwny 74HC595 sterujący 8 diodami LED z 3 pinów Arduino](../images/wiring/16-74hc595-shift-register.jpg)

| Arduino Uno | Pin `74hc595` | Uwagi |
|-------------|---------------|-------|
| `D11` | Pin 14 (`DS` / `SER`) | Dane szeregowe |
| `D12` | Pin 11 (`SHCP` / `SRCLK`) | Zegar przesuwu |
| `D8` | Pin 12 (`STCP` / `RCLK`) | Zegar zatrzasku (Latch) |
| `5V` | Pin 16 (`VCC`) **oraz** Pin 10 (`SRCLR`) | Zasilanie + wyłączenie resetu |
| `GND` | Pin 8 (`GND`) **oraz** Pin 13 (`OE`) | Masa + włączenie wyjść |
| *(Wyjścia)* | Pin 15 (`Q0`), Piny 1–7 (`Q1`–`Q7`) | Każde → `220 Ω` → anoda LED → `GND` |

## Schemat ideowy

![Schemat ideowy — Lekcja 16 — Rejestr przesuwny 74HC595 (3 piny → 8 wyjść)](../images/schematics/pl/16-74hc595-shift-register.png)

## Minimalny szkic (wąż LED + licznik binarny 8-bit)

```cpp
// Lesson 16 - 74HC595 8-LED Knight Rider + binary counter
constexpr uint8_t DATA_PIN  = 11; // Pin 14 (DS)
constexpr uint8_t CLOCK_PIN = 12; // Pin 11 (SHCP)
constexpr uint8_t LATCH_PIN = 8;  // Pin 12 (STCP)

void writeByte(uint8_t value) {
  digitalWrite(LATCH_PIN, LOW);
  shiftOut(DATA_PIN, CLOCK_PIN, MSBFIRST, value);
  digitalWrite(LATCH_PIN, HIGH);
}

void setup() {
  pinMode(DATA_PIN, OUTPUT);
  pinMode(CLOCK_PIN, OUTPUT);
  pinMode(LATCH_PIN, OUTPUT);
  writeByte(0x00);
}

void loop() {
  // 1) Sweep one LED across Q0..Q7 and back
  for (uint8_t i = 0; i < 8; i++) { writeByte(1 << i); delay(90); }
  for (int8_t  i = 6; i > 0; i--) { writeByte(1 << i); delay(90); }

  // 2) Show 8-bit binary count 0..31
  for (uint8_t n = 0; n < 32; n++) { writeByte(n); delay(100); }
}
```

## Częste błędy

- **Zostawienie Pin 10 (`SRCLR`) lub Pin 13 (`OE`) w powietrzu:** wyjścia pozostają ciemne lub losowo migoczą, gdy zbliżysz dłoń!
- **Złe wpięcie w płytkę stykową:** układ scalony MUSI siedzieć okrakiem nad środkowym rowkiem płytki stykowej.
- **Pomylenie Pin 1 z `Q0`:** Pin 1 to **`Q1`**, a `Q0` znajduje się po prawej u góry na **Pin 15**!

## Weryfikacja

1. Pojedynczy punkt świetlny płynnie biega od `Q0` do `Q7` i z powrotem.
2. Następnie diody liczą binarnie od `00000000` do `00011111`.

## Dalej

1. [17 — Laser i zdalne sterowanie IR](17-laser-and-ir-remote.md) — optyka i dekodowanie pilota podczerwieni.

---

**Dostępne też:** [English](../en/16-74hc595-shift-register.md)
