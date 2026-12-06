# Lesson 24 — Ultrasonic Distance (HC-SR04) & Optical Pulse Sensor

| Field | Value |
|-------|-------|
| **Stage** | Sensors |
| **Status** | Ready |
| **Parts focus** | `ultrasonic-hcsr04`, `pulse-sensor` |

## Component visual preview

| <img src="../../../inventory/images/ultrasonic-hcsr04.jpg" width="110" alt="ultrasonic-hcsr04" /> | <img src="../../../inventory/images/pulse-sensor.jpg" width="110" alt="pulse-sensor" /> |
|:---:|:---:|
| `ultrasonic-hcsr04` | `pulse-sensor` |

## Goal

Measure exact non-contact distance (`2–400 cm`) with the `ultrasonic-hcsr04` time-of-flight sonar (always using a safe `30000 µs` `pulseIn` timeout so your code never freezes!) and visualize live fingertip PPG heartbeat waveforms with `pulse-sensor` on Arduino Uno + Serial Plotter.

## Success criteria

- [ ] You understand the `10 µs` `TRIG` pulse and the round-trip speed-of-sound conversion `cm = duration_us / 58.0` (with a `30000 µs` timeout).
- [ ] You know to wait **≥ 60 ms** between pings so previous room echoes die out, and to use a 1 kΩ/2 kΩ voltage divider on `ECHO` if moving HC-SR04 to a 3.3 V ESP32.
- [ ] Your proximity alert LED on `D8` lights when an object is closer than `20 cm` (and you can plot a live PPG heartbeat curve from `pulse-sensor` on `A0`).

## Parts

| Preview | Qty | Name | `parts.yaml` id |
|---------|-------|--------|-------------------|
| <img src="../../../inventory/images/arduino-uno-r3.jpg" width="48" alt="arduino-uno-r3" /> | 1 | Arduino Uno R3 | `arduino-uno-r3` |
| <img src="../../../inventory/images/ultrasonic-hcsr04.jpg" width="48" alt="ultrasonic-hcsr04" /> | 1 | Ultrasonic distance sensor (`VCC`, `TRIG`, `ECHO`, `GND`) | `ultrasonic-hcsr04` |
| <img src="../../../inventory/images/pulse-sensor.jpg" width="48" alt="pulse-sensor" /> | 1 | Optical heartbeat / PPG pulse sensor (`S`, `+`, `−`) | `pulse-sensor` |
| <img src="../../../inventory/images/led-5mm.jpg" width="48" alt="led-5mm" /> <img src="../../../inventory/images/resistor-220.jpg" width="48" alt="resistor-220" /> | 1 | 5 mm LED + 220 Ω resistor *(proximity / beat indicator)* | `led-5mm`, `resistor-220` |
| <img src="../../../inventory/images/breadboard.jpg" width="48" alt="breadboard" /> <img src="../../../inventory/images/jumper-wires.jpg" width="48" alt="jumper-wires" /> | 1 | Breadboard + jumper wires | `breadboard`, `jumper-wires` |

## Prerequisites

- [02 — Digital output blink](02-digital-output-blink.md)
- [05 — Potentiometer analog input](05-potentiometer-analog-input.md)

## Concepts

### 1. `ultrasonic-hcsr04` — 40 kHz Time-of-Flight Sonar
- **4 pins:** `VCC` (5 V), `TRIG` (input), `ECHO` (output — **5 V pulse!**), `GND`.
- **How a measurement works:**
  1. Send a clean **`10 µs` HIGH pulse** on `TRIG`.
  2. The module emits eight 40 kHz ultrasonic clicks and pulls `ECHO` `HIGH` until the echo returns.
  3. Measure the `ECHO` pulse duration in microseconds with `pulseIn(ECHO, HIGH, 30000UL)`.
  4. Sound travels ~`0.0343 cm/µs` there **and back** → **`distanceCm = durationUs * 0.0343 / 2.0`** (≈ `durationUs / 58.2`).
- **Why the `30000UL` timeout is critical:** without a timeout, `pulseIn()` blocks for **1 full second** whenever the sensor points at open air or soft fabric!
- **60 ms spacing rule:** never ping faster than ~15 Hz (`delay(60)`) or old room echoes cause fake short readings.

