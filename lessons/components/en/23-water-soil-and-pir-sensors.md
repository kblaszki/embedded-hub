# Lesson 23 — Water Level, Soil Moisture & PIR Motion Sensors

| Field | Value |
|-------|-------|
| **Stage** | Sensors |
| **Status** | Ready |
| **Parts focus** | `water-sensor`, `soil-moisture`, `pir-motion` |

## Component visual preview

| <img src="../../../inventory/images/water-sensor.jpg" width="110" alt="water-sensor" /> | <img src="../../../inventory/images/soil-moisture.jpg" width="110" alt="soil-moisture" /> | <img src="../../../inventory/images/pir-motion.jpg" width="110" alt="pir-motion" /> |
|:---:|:---:|:---:|
| `water-sensor` | `soil-moisture` | `pir-motion` |

## Goal

Learn the #1 longevity rule for resistive wet probes (`water-sensor`, `soil-moisture`) — **power-gating `VCC` through `D7`** so electrolysis doesn't destroy the copper traces in days — and master the **HC-SR501 `pir-motion`** passive infrared sensor (warm-up delay, sensitivity/time pots, trigger jumper) in one Arduino Uno circuit.

## Success criteria

- [ ] You understand why powering `water-sensor` or `soil-moisture` continuously from `5V` corrodes the exposed copper traces via electrolysis, and how toggling `D7` ON for only 10 ms per reading extends probe life 100×.
- [ ] You know the two orange potentiometers (`Time Delay`, `Sensitivity`) and the `H`/`L` retrigger jumper on `pir-motion`, plus its mandatory **30–60 s warm-up** after power-on.
- [ ] Wetting the probe (or waving a hand in front of `pir-motion`) lights the `D8` alert LED and logs cleanly to Serial Monitor.

## Parts

| Preview | Qty | Name | `parts.yaml` id |
|---------|-------|--------|-------------------|
| <img src="../../../inventory/images/arduino-uno-r3.jpg" width="48" alt="arduino-uno-r3" /> | 1 | Arduino Uno R3 | `arduino-uno-r3` |
| <img src="../../../inventory/images/water-sensor.jpg" width="48" alt="water-sensor" /> <img src="../../../inventory/images/soil-moisture.jpg" width="48" alt="soil-moisture" /> | 1 | Water level sensor **or** Soil moisture sensor | `water-sensor` or `soil-moisture` |
| <img src="../../../inventory/images/pir-motion.jpg" width="48" alt="pir-motion" /> | 1 | PIR motion sensor (HC-SR501 class, white dome) | `pir-motion` |
| <img src="../../../inventory/images/led-5mm.jpg" width="48" alt="led-5mm" /> <img src="../../../inventory/images/resistor-220.jpg" width="48" alt="resistor-220" /> | 1 | 5 mm LED + 220 Ω resistor *(alert indicator)* | `led-5mm`, `resistor-220` |
| <img src="../../../inventory/images/breadboard.jpg" width="48" alt="breadboard" /> <img src="../../../inventory/images/jumper-wires.jpg" width="48" alt="jumper-wires" /> | 1 | Breadboard + jumper wires | `breadboard`, `jumper-wires` |

## Prerequisites

- [05 — Potentiometer analog input](05-potentiometer-analog-input.md)

## Concepts

### 1. Resistive probes (`water-sensor` & `soil-moisture`) — Anti-Corrosion Rule!
Both boards have exposed conductive copper/tin traces:
- **`water-sensor` (red comb PCB):** bare traces bridge through water → higher water level = **higher** `analogRead(A0)` (`0` dry → ~`600` submerged). **Keep the top SMD components completely dry!**
- **`soil-moisture` (fork probe + LM393 board):** dry soil has high resistance (`A0` near `900–1023`); wet soil conducts better (`A0` drops toward `300–500`). *(Note: inverted direction compared to `water-sensor`!)*
- **CORROSION TRAP:** if you wire `VCC` directly to `5V`, DC current flows constantly through wet soil/water and **dissolves the copper plating in 2–5 days**! Instead, connect probe `VCC` to digital pin **`D7`**: set `D7 HIGH`, wait `10 ms`, read `A0`, immediately set `D7 LOW`!

