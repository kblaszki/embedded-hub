# Lesson 13 — RGB LEDs, Dual-Color LEDs & Auto-Blinking LED

| Field | Value |
|-------|-------|
| **Stage** | Outputs |
| **Status** | Ready |
| **Parts focus** | `rgb-led-cc`, `rgb-led-module`, `rgb-led-smd`, `led-dual-3mm-cc`, `led-dual-color`, `led-blink-auto` |

## Component visual preview

| <img src="../../../inventory/images/rgb-led-cc.jpg" width="110" alt="rgb-led-cc" /> | <img src="../../../inventory/images/rgb-led-module.jpg" width="110" alt="rgb-led-module" /> | <img src="../../../inventory/images/rgb-led-smd.jpg" width="110" alt="rgb-led-smd" /> | <img src="../../../inventory/images/led-dual-3mm-cc.jpg" width="110" alt="led-dual-3mm-cc" /> | <img src="../../../inventory/images/led-dual-color.jpg" width="110" alt="led-dual-color" /> | <img src="../../../inventory/images/led-blink-auto.jpg" width="110" alt="led-blink-auto" /> |
|:---:|:---:|:---:|:---:|:---:|:---:|
| `rgb-led-cc` | `rgb-led-module` | `rgb-led-smd` | `led-dual-3mm-cc` | `led-dual-color` | `led-blink-auto` |

## Goal

Understand all six multi-color and special LED parts in your inventory — discrete common-cathode RGB, PCB RGB/SMD breakouts, dual-color LEDs, and the self-flashing LED — and mix smooth rainbow colors from Arduino Uno using three PWM pins (`D9`, `D10`, `D11`).

## Success criteria

- [ ] You know why discrete `rgb-led-cc` requires **three separate 220 Ω resistors** (one per R, G, B leg), never a single shared resistor on the common pin.
- [ ] You can verify Common Cathode (`-` → `GND`, `255` = bright) vs Common Anode (`+` → `5V`, `0` = bright) on PCB modules.
- [ ] You can fade smoothly through Red → Green → Blue → Yellow → Cyan → Magenta → White on `D9/D10/D11`.

## Parts

| Preview | Qty | Name | `parts.yaml` id |
|---------|-------|--------|-------------------|
| <img src="../../../inventory/images/arduino-uno-r3.jpg" width="48" alt="arduino-uno-r3" /> | 1 | Arduino Uno R3 | `arduino-uno-r3` |
| <img src="../../../inventory/images/rgb-led-cc.jpg" width="48" alt="rgb-led-cc" /> <img src="../../../inventory/images/rgb-led-module.jpg" width="48" alt="rgb-led-module" /> | 1 | RGB LED (discrete or PCB module) | `rgb-led-cc`, `rgb-led-module`, or `rgb-led-smd` |
| <img src="../../../inventory/images/resistor-220.jpg" width="48" alt="resistor-220" /> | 3 | 220 Ω resistors *(for bare LEDs / modules without SMD R)* | `resistor-220` |
| <img src="../../../inventory/images/led-dual-3mm-cc.jpg" width="48" alt="led-dual-3mm-cc" /> <img src="../../../inventory/images/led-dual-color.jpg" width="48" alt="led-dual-color" /> | 1 | (Reference) Dual-color / auto-blink modules | `led-dual-3mm-cc`, `led-dual-color`, `led-blink-auto` |
| <img src="../../../inventory/images/breadboard.jpg" width="48" alt="breadboard" /> <img src="../../../inventory/images/jumper-wires.jpg" width="48" alt="jumper-wires" /> | 1 | Breadboard + jumper wires | `breadboard`, `jumper-wires` |

## Prerequisites

- [05 — Potentiometer analog input](05-potentiometer-analog-input.md)

## Concepts

### Every LED variant in your inventory (all 5 V)

| `parts.yaml` id | Pins | Series resistors needed? | Notes |
|-----------------|------|--------------------------|-------|
| `rgb-led-cc` | 4 legs (`R`, `longest = GND`, `G`, `B`) | **YES — 3× 220 Ω!** | Common Cathode (`255` = full bright). |
| `rgb-led-module` | `−`, `R`, `G`, `B` (4-pin PCB, 5 mm dome) | Often NO *(check for 3 tiny SMD resistors on PCB; add 220 Ω if missing!)* | Verify `−` (CC) vs `+` (CA) silkscreen. |
| `rgb-led-smd` | `−`, `R`, `G`, `B` (5050 SMD LED on PCB) | Usually onboard *(check PCB!)* | Very bright wide-angle RGB. |
| `led-dual-3mm-cc` / `led-dual-color` | `−`, `R`, `G` (or `Y`) — 3 pins | Check PCB for SMD resistors (add 220 Ω if bare) | Mix Red + Green → Yellow/Amber! |
| `led-blink-auto` | 3-pin (`S`, `+`, `−`), uses only `+5V` and `GND` | Built-in | **Internal IC cycles colors automatically** when powered — no Arduino pin needed! |

- **Why 3 separate resistors instead of 1 on the common leg?** Red LEDs drop ~2.0 V while Blue/Green drop ~3.1 V. With a single shared resistor, turning Red ON clamps the voltage to ~2.0 V and **extinguishes** Blue and Green!

## Wiring

![RGB & Dual-Color LED PWM Mixing Schematic](../images/wiring/13-rgb-and-dual-color-leds.svg)

| Arduino Uno | `rgb-led-cc` / Module | Notes |
|-------------|-----------------------|-------|
| `D9` (`~PWM`) | `220 Ω` → **`R`** | Red channel (`0–255`) |
| `D10` (`~PWM`) | `220 Ω` → **`G`** | Green channel (`0–255`) |
| `D11` (`~PWM`) | `220 Ω` → **`B`** | Blue channel (`0–255`) |
| `GND` | **Longest leg / `−`** | Common cathode (`5V` if Common Anode!) |

## Electrical schematic

![Electrical schematic — Lesson 13 — RGB LEDs, Dual-Color LEDs & Auto-Blinking LED](../images/schematics/13-rgb-and-dual-color-leds.png)

## Minimal sketch (color palette + smooth fade)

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

## Common mistakes

- Forgetting resistors on bare `rgb-led-cc` (or on KY-016 modules that have **no** SMD resistors on the PCB!) → check the tiny black `151`/`221` chips on the board before skipping resistors.
- Getting inverted colors (e.g. Cyan when expecting Red) → module is Common Anode; tie common pin to `5V` and set `COMMON_ANODE = true`.
- Trying to PWM `led-blink-auto` → just power it from `5V`/`GND` (or toggle it with a digital pin `HIGH`/`LOW`).

## Verify

1. LED cycles cleanly: Red → Green → Blue → Yellow → Cyan → Magenta → White → Off.
2. For `led-dual-3mm-cc` / `led-dual-color`, connect just `D9` and `D10` and verify Red → Green → Yellow!

## Next

1. [14 — Active & passive buzzers](14-buzzers-active-and-passive.md) — add audio feedback alongside visual LEDs.

---

### See also

Optional: [projects/02-rgb-led](../../../projects/02-rgb-led/).

---

**Also available in:** [Polski](../pl/13-rgb-and-dual-color-leds.md)
