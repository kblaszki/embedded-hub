# Lesson 02 — Digital output blink

| Field | Value |
|-------|-------|
| **Stage** | Fundamentals |
| **Status** | Ready |
| **Parts focus** | `arduino-uno-r3`, GPIO digital output, external LED + `resistor-220` |

## Component visual preview

| <img src="../../../inventory/images/arduino-uno-r3.jpg" width="110" alt="arduino-uno-r3" /> | <img src="../../../inventory/images/resistor-220.jpg" width="110" alt="resistor-220" /> |
|:---:|:---:|
| `arduino-uno-r3` | `resistor-220` |

## Goal

Upload a sketch that toggles a digital pin HIGH/LOW so an LED blinks. Understand `setup` / `loop`, `pinMode`, `digitalWrite`, and blocking `delay` — first on the onboard LED, then on your breadboard LED.

## Success criteria

- [ ] You can upload a sketch from the Arduino IDE (or CLI) to the Uno and see `LED_BUILTIN` blink.
- [ ] You can change the on/off times in code and explain what `delay` does (blocks the MCU).
- [ ] You can move the blink to an external LED on a chosen pin (e.g. D8) with a series resistor, using the breadboard skills from lesson 01.

## Parts

| Preview | Qty | Name | `parts.yaml` id |
|---------|-------|--------|-------------------|
| <img src="../../../inventory/images/arduino-uno-r3.jpg" width="48" alt="arduino-uno-r3" /> | 1 | Arduino Uno R3 | `arduino-uno-r3` |
| <img src="../../../inventory/images/usb-cable-uno.jpg" width="48" alt="usb-cable-uno" /> | 1 | USB cable | `usb-cable-uno` |
| <img src="../../../inventory/images/breadboard.jpg" width="48" alt="breadboard" /> | 1 | Breadboard | `breadboard` |
| <img src="../../../inventory/images/led-5mm.jpg" width="48" alt="led-5mm" /> | 1 | 5 mm LED | `led-5mm` (or color variant) |
| <img src="../../../inventory/images/resistor-220.jpg" width="48" alt="resistor-220" /> | 1 | 220 Ω resistor | `resistor-220` |
| <img src="../../../inventory/images/jumper-wires.jpg" width="48" alt="jumper-wires" /> | several | Jumper wires | `jumper-wires` |

## Prerequisites

- [01 — Breadboard, LED, resistor](01-breadboard-led-resistor.md)

## Concepts

- **`setup()`** runs once after reset/power-up. Put pin configuration here.
- **`loop()`** runs forever. Put the blink pattern here.
- **`pinMode(pin, OUTPUT)`** — the pin drives HIGH (~5 V on Uno) or LOW (~0 V).
- **`digitalWrite(pin, HIGH|LOW)`** — set the level.
- **`LED_BUILTIN`** — on classic Uno this is pin **13** (onboard LED).
- **`delay(ms)`** — waits and does nothing else. Fine for first blinks; later lessons replace it with non-blocking timing (`millis`) when you need to listen to sensors while blinking.

## Wiring

![Digital Output Blink Schematic (D8 -> 220 Ohm -> LED)](../images/wiring/02-digital-output-blink.svg)

### Part A — onboard only

No breadboard required. Upload and watch the LED next to pin 13.

### Part B — external LED

| MCU | Part | Notes |
|-----|------|-------|
| D8 (example) | → 220 Ω → LED anode | Pick any digital pin; change the constant in code |
| LED cathode | GND | Shared ground with Uno |
| Uno GND | Breadboard `-` rail | Optional rail tidy-up |

Do **not** drive the LED from `5V` in this lesson — the GPIO must be the source so the sketch controls on/off.

## Electrical schematic

![Electrical schematic — Lesson 02 — Digital output blink](../images/schematics/02-digital-output-blink.png)

## Minimal sketch

```cpp
// Lesson 02 — blink LED_BUILTIN, then switch LED_PIN to 8 for the breadboard LED.

constexpr uint8_t LED_PIN = LED_BUILTIN;  // use 8 for external LED on D8
constexpr unsigned ON_MS = 500;
constexpr unsigned OFF_MS = 500;

void setup() {
  pinMode(LED_PIN, OUTPUT);
}

void loop() {
  digitalWrite(LED_PIN, HIGH);
  delay(ON_MS);
  digitalWrite(LED_PIN, LOW);
  delay(OFF_MS);
}
```

Change `ON_MS` / `OFF_MS`, re-upload, and confirm the period changes.

## Common mistakes

- Board/port wrong in the IDE — upload fails or the wrong board blinks.
- External LED still tied to `5V` instead of the GPIO — sketch has no effect.
- Missing series resistor on the external LED.
- Using a pin that is also busy (e.g. expecting pin 13 external wiring while only watching the onboard LED — both share the pin on Uno).

## Verify

1. Part A: onboard LED blinks at your chosen interval.
2. Part B: set `LED_PIN` to `8`, wire D8 → resistor → LED → GND, upload — breadboard LED blinks; onboard may stay off unless you still use pin 13.
3. Halve `ON_MS` — blink looks faster after re-upload.

## Next

1. [03 — Button + INPUT_PULLUP](03-button-input-pullup.md) — read a digital input and control the LED.
2. Later: PWM brightness (`analogWrite` on `~` pins).
3. Later: non-blocking blink with `millis` while reading sensors.

---

### Board variants

On **ESP32**, `LED_BUILTIN` may differ or be absent; pick an explicit GPIO and remember many pins are **3.3 V** logic. Keep this lesson on the Uno until the Wireless stage.

### Capstone hooks

Heartbeat / status LEDs on robots and stations almost always start as a digital blink, then grow into coded patterns (error vs OK).

### See also

Optional: [projects/00-blink](../../../projects/00-blink/) — same idea as a full repo project with docs.

---

**Also available in:** [Polski](../pl/02-digital-output-blink.md)