### 2. Passive Infrared Motion (`pir-motion`, HC-SR501)
Detects moving warm bodies (humans/pets) via infrared heat change across its Fresnel lens dome:
- **Power:** `5V` (`VCC` needs `4.5–20 V`; has onboard 3.3 V regulator), `GND`, **`OUT`** (`3.3 V HIGH` = motion, reads cleanly as `HIGH` on Uno `D2`!).
- **Warm-up:** wait **30–60 seconds** after powering up while it learns ambient room IR (ignore false triggers during warm-up!).
- **Two orange pots:** **`Tx` (Time Delay)** sets how long `OUT` stays `HIGH` (`~3 s` counter-clockwise up to `~5 min` clockwise — start fully counter-clockwise!); **`Sx` (Sensitivity)** sets range (~3–7 m).
- **Jumper (`H` vs `L`):** **`H` (Repeatable)** keeps `OUT HIGH` as long as you keep moving; **`L` (Single trigger)** drops `LOW` after timeout before re-arming.

## Wiring

![Water Level, Soil Moisture (Power-Gated on D7) & PIR Motion Schematic](../images/wiring/23-water-soil-and-pir-sensors.svg)

| Arduino Uno | Sensor / Output | Notes |
|-------------|-----------------|-------|
| `D7` (`OUTPUT`) | `water-sensor` / `soil-moisture` `VCC` | Power-gated ON only 10 ms per read! |
| `A0` | `water-sensor` `S` / `soil-moisture` `AO` | Analog moisture/water reading |
| `5V` | `pir-motion` `VCC` | Always-on 5 V (30–60 s warm-up!) |
| `D2` (`INPUT`) | `pir-motion` `OUT` | `HIGH` (3.3 V) = motion detected |
| `GND` | All sensors `GND` + LED cathode | Shared ground |
| `D8` | `220 Ω` → LED anode → `GND` | Alert LED |

## Electrical schematic

![Electrical schematic — Lesson 23 — Water Level, Soil Moisture & PIR Motion Sensors](../images/schematics/23-water-soil-and-pir-sensors.png)

## Minimal sketch (anti-corrosion probe polling + PIR monitor)

```cpp
// Lesson 23 - Power-gated water/soil probe (D7/A0) + PIR motion (D2) -> Alert LED (D8)
constexpr uint8_t PROBE_PWR_PIN = 7;
constexpr uint8_t PROBE_AO_PIN  = A0;
constexpr uint8_t PIR_PIN       = 2;
constexpr uint8_t LED_PIN       = 8;

int readProbeSafely() {
  digitalWrite(PROBE_PWR_PIN, HIGH);
  delay(10); // Brief settle time
  int val = analogRead(PROBE_AO_PIN);
  digitalWrite(PROBE_PWR_PIN, LOW); // Cut power immediately to stop corrosion!
  return val;
}

void setup() {
  Serial.begin(9600);
  pinMode(PROBE_PWR_PIN, OUTPUT);
  digitalWrite(PROBE_PWR_PIN, LOW);
  pinMode(PIR_PIN, INPUT);
  pinMode(LED_PIN, OUTPUT);
  Serial.println("Wait ~30 s for PIR warm-up. Touch probe with damp paper or wave hand...");
}

void loop() {
  int probeVal = readProbeSafely();
  bool motion  = (digitalRead(PIR_PIN) == HIGH);

  // For water-sensor: wet > 250. (For soil-moisture dry alert, check probeVal > 750)
  bool waterDetected = (probeVal > 250);
  digitalWrite(LED_PIN, (motion || waterDetected) ? HIGH : LOW);

  Serial.print("Probe="); Serial.print(probeVal);
  Serial.print(" | PIR="); Serial.println(motion ? "MOTION" : "idle");
  delay(1000); // Poll probe once per second -> 1% duty cycle!
}
```

## Common mistakes

- **Submerging the electronic components** at the top of `water-sensor` — only dip the striped lower comb!
- **Panicking when `pir-motion` stays stuck `HIGH` for minutes:** turn the `Time Delay` orange pot fully **counter-clockwise** (~3 s hold time).
- **Wiring `pir-motion` `VCC`/`GND` backwards:** lift off the white plastic dome gently — the `VCC`, `OUT`, `GND` labels are printed right on the PCB underneath!

## Verify

1. Dip the striped tip of `water-sensor` into a cup of water (or touch with a damp tissue) → `Probe` jumps from `~0` to `300–600` and `D8` LED lights!
2. After 30 s warm-up, wave your hand 1 m in front of `pir-motion` → prints `PIR=MOTION` and lights `D8` LED!

## Next

1. [24 — Ultrasonic distance (HC-SR04) & optical pulse sensor](24-ultrasonic-hcsr04-and-pulse.md) — time-of-flight sonar and optical PPG heartbeat waveforms.

---

### See also

Optional: [projects/06-proximity-alarms](../../../projects/06-proximity-alarms/) and [projects/08-lcd-sensors](../../../projects/08-lcd-sensors/).

---

**Also available in:** [Polski](../pl/23-water-soil-and-pir-sensors.md)
