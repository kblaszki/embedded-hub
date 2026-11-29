# Lesson 04 — 4WD Differential Drive & PWM Speed Control

**Source:** [4WD Kit (AliExpress)](https://pl.aliexpress.com/item/1005006682320516.html) · **Also available in:** [Polski](../pl/04-4wd-drive-and-pwm.md)

## Goal

Unlock variable motor speed by wiring L298N `ENA` and `ENB` to Arduino Uno PWM pins (`D5` and `D6`), master differential steering (forward, reverse, pivot turns, smooth arc turns), calibrate straight-line drift, and take your car off the stand for its **first real floor drive**.

## Success criteria

- [ ] You understand how differential steering turns a 4WD car without a mechanical steering rack.
- [ ] You removed the `ENA` and `ENB` jumpers on the L298N and wired them to `D5` and `D6` (Timer0 PWM — zero conflict with `Servo.h`!).
- [ ] You found your motors' minimum starting PWM (deadzone) and tuned `LEFT_TRIM` / `RIGHT_TRIM` so the car drives straight.
- [ ] Your car performs controlled forward, reverse, pivot, and gentle arc maneuvers safely on the floor.

## Parts

| Qty | Part | `parts.yaml` id | Notes |
|-----|------|-----------------|-------|
| 1 | Assembled car from Lesson 03 | `arduino-uno-r3`, `sensor-shield-v5`, `l298n-motor-driver`, `gear-motor-tt`, `battery-holder-4aa` | Already wired for `IN1–IN4` |
| 2 | Additional F–F jumper wires | `jumper-wires` | For `ENA → D5` and `ENB → D6` |
| 1 | (Recommended for floor test) 9 V battery + snap | `battery-snap-9v` | From Kit 01 — powers Uno `VIN`/barrel jack cleanly without USB! |

## Prerequisites

- [Lesson 03 — Arduino Sensor Shield V5.0](03-sensor-shield-v5.md)

## How differential steering & PWM speed control work

### 1. Differential Steering (Skid-Steer 4WD)
Unlike a regular car with pivoting front wheels, your 4WD robot has four fixed parallel wheels. It steers like a tracked tank:
- **Forward / Reverse:** both sides spin at the same speed in the same direction.
- **Pivot Turn (spin in place):** Left side spins backward while Right side spins forward (turns Left), or vice versa. Notice that 4WD tires skid slightly sideways during a pivot — this requires **more torque** (higher PWM) than driving straight!
- **Smooth Arc Turn (requires PWM!):** both sides spin forward, but one side spins slower than the other (e.g. Left = 200, Right = 110 → smooth curve right). This is essential for smooth line following in Lesson 08!

![Differential Steering Vectors & PWM Duty Cycle Waveforms](../images/04-differential-steering-pwm.svg)

### 2. How PWM (`analogWrite`) Controls Motor Speed
Arduino GPIO pins are digital — they can only output **0 V (`LOW`)** or **5 V (`HIGH`)**, never "2.5 V." To slow down a DC motor, `analogWrite(pin, value)` (`0`–`255`) rapidly switches `ENA`/`ENB` ON and OFF at **~980 Hz** (on Timer0 pins `D5` and `D6`):
- `0` = 0% duty cycle → motor OFF (coasts).
- `128` ≈ 50% duty cycle → motor averages ~50% effective voltage.
- `255` = 100% duty cycle → identical to having the `ENA`/`ENB` jumper installed.

### 3. Why `D5` and `D6` (Timer0)?
Arduino Uno has 6 PWM pins split across 3 hardware timers:
- **Timer0 (`D5`, `D6`):** ~980 Hz PWM — **stays completely unaffected** when we attach `Servo.h` in Lesson 06!
- **Timer1 (`D9`, `D10`):** hijacked by `Servo.h`! Putting `ENA`/`ENB` here would silently break motor speed control the moment you add the ultrasonic pan servo.
- **Timer2 (`D3`, `D11`):** ~490 Hz PWM — we keep `D3` free as hardware interrupt `INT1` for upgrades!

### 4. The Motor Deadzone & Straight-Line Trim
- **Deadzone:** below `analogWrite(~90–120)` on a 4×AA pack (~4 V after L298N drop), the TT motors will whine softly without enough torque to overcome gearbox + tire friction! **Never leave a motor stalled/whining at low PWM** — it wastes battery as heat. Find your real floor starting threshold (typically `130–160`).
- **Straight-line drift:** cheap TT gearboxes vary by ±10% in speed even from the same factory batch. Adding simple multipliers (`LEFT_TRIM` and `RIGHT_TRIM`, e.g. `1.00` and `0.92`) fixes natural curving in software!

## Wiring update (unlocking PWM)

1. Power OFF (unplug USB, switch battery OFF).
2. **Pull off the two small black plastic jumpers** sitting on `ENA` and `ENB` on the L298N (save them in your kit bag!).
3. Wire the two exposed **signal pins** (the outer pin of each 2-pin pair — check the silkscreen `ENA` / `ENB`; the inner pin behind it is just a `5V` rail pin!) to the Sensor Shield:

| L298N pin | Sensor Shield V5 pin | Row | Function |
|-----------|----------------------|-----|----------|
| `ENA` | **`D5`** (PWM) | **`S`** | Left motor pair speed (`0–255`) |
| `ENB` | **`D6`** (PWM) | **`S`** | Right motor pair speed (`0–255`) |
| `IN1` / `IN2` | `D4` / `D7` | `S` | Unchanged from Lesson 03 |
| `IN3` / `IN4` | `D8` / `D12` | `S` | Unchanged from Lesson 03 |
| `GND` | Any `G` pin | `G` | Unchanged (mandatory common GND) |

> **Warning on `ENA`/`ENB` 2-pin header:** only ONE pin of the 2-pin `ENA` header is the actual `ENA` input — the other pin is connected directly to `+5V`! Connecting Arduino `D5` to the `+5V` pin by mistake creates a short circuit when `D5` writes `LOW`! Check the silkscreen carefully: on standard red L298N boards, the **row closest to the edge (in line with `IN1–IN4`)** is `ENA` and `ENB`; the back row is `+5V`.

## Electrical schematic

![Electrical schematic — Lesson 04 — 4WD Differential Drive & PWM Speed Control](../images/schematics/04-drive-pwm-schematic.png)

## Complete 4WD PWM drive sketch

Test **first on a stand (wheels in air)** via USB, then move to a clear floor using a standalone Uno logic power supply (e.g. `battery-snap-9v` into the Uno DC barrel jack + 4×AA on L298N `VMS`).

```cpp
// Lesson 04 - 4WD Differential Drive & PWM Speed Control
// Conflict-free pin map (ENA/ENB jumpers REMOVED -> D5 / D6)
const int ENA = 5;   // Left PWM  (Timer0)
const int IN1 = 4;
const int IN2 = 7;

const int ENB = 6;   // Right PWM (Timer0)
const int IN3 = 8;
const int IN4 = 12;

// Tune these (0.70 .. 1.00) if your car drifts left or right when driving straight
const float LEFT_TRIM  = 1.00;
const float RIGHT_TRIM = 1.00;

// Signed speed per side: -255 (full reverse) .. 0 (brake) .. +255 (full forward)
void setMotors(int leftSpeed, int rightSpeed) {
  leftSpeed  = constrain((int)(leftSpeed  * LEFT_TRIM),  -255, 255);
  rightSpeed = constrain((int)(rightSpeed * RIGHT_TRIM), -255, 255);

  // Left channel A
  if (leftSpeed > 0) {
    digitalWrite(IN1, HIGH); digitalWrite(IN2, LOW);
    analogWrite(ENA, leftSpeed);
  } else if (leftSpeed < 0) {
    digitalWrite(IN1, LOW);  digitalWrite(IN2, HIGH);
    analogWrite(ENA, -leftSpeed);
  } else {
    digitalWrite(IN1, LOW);  digitalWrite(IN2, LOW);
    analogWrite(ENA, 255); // Fast active brake
  }

  // Right channel B
  if (rightSpeed > 0) {
    digitalWrite(IN3, HIGH); digitalWrite(IN4, LOW);
    analogWrite(ENB, rightSpeed);
  } else if (rightSpeed < 0) {
    digitalWrite(IN3, LOW);  digitalWrite(IN4, HIGH);
    analogWrite(ENB, -rightSpeed);
  } else {
    digitalWrite(IN3, LOW);  digitalWrite(IN4, LOW);
    analogWrite(ENB, 255); // Fast active brake
  }
}

void stopBrake() { setMotors(0, 0); }

void setup() {
  Serial.begin(9600);
  pinMode(ENA, OUTPUT); pinMode(IN1, OUTPUT); pinMode(IN2, OUTPUT);
  pinMode(ENB, OUTPUT); pinMode(IN3, OUTPUT); pinMode(IN4, OUTPUT);
  stopBrake();
  Serial.println("4WD PWM demo starting in 3 s...");
  delay(3000); // Gives you 3 seconds to place the car on the floor!
}

void loop() {
  // 1. Controlled cruise forward (~70% PWM)
  Serial.println("Forward (180)");
  setMotors(180, 180);
  delay(1200);
  stopBrake(); delay(500);

  // 2. Smooth arc turn right (left faster than right)
  Serial.println("Arc Right (210 / 120)");
  setMotors(210, 120);
  delay(1000);
  stopBrake(); delay(500);

  // 3. Pivot left in place (needs slightly higher PWM for 4WD tire scrub)
  Serial.println("Pivot Left (-210 / +210)");
  setMotors(-210, 210);
  delay(600);
  stopBrake(); delay(500);

  // 4. Reverse gently
  Serial.println("Reverse (-170)");
  setMotors(-170, -170);
  delay(1000);
  stopBrake(); delay(3000);
}
```

## Floor test safety & calibration tips

1. **Startup countdown (`delay(3000)`):** gives you time to switch on the battery and set the car down cleanly before the wheels spin.
2. **Smooth floor vs carpet:** 4WD skid-steering needs much higher torque on carpet than on wood/tile. Start on a smooth hard floor while using 4×AA.
3. **Tuning straight driving:** if the car curves slightly to the **right**, the left wheels are spinning faster — lower `LEFT_TRIM` (e.g. `0.90`) and re-test!
4. **Emergency stop:** lift the car gently by the upper deck and flip the battery switch OFF.

## Common mistakes

- **Uno restarts or USB disconnects the moment `ENA`/`ENB` is plugged in:** you plugged `D5` or `D6` onto the `+5V` pin behind `ENA`/`ENB` instead of the actual `ENA`/`ENB` pin! Unplug immediately and move the jumper one pin closer to the edge (aligned with `IN1–IN4`).
- **Motors whine at `140` on the floor without moving:** batteries are sagging or carpet friction is too high — raise speed to `180–210` or install fresh alkaline AA cells (or upgrade to 2S Li-ion in Lesson 09).
- **Forgetting to unplug USB before setting car on the floor:** use a separate 9 V battery (`battery-snap-9v` from Kit 01) on the Uno DC jack for cordless floor runs!

## Verify

- [ ] On the stand, wheels noticeably spin slower at `150` than at `255`.
- [ ] On a clear floor, the car drives forward, curves in a smooth arc, pivots in place, and reverses cleanly.
- [ ] `LEFT_TRIM` / `RIGHT_TRIM` are tuned so a 1-meter forward run stays reasonably straight.

## Next

[Lesson 05 — HC-SR04 ultrasonic distance](05-ultrasonic-distance.md)
