# Lesson 16 — 74HC595 8-Bit Shift Register (3 Pins → 8 Outputs)

| Field | Value |
|-------|-------|
| **Stage** | Outputs |
| **Status** | Ready |
| **Parts focus** | `74hc595` |

## Component visual preview

| <img src="../../../inventory/images/74hc595.jpg" width="110" alt="74hc595" /> |
|:---:|
| `74hc595` |

## Goal

Understand how the `74hc595` DIP-16 serial-in, parallel-out (SIPO) shift register turns **3 Arduino digital pins** (`DS`, `SHCP`, `STCP`) into **8 independent outputs** (or 16, 24, … by daisy-chaining!), wire all 16 DIP pins accurately without missing `SRCLR` or `OE`, and run a binary counter & Knight-Rider LED chaser on Arduino Uno.

## Success criteria

- [ ] You can locate Pin 1 on the DIP-16 package (notch at top → Pin 1 top-left, Pin 8 bottom-left, Pin 9 bottom-right, Pin 16 top-right).
- [ ] You remember the two mandatory control ties: **Pin 10 (`MR`/`SRCLR`) → `5V`** and **Pin 13 (`OE`) → `GND`**.
- [ ] Calling `shiftOut()` framed by `LATCH LOW` → `shiftOut` → `LATCH HIGH` lights all 8 LEDs smoothly with zero flicker.

## Parts

| Preview | Qty | Name | `parts.yaml` id |
|---------|-------|--------|-------------------|
| <img src="../../../inventory/images/arduino-uno-r3.jpg" width="48" alt="arduino-uno-r3" /> | 1 | Arduino Uno R3 | `arduino-uno-r3` |
| <img src="../../../inventory/images/74hc595.jpg" width="48" alt="74hc595" /> | 1 | 74HC595 8-bit shift register IC (DIP-16) | `74hc595` |
| <img src="../../../inventory/images/led-5mm-red.jpg" width="48" alt="led-5mm-red" /> <img src="../../../inventory/images/led-5mm-green.jpg" width="48" alt="led-5mm-green" /> | 8 | 5 mm LEDs *(mix of red/yellow/green/blue)* | `led-5mm-red`, `led-5mm-green`, `led-5mm-yellow`, `led-5mm-blue` |
| <img src="../../../inventory/images/resistor-220.jpg" width="48" alt="resistor-220" /> | 8 | 220 Ω resistors *(or 330 Ω to keep total IC current well under 70 mA)* | `resistor-220` |
| <img src="../../../inventory/images/breadboard.jpg" width="48" alt="breadboard" /> <img src="../../../inventory/images/jumper-wires.jpg" width="48" alt="jumper-wires" /> | 1 | Breadboard + jumper wires | `breadboard`, `jumper-wires` |

## Prerequisites

- [01 — Breadboard, LED & resistor](01-breadboard-led-resistor.md)

## Concepts

### How `74hc595` works (Shift + Latch)
The chip contains **two** 8-bit internal registers:
1. **Shift register (`DS` Pin 14 + `SHCP` Pin 11):** each rising pulse on `SHCP` shifts 1 new bit from `DS` in, pushing the older bits down the line (`Q0 → Q1 → … → Q7`).
2. **Storage/Latch register (`STCP` Pin 12):** when `STCP` goes `LOW → HIGH`, all 8 bits copy simultaneously to the output pins (`Q0–Q7`) so the LEDs never flicker during shifting!

### Complete DIP-16 Pinout (Notch at TOP)

| Pin | Name | Connect to | Pin | Name | Connect to |
|-----|------|------------|-----|------|------------|
| **1** | `Q1` | LED 1 (`+220 Ω`) | **16** | `VCC` | **`5V`** |
| **2** | `Q2` | LED 2 (`+220 Ω`) | **15** | `Q0` | LED 0 (`+220 Ω`) |
| **3** | `Q3` | LED 3 (`+220 Ω`) | **14** | `DS` (SER) | Uno **`D11`** (Data) |
| **4** | `Q4` | LED 4 (`+220 Ω`) | **13** | `OE` (active LOW) | **`GND`** (enable outputs!) |
| **5** | `Q5` | LED 5 (`+220 Ω`) | **12** | `STCP` (RCLK) | Uno **`D8`** (Latch) |
| **6** | `Q6` | LED 6 (`+220 Ω`) | **11** | `SHCP` (SRCLK) | Uno **`D12`** (Clock) |
| **7** | `Q7` | LED 7 (`+220 Ω`) | **10** | `MR` / `SRCLR` | **`5V`** (disable clear!) |
| **8** | `GND` | **`GND`** | **9** | `Q7'` (QH*) | Next chip `DS` (daisy-chain) |

- **Current budget:** max **70 mA total** through the entire 74HC595 `VCC`/`GND` pin (~8 mA per LED when all 8 are lit). Never drive relays or motors directly from `74hc595` outputs!

## Wiring

![74HC595 8-Bit Shift Register Wiring Schematic](../images/wiring/16-74hc595-shift-register.svg)

| Arduino Uno | `74hc595` Pin | Notes |
|-------------|---------------|-------|
| `D11` | Pin 14 (`DS` / `SER`) | Serial Data input |
| `D12` | Pin 11 (`SHCP` / `SRCLK`) | Shift Clock |
| `D8` | Pin 12 (`STCP` / `RCLK`) | Latch Clock |
| `5V` | Pin 16 (`VCC`) **and** Pin 10 (`SRCLR`) | Power + keep shift register active |
| `GND` | Pin 8 (`GND`) **and** Pin 13 (`OE`) | Ground + enable outputs |
| *(Outputs)* | Pin 15 (`Q0`), Pins 1–7 (`Q1`–`Q7`) | Each → `220 Ω` → LED anode → `GND` |

## Electrical schematic

![Electrical schematic — Lesson 16 — 74HC595 8-Bit Shift Register (3 Pins → 8 Outputs)](../images/schematics/16-74hc595-shift-register.png)

## Minimal sketch (LED chaser + 8-bit binary counter)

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

## Common mistakes

- **Leaving Pin 10 (`SRCLR`) or Pin 13 (`OE`) floating:** outputs stay permanently dark or flicker randomly whenever your hand gets close!
- **Straddling the breadboard incorrectly:** the IC MUST straddle the center trench of the breadboard so opposite legs are not shorted together.
- **Forgetting Pin 15 is `Q0`:** beginners expect Pin 1 to be `Q0` — Pin 1 is actually `Q1`, and `Q0` is across the top-right on Pin 15!

## Verify

1. A single bright dot sweeps cleanly from `Q0` to `Q7` and back.
2. Then the 8 LEDs count cleanly in binary from `00000000` to `00011111`.

## Next

1. [17 — Laser diode & IR remote control](17-laser-and-ir-remote.md) — optical control and NEC IR decoding.

---

**Also available in:** [Polski](../pl/16-74hc595-shift-register.md)
