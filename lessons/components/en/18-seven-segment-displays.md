# Lesson 18 — 7-Segment LED Displays (1-Digit & 4-Digit)

| Field | Value |
|-------|-------|
| **Stage** | Displays |
| **Status** | Ready |
| **Parts focus** | `7seg-1digit`, `7seg-common-cathode`, `7seg-4digit` |

## Component visual preview

| <img src="../../../inventory/images/7seg-1digit.jpg" width="110" alt="7seg-1digit" /> | <img src="../../../inventory/images/7seg-common-cathode.jpg" width="110" alt="7seg-common-cathode" /> | <img src="../../../inventory/images/7seg-4digit.jpg" width="110" alt="7seg-4digit" /> |
|:---:|:---:|:---:|
| `7seg-1digit` | `7seg-common-cathode` | `7seg-4digit` |

## Goal

Master how 7-segment LED displays (`a`–`g` + `DP`) work electrically, understand why **every segment** needs its own 220 Ω resistor (never just one on the common pin!), learn how 4-digit displays use fast **time-division multiplexing** (or a 2-wire TM1637 backpack), and build a `0–9` counter on Arduino Uno.

## Success criteria

- [ ] You can identify segments `a` through `g` plus `DP` and locate the two Common Cathode pins (middle pins `3` and `8` on standard 10-pin 1-digit blocks).
- [ ] You put a **220 Ω resistor on every segment line (`a`–`g`, `DP`)** so `1` and `8` have identical brightness.
- [ ] Your 1-digit display counts cleanly from `0` to `9` (and you know how to drive `7seg-4digit` via multiplexing or TM1637).

## Parts

| Preview | Qty | Name | `parts.yaml` id |
|---------|-------|--------|-------------------|
| <img src="../../../inventory/images/arduino-uno-r3.jpg" width="48" alt="arduino-uno-r3" /> | 1 | Arduino Uno R3 | `arduino-uno-r3` |
| <img src="../../../inventory/images/7seg-1digit.jpg" width="48" alt="7seg-1digit" /> <img src="../../../inventory/images/7seg-common-cathode.jpg" width="48" alt="7seg-common-cathode" /> | 1 | 1-digit 7-segment display (common cathode) | `7seg-1digit` or `7seg-common-cathode` |
| <img src="../../../inventory/images/resistor-220.jpg" width="48" alt="resistor-220" /> | 8 | 220 Ω resistors *(1 per segment `a..g` + `DP`)* | `resistor-220` |
| <img src="../../../inventory/images/7seg-4digit.jpg" width="48" alt="7seg-4digit" /> | 1 | *(Reference)* 4-digit 7-segment display | `7seg-4digit` |
| <img src="../../../inventory/images/breadboard.jpg" width="48" alt="breadboard" /> <img src="../../../inventory/images/jumper-wires.jpg" width="48" alt="jumper-wires" /> | 1 | Breadboard + jumper wires | `breadboard`, `jumper-wires` |

## Prerequisites

- [01 — Breadboard, LED & resistor](01-breadboard-led-resistor.md)

## Concepts

### Standard 10-pin 1-digit layout (5 pins top, 5 pins bottom)
Look at the display right-side up (decimal point `DP` at bottom-right):
- **Top row (left → right):** `g`, `f`, **`COM` (Pin 8)**, `a`, `b`
- **Bottom row (left → right):** `e`, `d`, **`COM` (Pin 3)**, `c`, `DP`
- **Common Cathode (`7seg-common-cathode`):** tie `COM` to `GND`; `HIGH` on a segment lights it. *(If your unit is Common Anode, tie `COM` to `5V` and `LOW` lights a segment.)*

### How `7seg-4digit` works (check pin count first!)
1. **Bare 12-pin module (`8 segments + 4 digit selects DIG1..DIG4`):** all 4 digits share the same `a–g, DP` pins! Arduino switches on only **one digit at a time** for ~2 ms (`D10–D13`) and cycles so fast (~125 Hz) that human eyes see all 4 digits continuously lit (*persistence of vision*). Use the **SevSeg** library!
2. **4-pin module (`VCC`, `GND`, `CLK`, `DIO`):** has a built-in **TM1637** driver IC — needs **zero resistors** and only 2 Arduino pins (use the **TM1637Display** library).

## Wiring

![1-Digit & 4-Digit 7-Segment Display Wiring Schematic](../images/wiring/18-seven-segment-displays.svg)

| Arduino Uno | 220 Ω Resistor → Segment | Standard 10-pin # |
|-------------|--------------------------|-------------------|
| `D2` | `220 Ω` → **`a`** (top) | Pin 7 |
| `D3` | `220 Ω` → **`b`** (top-right) | Pin 6 |
| `D4` | `220 Ω` → **`c`** (bottom-right) | Pin 4 |
| `D5` | `220 Ω` → **`d`** (bottom) | Pin 2 |
| `D6` | `220 Ω` → **`e`** (bottom-left) | Pin 1 |
| `D7` | `220 Ω` → **`f`** (top-left) | Pin 9 |
| `D8` | `220 Ω` → **`g`** (middle) | Pin 10 |
| `D9` | `220 Ω` → **`DP`** (dot) | Pin 5 |
| `GND` | **`COM`** (Common Cathode) | Pin 3 & Pin 8 |

## Electrical schematic

![Electrical schematic — Lesson 18 — 7-Segment LED Displays (1-Digit & 4-Digit)](../images/schematics/18-seven-segment-displays.png)

## Minimal sketch (`0`–`9` counter on 1-digit display)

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

## Common mistakes

- **Using only ONE 220 Ω resistor on `COM`:** `1` (2 segments) looks super bright while `8` (7 segments) looks dim and uneven! Always put a resistor on **each segment**.
- **Display stays completely dark:** check if it is Common Anode instead of Common Cathode (test by touching `COM` to `5V` and one resistor to `GND`).
- **Running out of Uno pins:** drive a 1-digit display through `74hc595` (Lesson 16) using only **3 pins** instead of 8!

## Verify

1. Digits `0, 1, 2, 3, 4, 5, 6, 7, 8, 9` display crisp and evenly lit every 0.6 s.
2. Decimal point (`DP`) toggles on every even digit.

## Next

1. [19 — 8×8 LED matrix with MAX7219](19-led-matrix-8x8-max7219.md) — 64 LEDs controlled by just 3 pins!

---

**Also available in:** [Polski](../pl/18-seven-segment-displays.md)
