# Lesson 05 — HC-SR04 Ultrasonic Distance Sensor

**Source:** [4WD Kit (AliExpress)](https://pl.aliexpress.com/item/1005006682320516.html) · **Also available in:** [Polski](../pl/05-ultrasonic-distance.md)

## Goal

Understand how ultrasonic echolocation works inside the HC-SR04, wire it cleanly to Sensor Shield V5 (`TRIG` = `D10`, `ECHO` = `D11`), verify accurate distance measurements over Serial, and implement a simple median filter so single acoustic glitches never fool your robot.

## Success criteria

- [ ] You can explain the `TRIG` (10 µs output) → 40 kHz burst → `ECHO` (timed input) handshake and derive `distance_cm ≈ duration_us / 58.3`.
- [ ] You know the sensor's real-world physical limits: ~2 cm blind zone, ~15° cone, soft surfaces absorbing sound, angled walls causing specular reflection, and the ≥60 ms minimum interval between pings.
- [ ] Serial Monitor displays stable centimeter readings as you move a flat book or box from 5 cm to 150 cm in front of the car.

## Parts

| Qty | Part | `parts.yaml` id | Notes |
|-----|------|-----------------|-------|
| 1 | Arduino Uno R3 + Sensor Shield V5 | `arduino-uno-r3`, `sensor-shield-v5` | Powered via USB |
| 1 | Ultrasonic distance sensor (HC-SR04) | `ultrasonic-hcsr04` | Strictly 5.0 V module (~15 mA) |
| 1 | Ultrasonic mounting bracket | `mounting-bracket-set-4wd` | Mount facing forward (temporarily or onto servo bracket for L06) |
| 4 | Female-to-female jumper wires | `jumper-wires` | `VCC`, `GND`, `TRIG`, `ECHO` |

## Prerequisites

- [Lesson 03 — Arduino Sensor Shield V5.0](03-sensor-shield-v5.md)

## How the HC-SR04 works

The two silver metal cylinders are piezoelectric transducers: **`T`** (Transmitter) works like an ultrasonic speaker at **40 kHz** (above human hearing), and **`R`** (Receiver) works like an ultrasonic microphone tuned to 40 kHz.

![HC-SR04 Timing Diagram, 15 deg Cone & Reflection Traps](../images/05-hcsr04-timing-cone.svg)

### Step-by-step measurement cycle
1. Arduino pulls `TRIG` (`D10`) **`HIGH` for 10 µs**, then returns it `LOW`.
2. The HC-SR04 automatically fires an **8-pulse burst of 40 kHz sound waves** from `T` and raises `ECHO` (`D11`) to **`HIGH`** (+5 V).
3. The sound wave travels to the obstacle, bounces back, and hits `R`.
4. The moment the echo arrives, the HC-SR04 drops `ECHO` back to **`LOW`**.
5. Arduino measures how long `ECHO` stayed `HIGH` using `pulseIn(ECHO, HIGH, 30000UL)`.
6. **Math:** Sound travels at ~343 m/s = `0.0343 cm/µs` in room-temperature air. Because the pulse travels **there AND back** (round trip = `2 × distance`):
   \[
   \text{distance\_cm} = \frac{t_{\mu s} \times 0.0343}{2} \approx \frac{t_{\mu s}}{58.3}
   \]

### Electrical specifications & I/O

| Pin | Direction | Voltage | Notes |
|-----|-----------|---------|-------|
| `VCC` | Power Input | **5.0 V DC strictly** | Do NOT power from 3.3 V (readings become erratic/dead). |
| `GND` | Ground | 0 V | Shield `G` pin. |
| `TRIG` | Digital Input (from Uno) | 5 V logic | Needs clean 10 µs `HIGH` pulse; keep `LOW` before triggering. |
| `ECHO` | Digital Output (to Uno) | **5 V logic** | Safe on Uno; **requires a voltage divider** if ever connected to a 3.3 V ESP32 (Lesson 09)! |

## Signal flow

```mermaid
flowchart LR
  UNO["Arduino Uno + Shield V5"] -->|"D10 (S) -> 10 us TRIG"| US["HC-SR04<br/>ultrasonic-hcsr04"]
  US -->|"40 kHz wave -> obstacle -> echo"| US
  US -->|"ECHO pulse -> D11 (S)"| UNO
  UNO -->|"Median of 3 pings"| SER["Serial Monitor (cm)"]
```

## Wiring

Keep the 4×AA battery switch **OFF** for this sensor-only test (USB powers Uno + HC-SR04 cleanly at ~60 mA total).

| HC-SR04 pin | Sensor Shield V5 pin | Row | Notes |
|-------------|----------------------|-----|-------|
| `VCC` | **`D10`** (or `D11`) | **`V`** (5 V) | 5 V regulated from Uno |
| `GND` | **`D10`** (or `D11`) | **`G`** | Common GND |
| `TRIG` | **`D10`** | **`S`** | Output from Uno |
| `ECHO` | **`D11`** | **`S`** | Input to Uno |

## Electrical schematic

![Electrical schematic — Lesson 05 — HC-SR04 Ultrasonic Distance Sensor](../images/schematics/05-ultrasonic-schematic.png)

## Filtered distance test sketch (median of 3 pings)

Why take the **median of 3 pings** instead of a single `pulseIn()`? Ultrasonic sensors occasionally produce a single stray spike (`0` or `4 cm`) from motor vibrations or room echoes. Picking the middle value of 3 quick readings eliminates single-sample glitches instantly!

```cpp
// Lesson 05 - HC-SR04 Ultrasonic Distance with Median-of-3 Filtering
// Conflict-free pin map: TRIG = D10, ECHO = D11
const int TRIG_PIN = 10;
const int ECHO_PIN = 11;

// Single raw ping; returns 999 on timeout (no obstacle within ~5 m)
long pingOnceCm() {
  digitalWrite(TRIG_PIN, LOW);
  delayMicroseconds(2);
  digitalWrite(TRIG_PIN, HIGH);
  delayMicroseconds(10);
  digitalWrite(TRIG_PIN, LOW);

  // 30,000 us timeout (~515 cm max) prevents pulseIn() from freezing for 1 second!
  unsigned long duration = pulseIn(ECHO_PIN, HIGH, 30000UL);
  if (duration == 0) {
    return 999; // Out of range / no echo returned
  }
  return (long)(duration / 58UL);
}

// Take 3 pings spaced by 60 ms (prevents ghost echoes) and return the middle value
long readDistanceMedianCm() {
  long a = pingOnceCm(); delay(60);
  long b = pingOnceCm(); delay(60);
  long c = pingOnceCm();

  // Simple 3-value median
  if ((a <= b && b <= c) || (c <= b && b <= a)) return b;
  if ((b <= a && a <= c) || (c <= a && a <= b)) return a;
  return c;
}

void setup() {
  Serial.begin(9600);
  pinMode(TRIG_PIN, OUTPUT);
  pinMode(ECHO_PIN, INPUT);
  digitalWrite(TRIG_PIN, LOW);
  Serial.println("HC-SR04 ready. Move a flat object in front of the sensor...");
}

void loop() {
  long cm = readDistanceMedianCm();
  if (cm >= 999) {
    Serial.println("Clear / out of range (> 400 cm)");
  } else {
    Serial.print("Distance: ");
    Serial.print(cm);
    Serial.println(" cm");
  }
  delay(150);
}
```

## What to watch out for (real-world sonar traps)

1. **Always pass a timeout to `pulseIn()`:** the default timeout in Arduino is **1,000,000 µs (1 full second!)**. Without `30000UL`, your car would drive blind for a full second whenever the beam hits an open hallway!
2. **Wait ≥ 60 ms between pings:** firing pings every 5 ms causes echoes bouncing around the room from the *previous* pulse to return during the *next* measurement — producing phantom "5 cm" obstacles in an empty room.
3. **Blind zone (< 2–3 cm):** if an object touches the transducers, the receiver hears the outgoing ringdown and reports wildly wrong values.
4. **Angled glossy walls & soft fabrics:** test pointing the HC-SR04 at a pillow or at a wall angled at 45° — notice how the reading jumps to `999`! Sound reflects away at an angle or gets absorbed by cloth. Keep this in mind when designing obstacle courses in Lesson 07.
5. **Some clone HC-SR04 boards "lock up" on timeout:** if your module ever gets stuck returning `0` permanently after pointing into open space, momentarily switching `ECHO_PIN` to `OUTPUT` `LOW` for 10 µs and back to `INPUT` resets the stuck clone.

## Verify

- [ ] Hold a flat hardcover book 20 cm away (check with a ruler) → Serial prints `19–21 cm`.
- [ ] Move the book smoothly to 50 cm and 100 cm → readings track smoothly with no random jumps.
- [ ] Point at an open room (>4 m) → prints `Clear / out of range` without hanging for a full second.
- [ ] Test against a soft cushion or angled wall so you see firsthand how ultrasound behaves!

## Next

[Lesson 06 — SG90 servo ultrasonic pan](06-servo-ultrasonic-pan.md)