### 2. `pulse-sensor` — Optical PPG (Photoplethysmography)
Shines an IR/green LED into your fingertip and measures tiny blood-volume absorption changes with a photodiode:
- **3 pins:** `S` → `A0`, `+` → `5V`, `−` → `GND`.
- **Technique:** rest your fingertip **lightly** over the LED/photodiode (pressing too hard squeezes blood out and flattens the wave!). Hold still and open **Tools → Serial Plotter** to watch the rhythmic heartbeat peaks!

## Wiring

![Ultrasonic HC-SR04 & Optical Pulse Sensor Wiring Schematic](../images/wiring/24-ultrasonic-hcsr04-and-pulse.svg)

| Arduino Uno | Module | Notes |
|-------------|--------|-------|
| `5V` | `ultrasonic-hcsr04` `VCC` + `pulse-sensor` `+` | 5 V supply |
| `GND` | Both modules `GND` (`−`) + LED cathode | Shared ground |
| `D10` (`OUTPUT`) | `ultrasonic-hcsr04` `TRIG` | 10 µs trigger pulse |
| `D11` (`INPUT`) | `ultrasonic-hcsr04` `ECHO` | 5 V echo return pulse *(needs divider on ESP32!)* |
| `A0` (`ADC`) | `pulse-sensor` `S` | Analog PPG heartbeat waveform |
| `D8` (`OUTPUT`) | `220 Ω` → LED anode → `GND` | Lights when `< 20 cm` |

## Electrical schematic

![Electrical schematic — Lesson 24 — Ultrasonic Distance (HC-SR04) & Optical Pulse Sensor](../images/schematics/24-ultrasonic-hcsr04-and-pulse.png)

## Minimal sketch (HC-SR04 distance + proximity LED + optional PPG pulse read)

```cpp
// Lesson 24 - HC-SR04 ultrasonic sonar (D10/D11) + pulse-sensor (A0) + alert LED (D8)
constexpr uint8_t TRIG_PIN  = 10;
constexpr uint8_t ECHO_PIN  = 11;
constexpr uint8_t PULSE_PIN = A0;
constexpr uint8_t LED_PIN   = 8;

// Returns distance in cm, or -1.0 if out of range / timeout
float readDistanceCm() {
  digitalWrite(TRIG_PIN, LOW);
  delayMicroseconds(2);
  digitalWrite(TRIG_PIN, HIGH);
  delayMicroseconds(10);
  digitalWrite(TRIG_PIN, LOW);

  unsigned long us = pulseIn(ECHO_PIN, HIGH, 30000UL); // 30 ms timeout (~5 m max)
  if (us == 0) return -1.0f;
  return us / 58.2f;
}

void setup() {
  Serial.begin(9600);
  pinMode(TRIG_PIN, OUTPUT);
  pinMode(ECHO_PIN, INPUT);
  pinMode(LED_PIN, OUTPUT);
}

void loop() {
  float cm = readDistanceCm();
  int ppg  = analogRead(PULSE_PIN);

  bool closeObj = (cm > 0.0f && cm < 20.0f);
  digitalWrite(LED_PIN, closeObj ? HIGH : LOW);

  Serial.print("Dist_cm:"); Serial.print(cm, 1);
  Serial.print(", PPG:");    Serial.println(ppg);
  delay(80); // >= 60 ms echo settle interval
}
```

## Common mistakes

- **Always reading `0.0` or `-1.0`:** swapped `TRIG`/`ECHO` pins, or aiming at soft curtains/angled walls that deflect ultrasound away. Test with a flat hardcover book!
- **Forgetting the `30000UL` timeout** makes robots freeze for 1 second whenever pointing at open space.
- **Pressing too hard on `pulse-sensor`:** stops capillary blood flow in your finger — light, steady contact works best!

## Verify

1. Hold a flat book `10 cm`, `20 cm`, and `30 cm` in front of `ultrasonic-hcsr04` → Serial Monitor reports accurate distances within ±1 cm; `D8` LED turns ON below `20 cm`.
2. Rest your fingertip lightly on `pulse-sensor` and open **Serial Plotter** (commenting out `Dist_cm` if desired) → steady rhythmic heartbeat peaks appear!

## Next

1. [25 — Real-Time Clock (RTC) module](25-rtc-clock-module.md) — battery-backed calendar and timekeeping.

---

### See also

Optional: [projects/06-proximity-alarms](../../../projects/06-proximity-alarms/) and [Kit 03 Lesson 05 — Ultrasonic distance](../../kit-03-4wd/en/05-ultrasonic-distance.md).

---

**Also available in:** [Polski](../pl/24-ultrasonic-hcsr04-and-pulse.md)
