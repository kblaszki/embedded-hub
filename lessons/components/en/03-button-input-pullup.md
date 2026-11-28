# Lesson 03 — Button input with INPUT_PULLUP

| Field | Value |
|-------|-------|
| **Stage** | Inputs |
| **Status** | Ready |
| **Parts focus** | `pushbutton-tactile`, `key-switch`, `INPUT_PULLUP`, digital input → LED output |

## Goal

Wire a tactile button to ground, read it with the Uno’s internal pull-up, and drive an LED from the button state. Learn why active-LOW is common and what “bouncing” means.

## Success criteria

- [ ] You can wire a button between a digital pin and GND and enable `INPUT_PULLUP`.
- [ ] You can explain why an unpressed pin reads HIGH and a pressed pin reads LOW.
- [ ] You can turn an LED on while the button is held (or toggle — your choice) using `digitalRead` / `digitalWrite`.
- [ ] You can describe contact bounce in one sentence and use a simple delay-based debounce or note why a later lesson will do better.

## Parts

| Qty | Name | `parts.yaml` id |
|-----|------|-----------------|
| 1 | Arduino Uno R3 | `arduino-uno-r3` |
| 1 | USB cable | `usb-cable-uno` |
| 1 | Breadboard | `breadboard` |
| 1 | Tactile pushbutton | `pushbutton-tactile` |
| 1 | 5 mm LED | `led-5mm` (or color variant) |
| 1 | 220 Ω resistor | `resistor-220` |
| several | Jumper wires | `jumper-wires` |

Optional: `button-cap-yellow` for comfort.

## Prerequisites

- [01 — Breadboard, LED, resistor](01-breadboard-led-resistor.md)
- [02 — Digital output blink](02-digital-output-blink.md)

## Concepts

### INPUT_PULLUP (active-LOW)

- `pinMode(pin, INPUT_PULLUP)` connects an internal resistor from the pin to VCC.
- **Unpressed:** pin floats up to HIGH.
- **Pressed** (pin shorted to GND): pin reads LOW.
- You do **not** need an external 10 kΩ pull-up for this lesson (keep `resistor-10k` for other circuits).

Avoid `INPUT` with a floating pin — readings become random noise.

### Debounce

Mechanical contacts chatter for a few milliseconds when pressed/released. A single press can look like many edges. For this lesson, a short `delay` after detecting a change is enough to learn the idea. Proper non-blocking debounce belongs in a later Inputs lesson.

## Wiring

![Tactile Button & Key Switch with INPUT_PULLUP Schematic](../images/03-button-input-pullup.svg)

| MCU | Part | Notes |
|-----|------|-------|
| D2 | One side of button | Sense pin |
| Other side of button | GND | Completes path when pressed |
| D8 | → 220 Ω → LED anode | Output indicator |
| LED cathode | GND | |

Tactile buttons often span the breadboard trench; confirm continuity with a meter or by watching Serial if unsure.

## Minimal sketch

```cpp
// Lesson 03 — button (INPUT_PULLUP) lights LED while pressed.

constexpr uint8_t BTN_PIN = 2;
constexpr uint8_t LED_PIN = 8;

void setup() {
  pinMode(BTN_PIN, INPUT_PULLUP);
  pinMode(LED_PIN, OUTPUT);
  digitalWrite(LED_PIN, LOW);
}

void loop() {
  // Pressed → LOW with INPUT_PULLUP
  const bool pressed = digitalRead(BTN_PIN) == LOW;
  digitalWrite(LED_PIN, pressed ? HIGH : LOW);

  // Crude debounce / noise settling when you later add edge detection:
  // delay(20);
}
```

**Toggle challenge (optional):** on each press edge, flip the LED; insert `delay(50)` after the edge to ignore bounce.

## Common mistakes

- Expecting HIGH when pressed — with pull-up it is the opposite (active-LOW).
- Wiring the button to 5 V instead of GND while using `INPUT_PULLUP` — risk of short if the pin is ever set to OUTPUT HIGH; stick to pin→GND.
- Floating input (`INPUT` without pull-up) — LED flickers with no touch.
- Bridging wrong button legs (always-closed or always-open) — rotate the button 90° on the breadboard.

## Verify

1. Unpressed: LED off; optional `Serial.println(digitalRead(BTN_PIN))` shows `1`.
2. Hold button: LED on; Serial shows `0`.
3. Rapid taps: if you implemented toggle, you may see double-flips — that is bounce; note it for a future lesson.

## Next

1. Analog input with `potentiometer` (`analogRead`) — dim LED with PWM.
2. Digital sensors that also use pull-ups (tilt, reed, many modules’ DO pins).
3. Combine button + display or mode select on a robot (Integration).

---

### Combo ideas

| Part id | Idea |
|---------|------|
| `potentiometer` | Hold button to “arm”, pot sets threshold |
| `buzzer-active` | Beep while pressed |
| `rgb-led-cc` | Button cycles colors (needs PWM lesson first) |

### Capstone hooks

Mode buttons, limit switches, and bumper inputs on robots all start as reliable digital reads with pull-ups and debounce.

### See also

Optional: [projects/01-led-buttons](../../../projects/01-led-buttons/) — richer button demos in the project tree.

---

**Also available in:** [Polski](../pl/03-button-input-pullup.md)
