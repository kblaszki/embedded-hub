# Lesson 07 — Avoiding obstacles

**Source:** [4WD Kit (AliExpress)](https://pl.aliexpress.com/item/1005006682320516.html) · **Also in:** [Polski](../pl/07-obstacle-avoidance.md)

## Goal

Join the drive from lesson 04 and the head from lesson 06. Drive, and when the front is under 25 cm, stop, look left and right, and turn toward the larger reading. The wiring does not change.

## Success criteria

- [ ] In the air, a hand in front stops the wheels, the head looks aside, and the wheels spin toward the empty side.
- [ ] On the floor a cardboard box stops the car before it hits.
- [ ] When both sides are close, the car spins in place instead of pushing the wall.
- [ ] The holder switch is in reach for the first run.

## Parts

The lesson 06 robot. Nothing new is added: `gear-motor-tt`, `l298n-motor-driver`, `servo-sg90`, `ultrasonic-hcsr04`, `sensor-shield-v5`, `battery-holder-4aa`.

## Basic information

The loop is short. Measure the front at 90°. Far: drive. Near: stop, measure 60° and 120°, turn toward the larger number for half a second, return the head to 90°. Treat a missing echo as far, not as zero. Zero would turn you into the empty air or into the wall, depending on the sign.

## Technical specification

| Threshold | Start | Why |
| --- | --- | --- |
| stop | 25 cm | a box, not a curtain |
| turn | 500 ms at `CRUISE` | shorter and the car stays parallel to the wall |
| scan | 60° and 120° | 0° and 180° hit the servo stop |

Copy `LEFT_TRIM` and `RIGHT_TRIM` from lesson 04. Do not guess them again here.

## Construction and pinout

Nothing new. The lesson 06 drawing is this robot.

![Same wiring as lesson 06](../images/06-servo-pan-wiring.svg)

## How it works, step by step

1. Wheels in the air. USB, then the holder.
2. A hand straight ahead stops the wheels. A hand on the left during the scan should send the turn to the right.
3. Off the box. One box on an empty floor. Hand on the switch.
4. If it stops late, raise the threshold to 35. If it spins in the middle of the room, lower the threshold or lengthen the turn. Do not raise `CRUISE` as the first fix.
5. A curtain returns no echo and the car drives on. That is the sensor, not a missing ground.

## Wiring

| Function | Pin |
| --- | --- |
| wheels | as in lesson 04 |
| servo | `D9` |
| TRIG / ECHO | `D10` / `D11` |

## Sample code

```cpp
#include <Servo.h>

const int ENA = 5, IN1 = 4, IN2 = 7;
const int ENB = 6, IN3 = 8, IN4 = 12;
const int SERVO_PIN = 9, TRIG_PIN = 10, ECHO_PIN = 11;
const int CRUISE = 165;
const float STOP_CM = 25.0f;
float LEFT_TRIM = 1.00f;
float RIGHT_TRIM = 1.00f;
Servo head;

void drive(int left, int right) {
  left = constrain((int)(left * LEFT_TRIM), -255, 255);
  right = constrain((int)(right * RIGHT_TRIM), -255, 255);
  digitalWrite(IN1, left >= 0 ? HIGH : LOW);
  digitalWrite(IN2, left >= 0 ? LOW : HIGH);
  digitalWrite(IN3, right >= 0 ? HIGH : LOW);
  digitalWrite(IN4, right >= 0 ? LOW : HIGH);
  analogWrite(ENA, abs(left));
  analogWrite(ENB, abs(right));
}

float readCm() {
  digitalWrite(TRIG_PIN, LOW);
  delayMicroseconds(2);
  digitalWrite(TRIG_PIN, HIGH);
  delayMicroseconds(10);
  digitalWrite(TRIG_PIN, LOW);
  unsigned long us = pulseIn(ECHO_PIN, HIGH, 30000UL);
  if (us == 0) return 400.0f;
  return us / 58.2f;
}

float look(int angle) {
  head.write(angle);
  delay(250);
  float cm = readCm();
  delay(60);
  return cm;
}

void setup() {
  pinMode(ENA, OUTPUT);
  pinMode(ENB, OUTPUT);
  pinMode(IN1, OUTPUT);
  pinMode(IN2, OUTPUT);
  pinMode(IN3, OUTPUT);
  pinMode(IN4, OUTPUT);
  pinMode(TRIG_PIN, OUTPUT);
  pinMode(ECHO_PIN, INPUT);
  head.attach(SERVO_PIN);
  head.write(90);
  drive(0, 0);
  delay(500);
}

void loop() {
  float front = look(90);
  if (front > STOP_CM) {
    drive(CRUISE, CRUISE);
    return;
  }
  drive(0, 0);
  float left = look(60);
  float right = look(120);
  head.write(90);
  if (left < STOP_CM && right < STOP_CM) {
    drive(-CRUISE, CRUISE);
    delay(700);
  } else if (left > right) {
    drive(-CRUISE, CRUISE);
    delay(500);
  } else {
    drive(CRUISE, -CRUISE);
    delay(500);
  }
  drive(0, 0);
}
```

`readCm` turns a missing echo into 400, which means “far”. In lesson 05 a missing echo was a line to print. Here an empty room means “drive”.

## What can damage the hardware

- A first run on the desk. This sketch starts by itself. Box, then floor.
- Lifting the car by a wheel that is still turning. A finger meets the gearbox, and the bridge sees a stall and heats.
- A box against the sensor, closer than 2 cm. The HC-SR04 lies and the car does not stop. 25 cm is above that dead zone, as long as the head does not start inside the box.
- Pushing the horn because the scan “does not look where you want”. Change the angles in the sketch.

## Verify

- [ ] A hand in the air stops the wheels inside a second.
- [ ] A box on the floor ends in a turn, not a push.
- [ ] After a minute you can touch the heatsink.

## Next

[Lesson 08 — The line](08-line-following.md)
