# Lesson 11 — Magnetic Sensors: Reed Switches & Hall Effect Modules

| Field | Value |
|-------|-------|
| **Stage** | Inputs |
| **Status** | Ready |
| **Parts focus** | `reed-switch-mini`, `reed-switch-large`, `hall-switch`, `hall-magnetic`, `hall-linear`, `hall-analog` |

## Component visual preview

| <img src="../../../inventory/images/reed-switch-mini.jpg" width="110" alt="reed-switch-mini" /> | <img src="../../../inventory/images/reed-switch-large.jpg" width="110" alt="reed-switch-large" /> | <img src="../../../inventory/images/hall-switch.jpg" width="110" alt="hall-switch" /> | <img src="../../../inventory/images/hall-magnetic.jpg" width="110" alt="hall-magnetic" /> | <img src="../../../inventory/images/hall-linear.jpg" width="110" alt="hall-linear" /> | <img src="../../../inventory/images/hall-analog.jpg" width="110" alt="hall-analog" /> |
|:---:|:---:|:---:|:---:|:---:|:---:|
| `reed-switch-mini` | `reed-switch-large` | `hall-switch` | `hall-magnetic` | `hall-linear` | `hall-analog` |

## Goal

Understand all six magnetic sensor modules in your inventory — fragile glass reed switches vs solid-state digital and linear Hall effect sensors — and build an Arduino Uno magnetic proximity & field-strength meter that dims an LED smoothly as a magnet approaches.

## Success criteria

- [ ] You can distinguish mechanical reed switches (`reed-switch-mini`, `reed-switch-large`), digital Hall switches (`hall-switch`, `hall-magnetic`), and analog linear Hall sensors (`hall-linear`, `hall-analog`).
- [ ] You know why Hall sensors care about **magnetic pole orientation (North vs South)** while reed switches react to either pole.
- [ ] Bringing a magnet near the sensor flips `D2` (`DO`) and shifts `A0` (`AO`) away from ~`512`, brightening the `D9` LED proportionally.

## Parts

| Preview | Qty | Name | `parts.yaml` id |
|---------|-------|--------|-------------------|
| <img src="../../../inventory/images/arduino-uno-r3.jpg" width="48" alt="arduino-uno-r3" /> | 1 | Arduino Uno R3 | `arduino-uno-r3` |
| <img src="../../../inventory/images/reed-switch-mini.jpg" width="48" alt="reed-switch-mini" /> <img src="../../../inventory/images/reed-switch-large.jpg" width="48" alt="reed-switch-large" /> | 1 | Any magnetic sensor from Kit 02 | `reed-switch-mini`, `reed-switch-large`, `hall-switch`, `hall-magnetic`, `hall-linear`, or `hall-analog` |
| — | 1 | Small magnet (fridge or neodymium) | *(household item)* |
| <img src="../../../inventory/images/led-5mm.jpg" width="48" alt="led-5mm" /> <img src="../../../inventory/images/resistor-220.jpg" width="48" alt="resistor-220" /> | 1 | 5 mm LED + 220 Ω resistor | `led-5mm`, `resistor-220` |
| <img src="../../../inventory/images/breadboard.jpg" width="48" alt="breadboard" /> <img src="../../../inventory/images/jumper-wires.jpg" width="48" alt="jumper-wires" /> | 1 | Breadboard + jumper wires | `breadboard`, `jumper-wires` |

## Prerequisites

- [05 — Potentiometer analog input](05-potentiometer-analog-input.md)

## Concepts

### Comparing all 6 magnetic modules (all 5 V)

| `parts.yaml` id | Technology | Outputs | Key behavior |
|-----------------|------------|---------|--------------|
| `reed-switch-mini` | Tiny sealed glass tube with two ferromagnetic reeds | `S` (digital, 3-pin) | Contacts snap closed near **either** magnet pole; zero wear-free limit (~millions of cycles); **fragile glass!** |
| `reed-switch-large` | Larger glass reed + LM393 comparator + blue trim pot | `DO` + `AO` (4-pin) | Higher sensitivity than mini; tune threshold with pot |
| `hall-switch` / `hall-magnetic` | Solid-state digital Hall IC (e.g. A3144 / KY-003) | `S` / `DO` (digital) | Zero moving parts; switches sharply when **one specific pole** faces the marked side |
| `hall-linear` / `hall-analog` | Linear Hall IC (e.g. 49E) + optional LM393 comparator | `AO` (+ `DO` on 4-pin) | Rests at **`~2.5 V` (`ADC ≈ 512`)** with no magnet; swings **up toward `1023`** for one pole and **down toward `0`** for the opposite pole! |

