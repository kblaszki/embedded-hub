# Lesson 7 — Obstacle avoidance

**Source:** [4WD Kit (AliExpress)](https://pl.aliexpress.com/item/1005006682320516.html)

## Goal

Combine drive + ultrasonic pan: creep forward while looking ahead; if an obstacle is closer than a threshold, stop, scan left/right, and turn toward the clearer side.

## Materials

Full car: chassis, L298N, shield, HC-SR04, SG90, battery (lessons 1–6).

## Previous knowledge

- [Lesson 4 — 4WD drive basics](04-4wd-drive-basics.md)
- [Lesson 6 — Servo ultrasonic pan](06-servo-ultrasonic-pan.md)

## Key concepts

- Sense → decide → act loop; keep maneuvers short
- Threshold (e.g. 25 cm) depends on speed and sensor mounting height
- Prefer scanning while **stopped** so the reading is stable

## Pin map

Same as [README](README.md#suggested-pin-map-lessons-0208): motors D5/D6/D9/D10, Trig/Echo D7/D8, servo D3.

## Minimal sketch

```cpp
#include <Servo.h>

const int IN1 = 5, IN2 = 6, IN3 = 9, IN4 = 10;
const int TRIG = 7, ECHO = 8;
const int THRESH_CM = 25;

Servo pan;

void stopAll() {
  digitalWrite(IN1, LOW); digitalWrite(IN2, LOW);
  digitalWrite(IN3, LOW); digitalWrite(IN4, LOW);
}
void forward() {
  digitalWrite(IN1, HIGH); digitalWrite(IN2, LOW);
  digitalWrite(IN3, HIGH); digitalWrite(IN4, LOW);
}
void turnLeft() {
  digitalWrite(IN1, LOW); digitalWrite(IN2, HIGH);
  digitalWrite(IN3, HIGH); digitalWrite(IN4, LOW);
}
void turnRight() {
  digitalWrite(IN1, HIGH); digitalWrite(IN2, LOW);
  digitalWrite(IN3, LOW); digitalWrite(IN4, HIGH);
}

long distanceCm() {
  digitalWrite(TRIG, HIGH);
  delayMicroseconds(10);
  digitalWrite(TRIG, LOW);
  unsigned long us = pulseIn(ECHO, HIGH, 30000UL);
  return us ? (long)(us / 58) : 999;
}

long lookAt(int angle) {
  pan.write(angle);
  delay(350);
  return distanceCm();
}

void setup() {
  pinMode(IN1, OUTPUT); pinMode(IN2, OUTPUT);
  pinMode(IN3, OUTPUT); pinMode(IN4, OUTPUT);
  pinMode(TRIG, OUTPUT); pinMode(ECHO, INPUT);
  pan.attach(3);
  pan.write(90);
  stopAll();
  delay(500);
}

void loop() {
  pan.write(90);
  delay(50);
  if (distanceCm() > THRESH_CM) {
    forward();
    delay(80);
    stopAll();
    return;
  }
  stopAll();
  long left = lookAt(150);
  long right = lookAt(30);
  pan.write(90);
  delay(200);
  if (left > right) turnLeft();
  else turnRight();
  delay(450);
  stopAll();
}
```

Tune `THRESH_CM` and turn `delay` for your floor and battery voltage.

## Safety

- First runs with the car on a stand or in a clear room
- Kill switch = pull battery pack lead

## Verify

- [ ] Approaches a box, stops, looks both ways, turns away
- [ ] Open hallway → continues creeping forward
- [ ] No continuous spin if both sides are blocked (add a reverse later if you want)

## Next

[Lesson 8 — Line following](08-line-following.md)
