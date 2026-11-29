# Lesson 07 — Autonomous Obstacle Avoidance

**Source:** [4WD Kit (AliExpress)](https://pl.aliexpress.com/item/1005006682320516.html) · **Also available in:** [Polski](../pl/07-obstacle-avoidance.md)

## Goal

Combine everything built in Lessons 01–06 — 4WD PWM drive (`D5`/`D6` + `D4/D7/D8/D12`), HC-SR04 sonar (`D10`/`D11`), and SG90 pan head (`D9`) — into a complete autonomous obstacle-avoiding robot with clean state logic, dead-end escape, and smooth speed control.

## Success criteria

- [ ] You understand the **Sense → Decide → Act** finite state machine (FSM) and why scanning happens **only while stopped**.
- [ ] Both PWM motor speed control (`D5`/`D6`) and `Servo.h` (`D9`) work smoothly together with zero Timer1 conflict!
- [ ] The car cruises forward at controlled speed, brakes cleanly before a box or wall, looks left and right, turns toward the clearer side, and backs out of dead ends.

## Parts

Full car assembled through Lesson 06:
- `arduino-uno-r3`, `sensor-shield-v5`, `l298n-motor-driver`, 4× `gear-motor-tt`, 4× `tire-tt`, `chassis-acrylic-4wd`, `ultrasonic-hcsr04`, `servo-sg90`, `mounting-bracket-set-4wd`, `battery-holder-4aa`, `jumper-wires`.
- Recommended for cordless floor runs: `battery-snap-9v` + 9 V battery on Uno DC jack (so motor current spikes on the 4×AA pack never reset the Uno or SG90!).

## Prerequisites

- [Lesson 04 — 4WD drive & PWM speed control](04-4wd-drive-and-pwm.md)
- [Lesson 06 — SG90 servo ultrasonic pan](06-servo-ultrasonic-pan.md)

## How autonomous obstacle avoidance works

![Obstacle Avoidance & Line Following Autonomy Modes](../images/kit-03-4wd-autonomy-scenarios.jpg)

![Top-Down Scan Geometry & Decision Loop](../images/07-obstacle-avoidance-scan.svg)

### Finite State Machine (Sense → Decide → Act)

```mermaid
stateDiagram-v2
  [*] --> CRUISE_FWD
  CRUISE_FWD --> BRAKE_AND_BACKUP : frontCm <= STOP_DIST_CM
  CRUISE_FWD --> CRUISE_FWD : frontCm > STOP_DIST_CM
  BRAKE_AND_BACKUP --> SCAN_SIDES : backed up 180 ms
  SCAN_SIDES --> ESCAPE_180 : leftCm < STOP_DIST_CM && rightCm < STOP_DIST_CM
  SCAN_SIDES --> TURN_LEFT : leftCm >= rightCm
  SCAN_SIDES --> TURN_RIGHT : rightCm > leftCm
  ESCAPE_180 --> CRUISE_FWD : turned ~180 deg
  TURN_LEFT --> CRUISE_FWD : turned ~75-90 deg
  TURN_RIGHT --> CRUISE_FWD : turned ~75-90 deg
```

### Key engineering decisions inside this sketch
1. **Why stop BEFORE scanning?** Moving while panning smears the ultrasonic beam and causes the car to hit the wall before the servo finishes turning 60°. Stopping + taking a brief 180 ms step backward also gives the front corners clearance to pivot cleanly!
2. **Why single fast pings while cruising, but median-of-3 while scanning?** While driving forward you want a fast reaction (~65 ms loop). Once stopped, you have time to take 3 median-filtered readings on Left and Right so one stray echo never steers you into a box.
3. **Why does dead-end escape matter?** Without checking `left < STOP_DIST_CM && right < STOP_DIST_CM`, a robot stuck in a corner oscillates left–right forever. Reversing briefly and pivoting ~180° breaks it out reliably!
4. **Zero Timer1 conflict in action:** Because our master pin map puts `ENA`/`ENB` on `D5`/`D6` (Timer0) and `Servo` on `D9` (Timer1), `analogWrite(ENA, CRUISE_PWM)` works seamlessly while `pan.attach(9)` is active!

## Wiring check (same as Lessons 04–06)

| Subsystem | Pins on Sensor Shield V5 |
|-----------|--------------------------|
| L298N Left (`ENA`, `IN1`, `IN2`) | `D5` (PWM), `D4`, `D7` (`S` pins) |
| L298N Right (`ENB`, `IN3`, `IN4`) | `D6` (PWM), `D8`, `D12` (`S` pins) |
| SG90 Pan Servo | `D9` (`G–V–S`) |
| HC-SR04 (`TRIG`, `ECHO`) | `D10`, `D11` (`G–V–S`) |
| Common GND | L298N `GND` ↔ 4×AA `−` ↔ Shield `G` |

## Electrical schematic

![Electrical schematic — Lesson 07 — Autonomous Obstacle Avoidance](../images/schematics/07-obstacle-avoidance-schematic.png)

## Complete obstacle avoidance sketch

First test on a **bench stand** (wave your hand in front of the HC-SR04 to watch the wheels stop, head scan left/right, and wheels pivot toward the clearer hand!). Then run on a clear floor with solid flat cardboard boxes.

```cpp
// Lesson 07 - Autonomous 4WD Obstacle Avoidance (PWM + Pan + Dead-End Escape)
// Conflict-free pin map: ENA=5, IN1=4, IN2=7, ENB=6, IN3=8, IN4=12, Servo=9, TRIG=10, ECHO=11
#include <Servo.h>

// --- Motor pins ---
const int ENA = 5, IN1 = 4, IN2 = 7;
const int ENB = 6, IN3 = 8, IN4 = 12;

// --- Sensor & servo pins ---
const int SERVO_PIN = 9;
const int TRIG_PIN  = 10;
const int ECHO_PIN  = 11;

// --- Tunable constants for your floor & battery voltage ---
const float LEFT_TRIM   = 1.00;
const float RIGHT_TRIM  = 1.00;
const int   CRUISE_PWM  = 165;  // Smooth indoor cruising speed (0..255)
const int   TURN_PWM    = 210;  // Higher torque for 4WD skid-steer pivot
const int   STOP_DIST_CM = 28;  // Trigger obstacle avoidance at <= 28 cm
const int   TURN_MS     = 420;  // ~75-90 deg turn (tune for your floor!)
const int   UTURN_MS    = 820;  // ~180 deg dead-end escape

const int ANGLE_RIGHT  = 30;
const int ANGLE_CENTER = 90;
const int ANGLE_LEFT   = 150;

Servo pan;

void setMotors(int leftSpeed, int rightSpeed) {
  leftSpeed  = constrain((int)(leftSpeed  * LEFT_TRIM),  -255, 255);
  rightSpeed = constrain((int)(rightSpeed * RIGHT_TRIM), -255, 255);

  if (leftSpeed > 0)       { digitalWrite(IN1, HIGH); digitalWrite(IN2, LOW);  analogWrite(ENA, leftSpeed);  }
  else if (leftSpeed < 0)  { digitalWrite(IN1, LOW);  digitalWrite(IN2, HIGH); analogWrite(ENA, -leftSpeed); }
  else                     { digitalWrite(IN1, LOW);  digitalWrite(IN2, LOW);  analogWrite(ENA, 255);        }

  if (rightSpeed > 0)      { digitalWrite(IN3, HIGH); digitalWrite(IN4, LOW);  analogWrite(ENB, rightSpeed); }
  else if (rightSpeed < 0) { digitalWrite(IN3, LOW);  digitalWrite(IN4, HIGH); analogWrite(ENB, -rightSpeed);}
  else                     { digitalWrite(IN3, LOW);  digitalWrite(IN4, LOW);  analogWrite(ENB, 255);        }
}

void stopBrake() { setMotors(0, 0); }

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

long lookAt(int angle) {
  pan.write(angle);
  delay(350);
  return readDistanceMedianCm();
}

void setup() {
  Serial.begin(9600);
  pinMode(ENA, OUTPUT); pinMode(IN1, OUTPUT); pinMode(IN2, OUTPUT);
  pinMode(ENB, OUTPUT); pinMode(IN3, OUTPUT); pinMode(IN4, OUTPUT);
  pinMode(TRIG_PIN, OUTPUT);
  pinMode(ECHO_PIN, INPUT);
  digitalWrite(TRIG_PIN, LOW);

  stopBrake();
  pan.attach(SERVO_PIN);
  pan.write(ANGLE_CENTER);
  delay(2500); // Time to set car down safely
}

void loop() {
  long frontCm = pingOnceCm();

  if (frontCm > STOP_DIST_CM) {
    setMotors(CRUISE_PWM, CRUISE_PWM);
    delay(65); // Respect HC-SR04 >= 60 ms ping interval!
    return;
  }

  // Confirm obstacle with one quick double-check to ignore a single stray echo
  delay(60);
  if (pingOnceCm() > STOP_DIST_CM) {
    return;
  }

  // 1. Brake & back up slightly for turn clearance
  stopBrake();
  delay(120);
  setMotors(-CRUISE_PWM, -CRUISE_PWM);
  delay(180);
  stopBrake();
  delay(120);

  // 2. Scan left & right while stationary
  long leftCm  = lookAt(ANGLE_LEFT);
  long rightCm = lookAt(ANGLE_RIGHT);
  pan.write(ANGLE_CENTER);
  delay(250);

  // 3. Decide & execute turn
  if (leftCm <= STOP_DIST_CM && rightCm <= STOP_DIST_CM) {
    // Dead-end: reverse a bit more and do a 180-degree escape
    setMotors(-CRUISE_PWM, -CRUISE_PWM);
    delay(300);
    setMotors(-TURN_PWM, TURN_PWM);
    delay(UTURN_MS);
  } else if (leftCm >= rightCm) {
    setMotors(-TURN_PWM, TURN_PWM); // Pivot Left
    delay(TURN_MS);
  } else {
    setMotors(TURN_PWM, -TURN_PWM); // Pivot Right
    delay(TURN_MS);
  }

  stopBrake();
  delay(150);
}
```

## Tuning & safety checklist

- **If the car hits boxes before stopping:** increase `STOP_DIST_CM` (e.g. `32–35`) or lower `CRUISE_PWM` (e.g. `145`).
- **If turns are too shallow or spin too far:** adjust `TURN_MS` (longer on carpet / weaker batteries, shorter on smooth tile / fresh batteries).
- **If the car resets right when the servo moves after braking:** power sag! Ensure Uno has its own 9 V battery on the barrel jack (or jump to the `buck-mp1584` power upgrade in Lesson 09).
- **Watch out for chair legs and angled furniture:** remember Lesson 05 — thin legs (<3 cm wide) or soft curtains can slip past a single ultrasonic beam!

## Verify

- [ ] On the stand, placing a hand within 25 cm stops the wheels, sweeps left & right, and spins the wheels to turn away from the closer side.
- [ ] On the floor with cardboard boxes, the car approaches smoothly, stops ~25–30 cm away, scans, and steers into the open path.
- [ ] Trapped in a U-shaped box corner (both left & right blocked), the car backs up and executes a 180° escape!

## Next

[Lesson 08 — 3-sensor IR line following](08-line-following.md)