- **No moving parts advantage:** Hall sensors handle **thousands of RPM** on spinning motors/wheels without contact bounce or mechanical fatigue (unlike reed switches).

## Wiring

![Magnetic Reed Switch & Hall Effect Sensor Schematic](../images/wiring/11-magnetic-hall-and-reed-sensors.svg)

| Arduino Uno | Sensor / Part | Notes |
|-------------|---------------|-------|
| `5V` | Module `VCC` (`+`) | 5 V supply (~5–15 mA) |
| `GND` | Module `GND` (`−`) | Shared ground |
| `D2` | Module `DO` (or `S` on 3-pin digital boards) | Digital magnet trigger |
| `A0` | Module `AO` (or `S` on 3-pin `hall-analog` board) | Analog field strength (`~512` at rest) |
| `D9` (`~PWM`) | `220 Ω` → LED anode (`+`) → `GND` | Brightens with magnet strength / trigger |

## Electrical schematic

![Electrical schematic — Lesson 11 — Magnetic Sensors: Reed Switches & Hall Effect Modules](../images/schematics/11-magnetic-hall-and-reed-sensors.png)

## Minimal sketch (supports BOTH digital and linear Hall / reed modules)

```cpp
// Lesson 11 - Magnetic Reed / Digital Hall (D2) + Linear Hall (A0) -> PWM LED (D9)
constexpr uint8_t PIN_DO  = 2;
constexpr uint8_t PIN_AO  = A0;
constexpr uint8_t PIN_LED = 9;

// Set true for linear Hall sensors (AO connected); false for digital-only boards (DO only)
constexpr bool USE_ANALOG = true;

void setup() {
  Serial.begin(9600);
  pinMode(PIN_DO, INPUT_PULLUP);
  pinMode(PIN_LED, OUTPUT);
  Serial.println("Bring a magnet near the sensor (try flipping both poles)...");
}

void loop() {
  int dig = digitalRead(PIN_DO);

  if (USE_ANALOG) {
    int raw = analogRead(PIN_AO);          // ~512 with no magnet
    int strength = abs(raw - 512);         // 0 .. 512 regardless of N/S pole
    int pwm = constrain(map(strength, 15, 350, 0, 255), 0, 255);
    analogWrite(PIN_LED, pwm);

    Serial.print("AO="); Serial.print(raw);
    Serial.print("  |delta|="); Serial.print(strength);
    Serial.print("  DO="); Serial.println(dig);
  } else {
    bool detected = (dig == LOW); // Most reed/Hall DO pins are active-LOW
    analogWrite(PIN_LED, detected ? 255 : 0);
    Serial.print("Magnet DO="); Serial.println(detected ? "DETECTED" : "none");
  }
  delay(80);
}
```

## Common mistakes

- **Wrong magnet face on Hall sensors:** if nothing happens when holding a magnet near `hall-switch` or `hall-magnetic`, flip the magnet 180° — unipolar Hall ICs only react to one pole (usually South on the labeled face).
- **Cracking glass reed switches:** never bend the leads directly against the glass body of `reed-switch-mini` or `reed-switch-large`.
- **Reading `A0` floating when using a 3-pin digital module:** set `USE_ANALOG = false` for 3-pin digital boards.

## Verify

1. With no magnet nearby: `AO ≈ 512` (linear) and LED off.
2. Bring one magnet face close → `AO` climbs above `600` (or drops below `400` for opposite face) and `D9` LED brightens smoothly!
3. On digital modules (`USE_ANALOG = false`): LED snaps cleanly ON when magnet approaches within 5–15 mm.

## Next

1. [12 — Touch & optical IR sensors](12-touch-and-optical-ir-sensors.md) — non-magnetic proximity, touch, and slotted wheel speed sensing.

---

**Also available in:** [Polski](../pl/11-magnetic-hall-and-reed-sensors.md)
