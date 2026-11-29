# Lesson 10 — Tilt, Vibration, Knock, Impact & Magic Light Cup Sensors

| Field | Value |
|-------|-------|
| **Stage** | Inputs |
| **Status** | Ready |
| **Parts focus** | `tilt-switch`, `magic-light-cup`, `vibration-switch`, `knock-sensor`, `impact-sensor` |

## Component visual preview

| <img src="../../../inventory/images/tilt-switch.jpg" width="110" alt="tilt-switch" /> | <img src="../../../inventory/images/magic-light-cup.jpg" width="110" alt="magic-light-cup" /> | <img src="../../../inventory/images/vibration-switch.jpg" width="110" alt="vibration-switch" /> | <img src="../../../inventory/images/knock-sensor.jpg" width="110" alt="knock-sensor" /> | <img src="../../../inventory/images/impact-sensor.jpg" width="110" alt="impact-sensor" /> |
|:---:|:---:|:---:|:---:|:---:|
| `tilt-switch` | `magic-light-cup` | `vibration-switch` | `knock-sensor` | `impact-sensor` |

## Goal

Understand how five mechanical orientation/shock switch modules in your inventory work internally (rolling ball, coil spring, and shock contacts), catch ultra-short 1–5 ms shock pulses cleanly with an Arduino Uno interrupt on `D2`, and trigger a latched LED + buzzer alarm.

## Success criteria

- [ ] You can compare `tilt-switch` / `magic-light-cup` (steady state vs orientation) with `vibration-switch` / `knock-sensor` / `impact-sensor` (brief momentary pulses).
- [ ] You understand why a hardware interrupt on `D2` (`INT0`) catches rapid knocks that a slow `delay()` loop would miss.
- [ ] Tilting or tapping the module triggers a 2-second LED (`D8`) + active buzzer (`D9`) alert cleanly.

## Parts

| Preview | Qty | Name | `parts.yaml` id |
|---------|-------|--------|-------------------|
| <img src="../../../inventory/images/arduino-uno-r3.jpg" width="48" alt="arduino-uno-r3" /> | 1 | Arduino Uno R3 | `arduino-uno-r3` |
| <img src="../../../inventory/images/tilt-switch.jpg" width="48" alt="tilt-switch" /> <img src="../../../inventory/images/vibration-switch.jpg" width="48" alt="vibration-switch" /> | 1 | Any one of the 5 motion/shock modules | `tilt-switch`, `vibration-switch`, `knock-sensor`, `impact-sensor`, or `magic-light-cup` |
| <img src="../../../inventory/images/led-5mm.jpg" width="48" alt="led-5mm" /> <img src="../../../inventory/images/resistor-220.jpg" width="48" alt="resistor-220" /> | 1 | 5 mm LED + 220 Ω resistor | `led-5mm`, `resistor-220` |
| <img src="../../../inventory/images/buzzer-active.jpg" width="48" alt="buzzer-active" /> | 1 | Active buzzer module (optional) | `buzzer-active` |
| <img src="../../../inventory/images/breadboard.jpg" width="48" alt="breadboard" /> <img src="../../../inventory/images/jumper-wires.jpg" width="48" alt="jumper-wires" /> | 1 | Breadboard + jumper wires | `breadboard`, `jumper-wires` |

## Prerequisites

- [03 — Button + INPUT_PULLUP](03-button-input-pullup.md)

## Concepts

### How each of the 5 modules works (all 5 V digital inputs)

| `parts.yaml` id | Internal mechanism | Output behavior | Best use |
|-----------------|--------------------|-----------------|----------|
| `tilt-switch` | Tiny metal ball inside a cylinder | Steady `LOW` or `HIGH` depending on tilt angle | Robot flip-cutoff, lid open detector |
| `magic-light-cup` | Tilt ball switch **+ onboard LED** on 1 PCB (4 pins: `G`, `+`, `S`, `L`) | Read `S`, drive `L` with PWM to mimic "pouring light" between two cups | Interactive tilt dimmer |
| `vibration-switch` | Coiled spring around a center pin (SW-18015 / KY-002 class) | Brief 1–5 ms `LOW` pulse when shaken | Anti-theft vibration alarm |
| `knock-sensor` | Spring or piezo knock element (KY-031 class) | Ultra-short `LOW` pulse on sharp tap | Secret knock lock, tap trigger |
| `impact-sensor` | Mechanical micro-switch / shock switch | Clean digital trigger on bump/hit | Robot front bumper switch |

