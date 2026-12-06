# Lesson 12 — Metal Touch, Optical Slot & IR Proximity/Line Sensors

| Field | Value |
|-------|-------|
| **Stage** | Inputs |
| **Status** | Ready |
| **Parts focus** | `touch-metal`, `optical-break`, `obstacle-ir`, `line-tracker-module` |

## Component visual preview

| <img src="../../../inventory/images/touch-metal.jpg" width="110" alt="touch-metal" /> | <img src="../../../inventory/images/optical-break.jpg" width="110" alt="optical-break" /> | <img src="../../../inventory/images/obstacle-ir.jpg" width="110" alt="obstacle-ir" /> | <img src="../../../inventory/images/line-tracker-module.jpg" width="110" alt="line-tracker-module" /> |
|:---:|:---:|:---:|:---:|
| `touch-metal` | `optical-break` | `obstacle-ir` | `line-tracker-module` |

## Goal

Master four LM393-comparator digital/analog sensor modules — capacitive metal touch (`touch-metal`), U-slot optical interrupter (`optical-break`), IR obstacle detector (`obstacle-ir`), and IR line tracker (`line-tracker-module`) — and build an event counter + indicator LED on Arduino Uno.

## Success criteria

- [ ] You understand how the **LM393 comparator + blue trim potentiometer** on these modules sets a clean digital switching threshold (`DO`).
- [ ] You can tune each module's trim pot while watching its onboard trigger LED.
- [ ] Triggering any of the four modules lights the `D8` LED and increments a debounced event counter in Serial Monitor.

## Parts

| Preview | Qty | Name | `parts.yaml` id |
|---------|-------|--------|-------------------|
| <img src="../../../inventory/images/arduino-uno-r3.jpg" width="48" alt="arduino-uno-r3" /> | 1 | Arduino Uno R3 | `arduino-uno-r3` |
| <img src="../../../inventory/images/touch-metal.jpg" width="48" alt="touch-metal" /> <img src="../../../inventory/images/optical-break.jpg" width="48" alt="optical-break" /> | 1 | Any of the 4 touch/optical/IR modules | `touch-metal`, `optical-break`, `obstacle-ir`, or `line-tracker-module` |
| <img src="../../../inventory/images/led-5mm.jpg" width="48" alt="led-5mm" /> <img src="../../../inventory/images/resistor-220.jpg" width="48" alt="resistor-220" /> | 1 | 5 mm LED + 220 Ω resistor | `led-5mm`, `resistor-220` |
| <img src="../../../inventory/images/breadboard.jpg" width="48" alt="breadboard" /> <img src="../../../inventory/images/jumper-wires.jpg" width="48" alt="jumper-wires" /> | 1 | Breadboard + jumper wires | `breadboard`, `jumper-wires` |

## Prerequisites

- [03 — Button + INPUT_PULLUP](03-button-input-pullup.md)

## Concepts

### How each of the 4 modules works (all 5 V, ~15–25 mA each)

| `parts.yaml` id | Sensing principle | Pins | Key notes & best use |
|-----------------|-------------------|------|----------------------|
| `touch-metal` | Exposed metal tip picks up human body capacitance / 50 Hz hum via transistor + LM393 | `VCC`, `GND`, `DO`, `AO` | Turn blue pot just until trigger LED turns OFF; touch tip with bare finger to trigger! |
| `optical-break` | U-shaped slot with IR LED facing phototransistor directly across gap | `VCC`, `GND`, `DO` (`S`) | Outputs pulse whenever a card or **`encoder-disc-tt`** slot interrupts the beam! |
| `obstacle-ir` | Side-by-side IR LED + dark receiver facing **forward** (2–30 cm range) | `VCC`, `GND`, `OUT` (`DO`) | Active-LOW (`LOW` = object detected); range set by blue trim pot |
| `line-tracker-module` | Downward TCRT5000 IR emitter + receiver + LM393 (Kit 03 has 3×) | `VCC`, `GND`, `DO` (+ opt `AO`) | Distinguishes light floor (strong reflection) vs matte black tape (absorbed) |

## Wiring

![Touch, Optical Slot & IR Proximity/Line Sensor Schematic](../images/wiring/12-touch-and-optical-ir-sensors.svg)

| Arduino Uno | Sensor / Part | Notes |
|-------------|---------------|-------|
| `5V` | Module `VCC` (`+`) | 5 V supply |
| `GND` | Module `GND` (`−`) | Shared ground |
| `D2` (`INT0`) | Module `DO` / `OUT` | Digital trigger output |
| `A0` *(optional)* | Module `AO` (if present) | Raw analog level (`0..1023`) |
| `D8` | `220 Ω` → LED anode (`+`) → `GND` | Lights while triggered |

## Electrical schematic

![Electrical schematic — Lesson 12 — Metal Touch, Optical Slot & IR Proximity/Line Sensors](../images/schematics/12-touch-and-optical-ir-sensors.png)

## Minimal sketch (trigger indicator + event counter)

```cpp
// Lesson 12 - Touch / Optical-Break / Obstacle-IR / Line-Tracker monitor & counter
constexpr uint8_t PIN_DO  = 2;
constexpr uint8_t PIN_LED = 8;

// Flip to false if your specific module outputs HIGH when triggered!
constexpr bool ACTIVE_LOW = true;

unsigned long triggerCount = 0;
bool prevActive = false;

void setup() {
  Serial.begin(9600);
  pinMode(PIN_DO, INPUT);
  pinMode(PIN_LED, OUTPUT);
  Serial.println("Ready! Trigger the sensor (touch tip / block slot / wave hand / black tape)...");
}

void loop() {
  int raw = digitalRead(PIN_DO);
  bool active = ACTIVE_LOW ? (raw == LOW) : (raw == HIGH);

  digitalWrite(PIN_LED, active ? HIGH : LOW);

  if (active && !prevActive) {
    triggerCount++;
    Serial.print("Event #");
    Serial.println(triggerCount);
    delay(30); // Short edge debounce
  }
  prevActive = active;
  delay(10);
}
```

## Common mistakes

- **Unadjusted blue trim pot:** if the module's trigger LED stays permanently ON or OFF, turn the tiny blue potentiometer slowly until it sits right past the flip point.
- **Direct sunlight on `obstacle-ir` or `line-tracker-module`:** sunlight floods 950 nm IR receivers — always test indoors away from sunlit windows!
- **Wrong `ACTIVE_LOW` polarity:** `obstacle-ir` is almost always active-LOW (`LOW` on object), while `optical-break` and `touch-metal` clones often output `HIGH` on trigger. Watch the onboard LED and flip `ACTIVE_LOW` if inverted!

## Verify

1. Rest idle → `D8` LED off.
2. Touch `touch-metal`, slide a paper strip into `optical-break`, wave a hand in front of `obstacle-ir`, or slide black tape under `line-tracker-module` → `D8` LED lights and `Event #` increments cleanly by +1!

## Next

1. [13 — RGB & dual-color LEDs](13-rgb-and-dual-color-leds.md) — color mixing with 3 PWM pins.
2. Pair `optical-break` + `encoder-disc-tt` on your 4WD robot (see [Kit 03 Lesson 09](../../kit-03-4wd/en/09-upgrades-and-expansions.md)).

---

**Also available in:** [Polski](../pl/12-touch-and-optical-ir-sensors.md)
