# Lesson 06 — SG90 Micro Servo & Ultrasonic Pan Head

**Source:** [4WD Kit (AliExpress)](https://pl.aliexpress.com/item/1005006682320516.html) · **Also available in:** [Polski](../pl/06-servo-ultrasonic-pan.md)

## Goal

Understand how a hobby servo works internally (closed-loop potentiometer + 50 Hz pulse-width control), mechanically center the SG90 at 90° **before** bolting on the ultrasonic bracket, wire it to `D9` on Sensor Shield V5, and sweep the HC-SR04 head left, center, and right while printing live distances.

## Success criteria

- [ ] You can explain how servo PWM (50 Hz pulse width 1.0–2.0 ms = angle) differs from motor speed PWM (duty cycle = speed).
- [ ] You understand why `Servo.h` on Arduino Uno uses **Timer1** (disabling `analogWrite()` on `D9`/`D10`) — and why placing the servo on `D9` leaves motor PWM on `D5`/`D6` untouched.
- [ ] You centered the SG90 shaft electrically to `90°` **before** screwing on the pan bracket, so `90°` points straight ahead, `150°` looks left, and `30°` looks right.
- [ ] The sensor head rotates smoothly without buzzing at end-stops or resetting the Arduino.

## Parts

| Qty | Part | `parts.yaml` id | Notes |
|-----|------|-----------------|-------|
| 1 | Uno + Sensor Shield V5 + HC-SR04 | `arduino-uno-r3`, `sensor-shield-v5`, `ultrasonic-hcsr04` | From Lesson 05 (`TRIG=D10`, `ECHO=D11`) |
| 1 | Micro servo 9 g (SG90) | `servo-sg90` | 3-pin cable: Brown (`G`), Red (`V`), Orange (`S`) |
| 1 | Pan/ultrasonic mounting bracket set | `mounting-bracket-set-4wd` | Mounts SG90 at front nose + holds HC-SR04 on horn |

## Prerequisites

- [Lesson 05 — HC-SR04 ultrasonic distance](05-ultrasonic-distance.md)

## How the SG90 micro servo works

Unlike a bare DC motor that spins continuously, an SG90 contains a complete **closed-loop position control system** inside its tiny blue case:
1. A tiny DC motor + high-reduction plastic gear train.
2. A **potentiometer** coupled to the output shaft that constantly measures the real shaft angle.
3. A small **control IC** that compares the incoming pulse width against the potentiometer angle and drives the motor forward/reverse until the error reaches zero.

![SG90 50 Hz PWM Pulse Widths & Top-Down Pan Geometry](../images/06-sg90-pan-pwm-geometry.svg)

### Servo PWM vs Motor PWM (do not confuse them!)
- **Motor PWM (`analogWrite` on `D5`/`D6`):** ~980 Hz; the *percentage of time HIGH* (0–100%) sets speed.
- **Servo PWM (`Servo.h` on `D9`):** fixed **50 Hz** (one pulse every **20 ms**); the exact **pulse duration in milliseconds** sets target angle:
  - `~1.0 ms` → `0°` (hard right)
  - `~1.5 ms` → `90°` (dead center / straight ahead)
  - `~2.0 ms` → `180°` (hard left)

### Electrical ratings & pitfalls to watch out for

| Spec | SG90 typical value | Why it matters |
|------|--------------------|----------------|
| Operating voltage | `4.8 – 6.0 V` (nominal **5.0 V**) | Never connect to >6 V or raw 9 V battery! |
| Idle current | `~10 mA` | Nearly zero when resting unobstructed. |
| Moving current (light load) | `~100 – 250 mA` | Fine from USB / Uno 5 V when moving alone. |
| **Startup / stall spike** | **`500 – 750 mA`** | **If the horn hits a hard stop or twists wires, it can brown-out & reset Arduino!** |
| Plastic gears | Nylon micro gears | **Never force the servo horn by hand** while powered (and avoid forcing it unpowered) — gears strip easily! |

## Signal & power flow

```mermaid
flowchart LR
  UNO["Arduino Uno + Shield V5"] -->|"D9 (S) -> 50 Hz PWM"| SRV["SG90 Pan Servo<br/>servo-sg90"]
  SRV -->|"Rotates bracket 30..150 deg"| US["HC-SR04<br/>ultrasonic-hcsr04"]
  UNO -->|"D10 TRIG / D11 ECHO"| US
```

## Wiring

The SG90 3-pin plug slides straight onto **column `D9`** of the Sensor Shield V5 — **double-check wire colors against the silkscreen (`G`, `V`, `S`) before plugging in!**

| SG90 wire color | Sensor Shield V5 (`D9` column) | Function |
|-----------------|--------------------------------|----------|
| **Brown** (or Black) | **`G`** | Ground (`GND`) |
| **Red** | **`V`** | +5 V power rail |
| **Orange** (or Yellow) | **`S`** | Control signal (`D9`, Timer1 via `Servo.h`) |

Keep HC-SR04 wired as in Lesson 05 (`TRIG` = `D10`, `ECHO` = `D11`, `VCC` = `V`, `GND` = `G`), leaving enough slack in the 4 HC-SR04 jumper wires so the head can rotate ±60° without pulling tight!

## Electrical schematic

![Electrical schematic — Lesson 06 — SG90 Micro Servo & Ultrasonic Pan Head](../images/schematics/06-servo-pan-schematic.png)

## Step 1 (CRITICAL): Mechanically center the servo at 90° BEFORE screwing on the horn!

If you bolt the HC-SR04 bracket onto the SG90 shaft at a random angle and then command `90°`, the servo will whip violently into the chassis and strip its gears or stall! Follow this 3-step ritual **every time** you build with a servo:

1. **Leave the white servo horn and HC-SR04 bracket OFF the shaft.**
2. Plug the SG90 into `D9` (`G–V–S`), upload the sketch below (or comment out `loop()` first), and let `pan.write(90)` move the bare spline to its true center.
3. Unplug USB, press the horn + ultrasonic bracket onto the shaft pointing **dead straight forward**, and secure the tiny center screw!

## Pan & distance scan sketch

Keep the 4×AA motor battery switch **OFF** for this bench test. Open **Serial Monitor at 9600 baud**.

```cpp
// Lesson 06 - SG90 Ultrasonic Pan Scan
// Conflict-free pin map: Servo = D9 (Timer1), HC-SR04 TRIG = D10, ECHO = D11
#include <Servo.h>

const int SERVO_PIN = 9;
const int TRIG_PIN  = 10;
const int ECHO_PIN  = 11;

// Stay well inside mechanical end-stops (30..150 instead of 0..180)
const int ANGLE_RIGHT  = 30;
const int ANGLE_CENTER = 90;
const int ANGLE_LEFT   = 150;

Servo pan;

long pingOnceCm() {
  digitalWrite(TRIG_PIN, LOW);
  delayMicroseconds(2);
  digitalWrite(TRIG_PIN, HIGH);
  delayMicroseconds(10);
  digitalWrite(TRIG_PIN, LOW);
  unsigned long us = pulseIn(ECHO_PIN, HIGH, 30000UL);
  return us ? (long)(us / 58UL) : 999;
}

long readDistanceMedianCm() {
  long a = pingOnceCm(); delay(60);
  long b = pingOnceCm(); delay(60);
  long c = pingOnceCm();
  if ((a <= b && b <= c) || (c <= b && b <= a)) return b;
  if ((b <= a && a <= c) || (c <= a && a <= b)) return a;
  return c;
}

long lookAndMeasure(int angle) {
  pan.write(angle);
  delay(400); // Wait for SG90 to finish moving & settle mechanically
  return readDistanceMedianCm();
}

void setup() {
  Serial.begin(9600);
  pinMode(TRIG_PIN, OUTPUT);
  pinMode(ECHO_PIN, INPUT);
  digitalWrite(TRIG_PIN, LOW);

  pan.attach(SERVO_PIN);
  pan.write(ANGLE_CENTER);
  delay(600);
  Serial.println("SG90 + HC-SR04 pan scan ready.");
}

void loop() {
  long dLeft   = lookAndMeasure(ANGLE_LEFT);
  long dCenter = lookAndMeasure(ANGLE_CENTER);
  long dRight  = lookAndMeasure(ANGLE_RIGHT);

  Serial.print("LEFT (150): ");   Serial.print(dLeft);   Serial.print(" cm  |  ");
  Serial.print("CENTER (90): ");  Serial.print(dCenter); Serial.print(" cm  |  ");
  Serial.print("RIGHT (30): ");   Serial.print(dRight);  Serial.println(" cm");

  delay(800);
}
```

## Common mistakes

- **Plugging the SG90 connector upside down** (Brown on `S`, Orange on `G`): servo stays dead and can get warm — always double-check **Brown = `G`**, **Red = `V`**, **Orange = `S`**.
- **Servo buzzes continuously at `0°` or `180°`:** cheap SG90 clones often have a real physical range of ~15°–165°! Using `30°–150°` avoids slamming into internal plastic stops and keeps current draw low.
- **Arduino resets every time the servo swings quickly:** weak USB hub or low 9 V battery! Plug directly into a PC motherboard USB port for bench tests, or upgrade to a dedicated 5 V buck supply (`buck-mp1584`) into the shield blue terminal (`SEL` OFF) in Lesson 09.
- **Left and Right appear swapped in Serial:** depending on whether your servo mounts upright or upside down, `150°` may point right instead of left. Just swap the constants `ANGLE_LEFT` and `ANGLE_RIGHT`!

## Verify

- [ ] At `90°`, the HC-SR04 eyes point cleanly straight ahead.
- [ ] At `150°` it looks left, at `30°` it looks right, with zero cable tension.
- [ ] Placing your hand on the left side drops ONLY the `LEFT (150)` distance reading.
- [ ] Servo stays quiet (no buzzing/chatter) during the 800 ms pause.

## Next

[Lesson 07 — Autonomous obstacle avoidance](07-obstacle-avoidance.md)
