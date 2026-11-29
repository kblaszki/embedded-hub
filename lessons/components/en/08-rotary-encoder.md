# Lesson 08 — Incremental Rotary Encoder (CLK / DT / SW)

| Field | Value |
|-------|-------|
| **Stage** | Inputs |
| **Status** | Ready |
| **Parts focus** | `rotary-encoder` |

## Component visual preview

| <img src="../../../inventory/images/rotary-encoder.jpg" width="110" alt="rotary-encoder" /> |
|:---:|
| `rotary-encoder` |

## Goal

Understand how a quadrature rotary encoder (`rotary-encoder`, KY-040 class) detects infinite 360° rotation direction and step count using two 90°-shifted digital outputs (`CLK`, `DT`) plus a center push button (`SW`), and control an LED's brightness in discrete steps on Arduino Uno.

## Success criteria

- [ ] You can explain the difference between a potentiometer (limited angle, absolute analog voltage) and an incremental rotary encoder (infinite turns, digital relative steps).
- [ ] You can decode CW vs CCW rotation by comparing `DT` whenever `CLK` changes.
- [ ] Rotating the knob smoothly steps a PWM LED (`D9`) up/down between `0` and `255`, and clicking `SW` resets it to `0`.

## Parts

| Preview | Qty | Name | `parts.yaml` id |
|---------|-------|--------|-------------------|
| <img src="../../../inventory/images/arduino-uno-r3.jpg" width="48" alt="arduino-uno-r3" /> | 1 | Arduino Uno R3 | `arduino-uno-r3` |
| <img src="../../../inventory/images/rotary-encoder.jpg" width="48" alt="rotary-encoder" /> | 1 | Rotary encoder module | `rotary-encoder` |
| <img src="../../../inventory/images/led-5mm.jpg" width="48" alt="led-5mm" /> <img src="../../../inventory/images/resistor-220.jpg" width="48" alt="resistor-220" /> | 1 | 5 mm LED + 220 Ω resistor | `led-5mm`, `resistor-220` |
| <img src="../../../inventory/images/breadboard.jpg" width="48" alt="breadboard" /> <img src="../../../inventory/images/jumper-wires.jpg" width="48" alt="jumper-wires" /> | 1 | Breadboard + jumper wires | `breadboard`, `jumper-wires` |

## Prerequisites

- [03 — Button + INPUT_PULLUP](03-button-input-pullup.md)
- [05 — Potentiometer analog input](05-potentiometer-analog-input.md)

## Concepts

### How quadrature encoding works (`CLK` & `DT`)
- Inside `rotary-encoder`, two mechanical switches (`CLK` = Channel A, `DT` = Channel B) open and close **90° out of phase** as you click through detents (~20 steps per full turn).
- When **`CLK` falls (`HIGH → LOW`)**:
  - If `DT != CLK` → knob turned **clockwise (CW)** (`counter++`).
  - If `DT == CLK` → knob turned **counter-clockwise (CCW)** (`counter--`).
- **Supply:** 5 V (`+` and `GND`) — powers onboard 10 kΩ pull-up resistors on `CLK` and `DT` (sometimes `SW` lacks a pull-up, so always use `INPUT_PULLUP` on `SW`!).
- **Why use hardware interrupt `D2` (`INT0`)?** If your `loop()` prints to Serial or updates an LCD, polling `CLK` slowly misses fast twists; attaching an interrupt on `D2` catches every detent cleanly!

## Wiring

![Rotary Encoder CLK/DT/SW & PWM LED Schematic](../images/wiring/08-rotary-encoder.jpg)

| Arduino Uno | `rotary-encoder` / Part | Notes |
|-------------|-------------------------|-------|
| `5V` | `+` (VCC) | Feeds module pull-ups |
| `GND` | `GND` | Shared ground |
| `D2` (`INT0`) | `CLK` | Hardware interrupt pin |
| `D3` | `DT` | Direction sense pin |
| `D4` | `SW` | Push button (`INPUT_PULLUP`) |
| `D9` (`~PWM`) | `220 Ω` → LED anode (`+`) → `GND` | Brightness stepped `0..255` |

## Electrical schematic

![Electrical schematic — Lesson 08 — Incremental Rotary Encoder (CLK / DT / SW)](../images/schematics/08-rotary-encoder.png)

## Minimal sketch

```cpp
// Lesson 08 - Quadrature rotary encoder on D2/D3 + push reset on D4 -> PWM LED on D9
constexpr uint8_t PIN_CLK = 2; // INT0
constexpr uint8_t PIN_DT  = 3;
constexpr uint8_t PIN_SW  = 4;
constexpr uint8_t PIN_LED = 9;

volatile int brightness = 0;
volatile unsigned long lastStepUs = 0;

void onClockFall() {
  unsigned long now = micros();
  if (now - lastStepUs < 3000UL) return; // 3 ms contact debounce
  lastStepUs = now;

  // Compare DT to CLK on falling edge to determine direction
  if (digitalRead(PIN_DT) == HIGH) brightness += 15;
  else                             brightness -= 15;
  if (brightness < 0)   brightness = 0;
  if (brightness > 255) brightness = 255;
}

void setup() {
  Serial.begin(9600);
  pinMode(PIN_CLK, INPUT_PULLUP);
  pinMode(PIN_DT,  INPUT_PULLUP);
  pinMode(PIN_SW,  INPUT_PULLUP);
  pinMode(PIN_LED, OUTPUT);

  attachInterrupt(digitalPinToInterrupt(PIN_CLK), onClockFall, FALLING);
  Serial.println("Turn knob to dim LED; click knob to reset to 0.");
}

void loop() {
  if (digitalRead(PIN_SW) == LOW) {
    noInterrupts();
    brightness = 0;
    interrupts();
    delay(200); // Simple button debounce
  }

  noInterrupts();
  int val = brightness;
  interrupts();

  analogWrite(PIN_LED, val);
  static int lastPrinted = -1;
  if (val != lastPrinted) {
    Serial.print("Brightness PWM: ");
    Serial.println(val);
    lastPrinted = val;
  }
}
```

## Common mistakes

- Calling `Serial.print()` inside the `onClockFall()` interrupt → freezes the Arduino! Keep ISRs ultra-short and update only `volatile` variables.
- Skipping contact debounce (`3000UL` µs) → one click jumps by +30 or reverses direction.
- Expecting the encoder to remember position after power off (it is relative; save to EEPROM if needed).

## Verify

1. Turn clockwise → Serial increments by +15 per detent up to `255` and `D9` LED brightens.
2. Turn counter-clockwise → decrements smoothly to `0`.
3. Click the knob → instantly resets `Brightness PWM: 0` and turns the LED off.

## Next

1. [09 — 4×4 matrix keypad](09-keypad-4x4.md) — scan 16 keys with only 8 pins.
2. [20 — LCD 1602 & OLED I2C](20-lcd1602-and-oled-i2c.md) — build a scrollable menu controlled by this knob!

---

**Also available in:** [Polski](../pl/08-rotary-encoder.md)