- **3-pin KY-series pinout trap:** many Kit 02 3-pin boards label pins **`S` / `(middle)` / `−`** — the **middle pin is `+5V`**, NOT signal! Always read the silkscreen (`S`, `+`, `−` or `DO`, `VCC`, `GND`) before applying power.

## Wiring

![Tilt, Vibration, Knock & Impact Alarm Schematic](../images/wiring/10-motion-shock-tilt-switches.jpg)

| Arduino Uno | Sensor / Output | Notes |
|-------------|-----------------|-------|
| `5V` | Sensor `+` / `VCC` | 5 V supply |
| `GND` | Sensor `−` / `GND` | Shared ground |
| `D2` (`INT0`) | Sensor `S` / `DO` | Hardware interrupt catches 1 ms taps! |
| `D8` | `220 Ω` → LED anode (`+`) → `GND` | Latches ON for 2 s on trigger |
| `D9` | `buzzer-active` `+` (and `−` → `GND`) | Optional 200 ms alert beep |

## Electrical schematic

![Electrical schematic — Lesson 10 — Tilt, Vibration, Knock, Impact & Magic Light Cup Sensors](../images/schematics/10-motion-shock-tilt-switches.png)

## Minimal sketch (interrupt-latched shock / tilt alarm)

```cpp
// Lesson 10 - Interrupt-driven Tilt / Vibration / Knock / Impact alarm
constexpr uint8_t SENSOR_PIN = 2; // INT0 catches ultra-short 1-5 ms shock pulses
constexpr uint8_t LED_PIN    = 8;
constexpr uint8_t BUZZER_PIN = 9;

volatile bool triggered = false;

void onMotionPulse() {
  triggered = true;
}

void setup() {
  Serial.begin(9600);
  pinMode(SENSOR_PIN, INPUT_PULLUP);
  pinMode(LED_PIN, OUTPUT);
  pinMode(BUZZER_PIN, OUTPUT);

  // Trigger on any state change (works for both active-LOW and active-HIGH clones)
  attachInterrupt(digitalPinToInterrupt(SENSOR_PIN), onMotionPulse, CHANGE);
  Serial.println("Motion/shock alarm armed. Tilt or tap the sensor...");
}

void loop() {
  if (triggered) {
    Serial.println("ALERT: Motion / shock detected!");
    digitalWrite(LED_PIN, HIGH);
    digitalWrite(BUZZER_PIN, HIGH);
    delay(200);
    digitalWrite(BUZZER_PIN, LOW);
    delay(1800); // Keep LED lit 2 s total
    digitalWrite(LED_PIN, LOW);

    // Clear flag after latch window so switch chatter does not re-trigger instantly
    triggered = false;
  }
}
```

## Common mistakes

- Polling `knock-sensor` or `vibration-switch` inside a `delay(200)` loop → misses 90% of taps! Always use an interrupt (`D2`/`D3`) or fast non-blocking polling.
- Reversing `+` and `−` on 3-pin KY boards (assuming middle pin is Signal).
- Testing `knock-sensor` with a gentle wave — spring knock switches need a crisp physical tap on the desk or sensor body.

## Verify

1. Rest the sensor flat on the desk → LED stays off, Serial quiet.
2. Tilt (`tilt-switch` / `magic-light-cup`) or tap the desk firmly (`knock-sensor` / `vibration-switch` / `impact-sensor`) → Serial logs `ALERT`, buzzer chirps 200 ms, LED stays on 2 s.

## Next

1. [11 — Magnetic Hall & reed sensors](11-magnetic-hall-and-reed-sensors.md) — contactless magnetic switches & field sensors.
2. [26 — MPU6050 6-axis gyro](26-gyro-mpu6050-i2c.md) — measure exact tilt degrees instead of binary on/off.

---

### See also

Optional: [projects/06-proximity-alarms](../../../projects/06-proximity-alarms/).

---

**Also available in:** [Polski](../pl/10-motion-shock-tilt-switches.md)
