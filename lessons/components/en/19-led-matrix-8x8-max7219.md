# Lesson 19 — 8×8 LED Dot Matrix Module (MAX7219)

| Field | Value |
|-------|-------|
| **Stage** | Displays |
| **Status** | Ready |
| **Parts focus** | `led-matrix-8x8` |

## Component visual preview

| <img src="../../../inventory/images/led-matrix-8x8.jpg" width="110" alt="led-matrix-8x8" /> |
|:---:|
| `led-matrix-8x8` |

## Goal

Control all 64 LEDs in your `led-matrix-8x8` module using only **3 Arduino Uno pins** (`DIN`, `CS`, `CLK`), understand why you must always wire the `IN` side (never `OUT`), keep USB power safe via brightness limits (`setIntensity`), and draw animated icons (heart, smiley) on Arduino Uno.

## Success criteria

- [ ] You connect Arduino to the **`DIN` (input)** header of the MAX7219 board — never the `DOUT` daisy-chain output side!
- [ ] You know how to keep USB current safe (`setIntensity(0, 3)` — full brightness across 64 LEDs pulls ~320 mA per panel!).
- [ ] Your 8×8 grid cleanly animates a pulsing heart and smiley face via `LedControl`.

## Parts

| Preview | Qty | Name | `parts.yaml` id |
|---------|-------|--------|-------------------|
| <img src="../../../inventory/images/arduino-uno-r3.jpg" width="48" alt="arduino-uno-r3" /> | 1 | Arduino Uno R3 | `arduino-uno-r3` |
| <img src="../../../inventory/images/led-matrix-8x8.jpg" width="48" alt="led-matrix-8x8" /> | 1 | 8×8 LED matrix module (MAX7219 SPI driver) | `led-matrix-8x8` |
| <img src="../../../inventory/images/jumper-wires.jpg" width="48" alt="jumper-wires" /> | 5 | Jumper wires (male-to-female) | `jumper-wires` |

## Prerequisites

- [16 — 74HC595 shift register](16-74hc595-shift-register.md)

## Concepts

### How the MAX7219 driver works
Without a driver, 64 LEDs would require 16 Arduino pins, 8 resistors, and constant manual multiplexing. The **MAX7219** IC hidden beneath your red LED block handles:
- **800 Hz constant-current multiplexing** (flicker-free, zero external LED resistors needed!).
- **16-step digital brightness** (`0` dimmest → `15` brightest; keep at `2–5` on USB power!).
- **3-wire SPI-like interface (`DIN`, `CS`/`LOAD`, `CLK`):** shift 16-bit commands (`[register, data]`) in; latch on `CS HIGH`.
- **Daisy-chaining:** connect `DOUT → next DIN` and share `CLK`/`CS`/`5V`/`GND` to build a 32×8 scrolling banner with the same 3 Uno pins! *(Use external 5 V if chaining 4+ panels.)*
- **Note if you have a bare 16-pin 8×8 grid (no MAX7219 PCB underneath):** bare matrices require 16 pins + 8× 220 Ω resistors (or two `74hc595` chips). Most Kit 01 `led-matrix-8x8` modules include the green/blue MAX7219 PCB.

## Wiring

![8x8 MAX7219 LED Matrix 3-Wire SPI Wiring Schematic](../images/wiring/19-led-matrix-8x8-max7219.svg)

| Arduino Uno | `led-matrix-8x8` (**INPUT side!**) | Notes |
|-------------|------------------------------------|-------|
| `5V` | `VCC` | Keep `setIntensity` ≤ 4 on USB (~100 mA) |
| `GND` | `GND` | Shared ground |
| `D11` (MOSI) | **`DIN`** | Serial data input (**NOT `DOUT`!**) |
| `D10` (SS) | **`CS`** (or `LOAD`) | Chip Select / Latch |
| `D13` (SCK) | **`CLK`** | Serial clock |

## Electrical schematic

![Electrical schematic — Lesson 19 — 8×8 LED Dot Matrix Module (MAX7219)](../images/schematics/19-led-matrix-8x8-max7219.png)

## Minimal sketch (animated heart & smiley face)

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

## Common mistakes

- **Wiring Arduino to `DOUT` instead of `DIN`:** display stays blank or shows random frozen dots.
- **Forgetting `lc.shutdown(0, false)`:** MAX7219 powers up in shutdown mode by default!
- **All 64 LEDs stuck solid ON:** usually a loose `CS` or `CLK` wire or swapped `DIN`/`CLK` pins. Power-cycle Uno after reseating wires.
- **Matrix plugged into socket upside-down** (on DIY kit PCBs): check dot/pin-1 alignment on the silkscreen before powering up.

## Verify

1. Matrix cleanly alternates between a crisp heart and a smiley face every 0.9 s.
2. No flicker, no random lit corners, and Uno stays cool on USB power.

## Next

1. [20 — LCD 1602 & OLED 128×32 on I2C](20-lcd1602-and-oled-i2c.md) — text and pixel graphics on a 2-wire bus!

---

**Also available in:** [Polski](../pl/19-led-matrix-8x8-max7219.md)
