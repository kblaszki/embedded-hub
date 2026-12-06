# Lesson 15 — 1-Channel Opto-Isolated Relay Module

| Field | Value |
|-------|-------|
| **Stage** | Outputs |
| **Status** | Ready |
| **Parts focus** | `relay-1ch` |

## Component visual preview

| <img src="../../../inventory/images/relay-1ch.jpg" width="110" alt="relay-1ch" /> |
|:---:|
| `relay-1ch` |

## Goal

Understand how an electromagnetic relay (`relay-1ch`) uses a 5 V coil and optocoupler to switch a completely isolated circuit (`COM`, `NO`, `NC`), master active-LOW startup safety so it never chatters on boot, and toggle a safe 5 V LED circuit via a pushbutton on Arduino Uno.

## Success criteria

- [ ] You can explain all 6 connections on `relay-1ch`: control side (`VCC`, `GND`, `IN`) and isolated switch contacts (`COM`, `NO`, `NC`).
- [ ] You understand **active-LOW** relay triggering (`LOW` = coil energized, `HIGH` = off) and how to prevent a boot glitch by writing `HIGH` before `pinMode(OUTPUT)`.
- [ ] Pressing a button on `D2` produces a crisp mechanical *click* and toggles an isolated 5 V LED wired through `COM`–`NO`.

## Parts

| Preview | Qty | Name | `parts.yaml` id |
|---------|-------|--------|-------------------|
| <img src="../../../inventory/images/arduino-uno-r3.jpg" width="48" alt="arduino-uno-r3" /> | 1 | Arduino Uno R3 | `arduino-uno-r3` |
| <img src="../../../inventory/images/relay-1ch.jpg" width="48" alt="relay-1ch" /> | 1 | Relay module (1 channel, low-level trigger) | `relay-1ch` |
| <img src="../../../inventory/images/pushbutton-tactile.jpg" width="48" alt="pushbutton-tactile" /> | 1 | Tactile pushbutton | `pushbutton-tactile` |
| <img src="../../../inventory/images/led-5mm.jpg" width="48" alt="led-5mm" /> <img src="../../../inventory/images/resistor-220.jpg" width="48" alt="resistor-220" /> | 1 | 5 mm LED + 220 Ω resistor *(safe low-voltage demo load)* | `led-5mm`, `resistor-220` |
| <img src="../../../inventory/images/breadboard.jpg" width="48" alt="breadboard" /> <img src="../../../inventory/images/jumper-wires.jpg" width="48" alt="jumper-wires" /> | 1 | Breadboard + jumper wires | `breadboard`, `jumper-wires` |

## Prerequisites

- [03 — Button + INPUT_PULLUP](03-button-input-pullup.md)
- [06 — Transistors & DC motors](06-transistors-and-dc-motors.md)

## Concepts

### How a 1-channel relay works
Inside the blue plastic cube is an **electromagnet coil (5 V, ~70–90 mA)** that physically pulls a mechanical metal switch arm:
- **Control side (3 pins):** `VCC` (5 V), `GND`, and `IN` (low-level trigger via onboard optocoupler + transistor + flyback diode).
- **Switched contact side (3 screw terminals — electrically isolated from Arduino!):**
  - **`COM` (Common):** the moving center contact.
  - **`NO` (Normally Open):** disconnected from `COM` when OFF; **connects to `COM` when relay turns ON** (most common!).
  - **`NC` (Normally Closed):** connected to `COM` when OFF; **opens when relay turns ON**.
- **Active-LOW boot trick:** because `IN == LOW` energizes the coil, always call `digitalWrite(RELAY_PIN, HIGH);` **before** `pinMode(RELAY_PIN, OUTPUT);` in `setup()` so the relay stays OFF during boot!
- **No PWM!** Relays are mechanical switches (~10 ms switching time, ~100,000-cycle lifespan) — **never** call `analogWrite()` on a relay pin!

## Wiring

![1-Channel Opto-Isolated Relay Switching Safe 5 V LED Load](../images/wiring/15-relay-1ch-switching.svg)

| Node | Connect to | Notes |
|------|------------|-------|
| Uno `5V` | `relay-1ch` `VCC` | ~70 mA coil draw when energized (use external 5 V if powering 2+ relays) |
| Uno `GND` | `relay-1ch` `GND` | Shared control ground |
| Uno `D7` | `relay-1ch` `IN` | Active-LOW (`LOW` = ON, `HIGH` = OFF) |
| Uno `D2` (`INPUT_PULLUP`) | `pushbutton-tactile` → `GND` | Toggles relay state |
| Load `5V` *(safe low-V demo)* | `relay-1ch` **`COM`** | Isolated switch feed |
| `relay-1ch` **`NO`** | `220 Ω` → LED anode (`+`) → `GND` | Lights when relay clicks ON |

## Electrical schematic

![Electrical schematic — Lesson 15 — 1-Channel Opto-Isolated Relay Module](../images/schematics/15-relay-1ch-switching.png)

## Minimal sketch (button-toggled relay)

```cpp
// Lesson 15 - Button (D2) toggles active-LOW 1-channel relay (D7)
constexpr uint8_t BTN_PIN   = 2;
constexpr uint8_t RELAY_PIN = 7;

// Set true for standard low-level trigger relay-1ch boards
constexpr bool ACTIVE_LOW = true;
bool relayOn = false;

void applyRelay(bool on) {
  digitalWrite(RELAY_PIN, (on ^ ACTIVE_LOW) ? HIGH : LOW);
}

void setup() {
  Serial.begin(9600);
  // Pre-load OFF level BEFORE setting OUTPUT to avoid a boot click!
  applyRelay(false);
  pinMode(RELAY_PIN, OUTPUT);
  pinMode(BTN_PIN, INPUT_PULLUP);
  Serial.println("Press D2 button to toggle relay...");
}

void loop() {
  if (digitalRead(BTN_PIN) == LOW) {
    relayOn = !relayOn;
    applyRelay(relayOn);
    Serial.println(relayOn ? "Relay ON (COM-NO closed)" : "Relay OFF (COM-NO open)");
    delay(250); // Debounce + prevents rapid coil chatter
  }
}
```

## Common mistakes

- **Calling `analogWrite()` or toggling faster than ~1 Hz:** hammers the mechanical contacts and destroys the relay quickly.
- **Expecting voltage to come OUT of `NO`/`COM` by itself:** `COM`/`NO`/`NC` is just a dry switch — you must supply power to the load loop yourself!
- **Driving heavy motors/heaters from the Arduino `5V` pin through the relay:** always give heavy loads their own external power supply.

## Verify

1. At power-on: relay stays silent, `NO` LED stays OFF.
2. Press `D2` button: audible *CLICK*, onboard relay indicator LED lights, and the `NO` load LED turns ON.
3. Press again: audible *CLICK*, load LED turns OFF.

## Next

1. [16 — 74HC595 shift register](16-74hc595-shift-register.md) — expand 3 Uno pins into 8 outputs.

---

### Safety

**NEVER connect 230 V AC mains to an exposed hobby relay on a breadboard!** Stick strictly to safe extra-low-voltage DC loads (`5–12 V`) until enclosed in properly insulated, fused, certified hardware.

### See also

Optional: [projects/07-joystick-sound-relay](../../../projects/07-joystick-sound-relay/).

---

**Also available in:** [Polski](../pl/15-relay-1ch-switching.md)
