# Lesson 29 — L298N Motor Driver, TT Gear Motors & Sensor Shield V5

| Field | Value |
|-------|-------|
| **Stage** | Motion |
| **Status** | Ready |
| **Parts focus** | `l298n-motor-driver`, `gear-motor-tt`, `tire-tt`, `encoder-disc-tt`, `sensor-shield-v5` |

## Component visual preview

| <img src="../../../inventory/images/l298n-motor-driver.jpg" width="110" alt="l298n-motor-driver" /> | <img src="../../../inventory/images/gear-motor-tt.jpg" width="110" alt="gear-motor-tt" /> | <img src="../../../inventory/images/tire-tt.jpg" width="110" alt="tire-tt" /> | <img src="../../../inventory/images/encoder-disc-tt.jpg" width="110" alt="encoder-disc-tt" /> | <img src="../../../inventory/images/sensor-shield-v5.jpg" width="110" alt="sensor-shield-v5" /> |
|:---:|:---:|:---:|:---:|:---:|
| `l298n-motor-driver` | `gear-motor-tt` | `tire-tt` | `encoder-disc-tt` | `sensor-shield-v5` |

## Goal

Understand how the dual H-bridge **`l298n-motor-driver`** controls both **direction** (`IN1..IN4`) and **PWM speed** (`ENA`, `ENB`) of your yellow `gear-motor-tt` geared DC motors, learn how **`encoder-disc-tt`** pairs with `optical-break` (Lesson 12) for wheel odometry, see how **`sensor-shield-v5`** breaks out clean `S / V / G` 3-pin headers on top of Arduino Uno, and run a safe elevated bench test using our conflict-free Kit 03 pin map.

## Success criteria

- [ ] You understand all 6 `l298n-motor-driver` logic pins (`ENA`, `IN1`, `IN2`, `IN3`, `IN4`, `ENB`), the `ENA`/`ENB` jumper removal for PWM speed control, and the `5V-EN` regulator jumper (`7–12 V` vs `>12 V`).
- [ ] You **ALWAYS tie battery `GND`, L298N `GND`, and Uno `GND` together**, and elevate wheels off the desk during tests!
- [ ] Both motor channels spin cleanly forward, ramp speed via PWM, reverse, and brake using the exact conflict-free Kit 03 pin map (`ENA=D5`, `ENB=D6`, `IN1/2=D4/D7`, `IN3/4=D8/D12`).

## Parts

| Preview | Qty | Name | `parts.yaml` id |
|---------|-------|--------|-------------------|
| <img src="../../../inventory/images/arduino-uno-r3.jpg" width="48" alt="arduino-uno-r3" /> | 1 | Arduino Uno R3 | `arduino-uno-r3` |
| <img src="../../../inventory/images/l298n-motor-driver.jpg" width="48" alt="l298n-motor-driver" /> | 1 | L298N dual H-bridge motor driver | `l298n-motor-driver` |
| <img src="../../../inventory/images/gear-motor-tt.jpg" width="48" alt="gear-motor-tt" /> <img src="../../../inventory/images/tire-tt.jpg" width="48" alt="tire-tt" /> | 2 | Yellow TT geared DC motors + wheels/tires + optional slotted encoder discs | `gear-motor-tt`, `tire-tt`, `encoder-disc-tt` |
| <img src="../../../inventory/images/battery-holder-4aa.jpg" width="48" alt="battery-holder-4aa" /> <img src="../../../inventory/images/battery-holder.jpg" width="48" alt="battery-holder" /> | 1 | 6–9 V motor battery pack *(4× AA or 2S Li-ion — never power TT motors from Uno USB!)* | `battery-holder-4aa` (or `battery-holder`) |
| <img src="../../../inventory/images/sensor-shield-v5.jpg" width="48" alt="sensor-shield-v5" /> | 1 | *(Optional breakout)* Sensor Shield V5 (plugs directly onto Uno) | `sensor-shield-v5` |
| <img src="../../../inventory/images/jumper-wires.jpg" width="48" alt="jumper-wires" /> | 1 | Jumper wires | `jumper-wires` |

## Prerequisites

- [04 — Power boards & buck converters](04-power-boards-and-buck.md)
- [06 — Transistors & DC motors](06-transistors-and-dc-motors.md)

## Concepts

### 1. `l298n-motor-driver` — Dual H-Bridge Control
- **Two channels:** Channel A (`OUT1`/`OUT2`, controlled by `ENA`, `IN1`, `IN2`) and Channel B (`OUT3`/`OUT4`, controlled by `ENB`, `IN3`, `IN4`). In a 4WD car, wire both left motors in parallel to `OUT1/2` and both right motors in parallel to `OUT3/4`.
- **H-Bridge direction truth table (Channel A):**
  - `IN1=HIGH, IN2=LOW` → **Forward**
  - `IN1=LOW, IN2=HIGH` → **Reverse**
  - `IN1=LOW, IN2=LOW` → **Coast stop** | `IN1=HIGH, IN2=HIGH` → **Active brake**
- **PWM speed (`ENA` / `ENB`):** pull off the tiny plastic shunt jumpers on `ENA` and `ENB`, and connect them to Uno hardware PWM pins **`D5` and `D6`** (keeping `D9`/`D10` free for `Servo.h`!).
- **~1.8–2.5 V internal voltage drop:** L298N uses bipolar Darlington transistors, so a 6 V battery delivers ~4 V to the TT motors — start PWM above ~`130/255` so motors overcome static friction!
- **Power terminals (`VMS/+12V`, `GND`, `+5V`):** feed `6–12 V` battery to `VMS`. With the **`5V-EN` jumper installed** (valid for `7–12 V`), the onboard 78M05 regulator supplies logic power (and can output 5 V, though keep Uno + sensors clean via USB or separate regulated 5 V).

