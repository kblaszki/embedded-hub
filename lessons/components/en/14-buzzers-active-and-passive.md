# Lesson 14 — Active & Passive Buzzer Modules

| Field | Value |
|-------|-------|
| **Stage** | Outputs |
| **Status** | Ready |
| **Parts focus** | `buzzer-module`, `buzzer-active`, `buzzer-passive-small` |

## Component visual preview

| <img src="../../../inventory/images/buzzer-module.jpg" width="110" alt="buzzer-module" /> | <img src="../../../inventory/images/buzzer-active.jpg" width="110" alt="buzzer-active" /> | <img src="../../../inventory/images/buzzer-passive-small.jpg" width="110" alt="buzzer-passive-small" /> |
|:---:|:---:|:---:|
| `buzzer-module` | `buzzer-active` | `buzzer-passive-small` |

## Goal

Tell active buzzers (`buzzer-active`) apart from passive buzzers (`buzzer-passive-small`) in seconds, understand how DC triggering vs `tone()` square-wave synthesis works, and wire a button-triggered alert / musical scale circuit on Arduino Uno.

## Success criteria

- [ ] You can visually and electrically identify an **active** buzzer (built-in oscillator, single fixed beep on 5 V DC) vs a **passive** buzzer (needs a square wave from `tone()` to play any pitch).
- [ ] You know that `tone()` uses **Timer2** on Uno (disabling PWM on `D3` and `D11` while playing).
- [ ] Pressing a button on `D2` triggers a clean beep pattern (`buzzer-active`) or musical melody (`buzzer-passive-small`) on `D8`.

## Parts

| Preview | Qty | Name | `parts.yaml` id |
|---------|-------|--------|-------------------|
| <img src="../../../inventory/images/arduino-uno-r3.jpg" width="48" alt="arduino-uno-r3" /> | 1 | Arduino Uno R3 | `arduino-uno-r3` |
| <img src="../../../inventory/images/buzzer-active.jpg" width="48" alt="buzzer-active" /> <img src="../../../inventory/images/buzzer-passive-small.jpg" width="48" alt="buzzer-passive-small" /> | 1 | Active or passive buzzer module | `buzzer-active`, `buzzer-passive-small`, or `buzzer-module` |
| <img src="../../../inventory/images/pushbutton-tactile.jpg" width="48" alt="pushbutton-tactile" /> | 1 | Tactile pushbutton | `pushbutton-tactile` |
| <img src="../../../inventory/images/breadboard.jpg" width="48" alt="breadboard" /> <img src="../../../inventory/images/jumper-wires.jpg" width="48" alt="jumper-wires" /> | 1 | Breadboard + jumper wires | `breadboard`, `jumper-wires` |

## Prerequisites

- [03 — Button + INPUT_PULLUP](03-button-input-pullup.md)

## Concepts

### Active vs Passive Buzzer (5 V, ~15–30 mA)

| Feature | Active (`buzzer-active`) | Passive (`buzzer-passive-small`) |
|---------|--------------------------|----------------------------------|
| Bottom visual clue | Sealed black epoxy back + often white sticker on top | Exposed green PCB visible on bottom |
| Test with 5 V DC | Beeps continuously at ~2.3 kHz | Single tiny *click*, then silent |
| Arduino control | `digitalWrite(pin, HIGH)` *(or `LOW` on active-LOW 3-pin boards!)* | `tone(pin, freqHz, durationMs)` + `noTone(pin)` |
| Musical melodies? | No (fixed frequency only) | **Yes** — plays any frequency (~100 Hz – 5 kHz) |

- **3-pin module check (`VCC`, `I/O`, `GND`):** some Kit 01 `buzzer-module` boards use a PNP transistor on the PCB, making them **active-LOW** (beep when `I/O == LOW`!). Keep that in mind if it buzzes non-stop at idle.

## Wiring

![Active & Passive Buzzer with Button Trigger Schematic](../images/wiring/14-buzzers-active-and-passive.jpg)

| Arduino Uno | Buzzer / Button | Notes |
|-------------|-----------------|-------|
| `D8` | Buzzer `S` / `I/O` / `+` | Signal pin (~20 mA) |
| `5V` *(3-pin boards only)* | Buzzer `VCC` | Skip on 2-pin bare buzzers |
| `GND` | Buzzer `GND` (`−`) | Shared ground |
| `D2` (`INPUT_PULLUP`) | `pushbutton-tactile` → `GND` | Triggers beep / melody |

## Electrical schematic

![Electrical schematic — Lesson 14 — Active & Passive Buzzer Modules](../images/schematics/14-buzzers-active-and-passive.png)

## Minimal sketch (supports BOTH active and passive buzzers)

```cpp
// Lesson 14 - Button on D2 plays alert (active) or melody (passive) on D8
constexpr uint8_t BTN_PIN = 2;
constexpr uint8_t BUZ_PIN = 8;

// Set false for buzzer-active (DC HIGH); true for buzzer-passive-small (tone())
constexpr bool IS_PASSIVE = true;

const int MELODY[] = { 262, 294, 330, 392, 523 }; // C4, D4, E4, G4, C5

void setup() {
  pinMode(BTN_PIN, INPUT_PULLUP);
  pinMode(BUZ_PIN, OUTPUT);
  digitalWrite(BUZ_PIN, LOW);
}

void loop() {
  if (digitalRead(BTN_PIN) == LOW) {
    if (IS_PASSIVE) {
      for (int i = 0; i < 5; i++) {
        tone(BUZ_PIN, MELODY[i], 140);
        delay(170);
      }
      noTone(BUZ_PIN);
    } else {
      // Short triple alert beep for active buzzer
      for (int i = 0; i < 3; i++) {
        digitalWrite(BUZ_PIN, HIGH); delay(100);
        digitalWrite(BUZ_PIN, LOW);  delay(100);
      }
    }
    delay(250); // Debounce
  }
}
```

## Common mistakes

- Sending `digitalWrite(HIGH)` to `buzzer-passive-small` → only makes a faint click! Switch `IS_PASSIVE = true` to use `tone()`.
- Calling `tone()` on `buzzer-active` → harsh raspy buzzing instead of clean notes.
- Using `tone()` while expecting PWM on `D3` or `D11` (both share Timer2 on Uno!).

## Verify

1. Press the `D2` button → passive buzzer plays an ascending 5-note melody; active buzzer plays 3 crisp beeps.
2. Release button → completely silent (if an active 3-pin board stays continuously ON at idle, invert `HIGH`/`LOW` because it is active-LOW!).

## Next

1. [15 — 1-Channel relay switching](15-relay-1ch-switching.md) — switching larger external loads.

---

### See also

Optional: [projects/03-buzzer](../../../projects/03-buzzer/).

---

**Also available in:** [Polski](../pl/14-buzzers-active-and-passive.md)