### 2. `gear-motor-tt`, `tire-tt`, `encoder-disc-tt` & `sensor-shield-v5`
- **`gear-motor-tt` + `tire-tt`:** 1:48 yellow plastic gearbox (~200 RPM @ 6 V, ~150–250 mA running, up to ~800 mA stall). Press `tire-tt` onto the flat D-shaft gently without bending the gearbox.
- **`encoder-disc-tt`:** 20-slot black optical disc presses onto the **rear** stub shaft of `gear-motor-tt`. Mount `optical-break` (Lesson 12) straddling the disc to count wheel ticks (20 ticks/rev) for straight driving & distance measurement!
- **`sensor-shield-v5`:** stacks on top of Arduino Uno and gives **every single digital & analog pin** its own dedicated 3-pin **`S` (Signal), `V` (5 V), `G` (GND)** header plus dedicated I2C, UART, and servo power terminals (**remove the `SEL` jumper** if feeding external 5 V into the blue terminal block so it never back-feeds Uno USB!).

## Wiring

![L298N Dual H-Bridge & TT Gear Motors Wiring Schematic](../images/wiring/29-l298n-tt-motors-and-shield.jpg)

| Arduino Uno *(or `sensor-shield-v5`)* | `l298n-motor-driver` | Function |
|---------------------------------------|----------------------|----------|
| `D5` (`~PWM`) | `ENA` *(jumper removed!)* | Left motor speed (`0–255`) |
| `D4` / `D7` | `IN1` / `IN2` | Left motor direction |
| `D6` (`~PWM`) | `ENB` *(jumper removed!)* | Right motor speed (`0–255`) |
| `D8` / `D12` | `IN3` / `IN4` | Right motor direction |
| **`GND`** | **`GND`** + Battery `−` | **Mandatory common ground!** |
| *(Battery `+` 6–9 V)* | **`VMS` (`+12V`)** | Motor power supply |
| *(Motors)* | `OUT1/2` = Left `gear-motor-tt`, `OUT3/4` = Right `gear-motor-tt` | Swap 2 motor wires if one side runs backwards |

## Electrical schematic

![Electrical schematic — Lesson 29 — L298N Motor Driver, TT Gear Motors & Sensor Shield V5](../images/schematics/29-l298n-tt-motors-and-shield.png)

## Minimal sketch (conflict-free Kit 03 bench test — wheels elevated!)

```cpp
// Lesson 29 - L298N dual TT motor bench test (Kit 03 conflict-free pin map)
// ALWAYS prop wheels off the desk before powering the battery!
constexpr uint8_t ENA = 5;  // PWM Left
constexpr uint8_t IN1 = 4;
constexpr uint8_t IN2 = 7;
constexpr uint8_t ENB = 6;  // PWM Right
constexpr uint8_t IN3 = 8;
constexpr uint8_t IN4 = 12;

void driveMotors(int leftSpeed, int rightSpeed) {
  // Speed range: -255 (full reverse) .. 0 (stop) .. +255 (full forward)
  digitalWrite(IN1, leftSpeed > 0);
  digitalWrite(IN2, leftSpeed < 0);
  analogWrite(ENA, abs(leftSpeed));

  digitalWrite(IN3, rightSpeed > 0);
  digitalWrite(IN4, rightSpeed < 0);
  analogWrite(ENB, abs(rightSpeed));
}

void setup() {
  Serial.begin(9600);
  const uint8_t pins[] = { ENA, IN1, IN2, ENB, IN3, IN4 };
  for (uint8_t p : pins) pinMode(p, OUTPUT);
  driveMotors(0, 0);
  Serial.println("L298N bench test starting in 2 s (keep wheels lifted!)...");
  delay(2000);
}

void loop() {
  Serial.println("Forward (PWM 170)");   driveMotors( 170,  170); delay(1500);
  Serial.println("Stop");                driveMotors(   0,    0); delay(800);
  Serial.println("Reverse (PWM 170)");   driveMotors(-170, -170); delay(1500);
  Serial.println("Spin Right (PWM 170)");driveMotors( 170, -170); delay(1000);
  Serial.println("Stop");                driveMotors(   0,    0); delay(2000);
}
```

## Common mistakes

- **Missing common `GND`** between Uno and L298N: motors twitch erratically or refuse to spin at all!
- **Leaving the plastic jumpers on `ENA`/`ENB`** while wiring `D5`/`D6`: shorts Uno PWM pins directly to +5 V — ALWAYS pull those two jumpers off first!
- **Motors humming without moving at `PWM = 80`:** L298N loses ~2 V across its transistors; test at `PWM = 160–200` with fresh batteries.

## Verify

1. With wheels propped off the desk, both motors spin forward (1.5 s), pause, spin backward (1.5 s), and pivot right (1 s).
2. If one wheel spins opposite to the other during "Forward", simply swap its two wires at `OUT1/OUT2` (or `OUT3/OUT4`).

## Next

1. [30 — ESP32 DevKit: 3.3 V rules, GPIO map & Wi-Fi web control](30-esp32-devkit-wireless.md) — your final step into 32-bit Wi-Fi/BLE embedded systems!

---

### See also

Full 10-lesson robotics course built on these exact parts and pins: [Kit 03 — 4WD Smart Robot Car (EN)](../../kit-03-4wd/en/README.md).

---

**Also available in:** [Polski](../pl/29-l298n-tt-motors-and-shield.md)
