# Lesson 4 — 4WD drive basics

**Source:** [4WD Kit (AliExpress)](https://pl.aliexpress.com/item/1005006682320516.html)

## Goal

Drive the car forward, backward, left, and right using differential steering (no mechanical steering linkage). Prop the chassis or use a short clear floor.

## Materials

Same as lessons 2–3 (Uno + shield + L298N + motors + battery).

## Previous knowledge

- [Lesson 3 — Sensor Shield V5](03-sensor-shield-v5.md)

## Key concepts

- Forward: both channels same direction
- Turn in place: left forward + right reverse (or vice versa)
- Soft turn: one side stop or slower (PWM later)
- Always `stop()` between maneuvers while debugging

## Minimal sketch

```cpp
const int IN1 = 5, IN2 = 6, IN3 = 9, IN4 = 10;

void stopAll() {
  digitalWrite(IN1, LOW); digitalWrite(IN2, LOW);
  digitalWrite(IN3, LOW); digitalWrite(IN4, LOW);
}

void leftFwd()  { digitalWrite(IN1, HIGH); digitalWrite(IN2, LOW); }
void leftBack() { digitalWrite(IN1, LOW);  digitalWrite(IN2, HIGH); }
void rightFwd() { digitalWrite(IN3, HIGH); digitalWrite(IN4, LOW); }
void rightBack(){ digitalWrite(IN3, LOW);  digitalWrite(IN4, HIGH); }

void forward()  { leftFwd();  rightFwd(); }
void backward() { leftBack(); rightBack(); }
void turnLeft() { leftBack(); rightFwd(); }
void turnRight(){ leftFwd();  rightBack(); }

void setup() {
  pinMode(IN1, OUTPUT); pinMode(IN2, OUTPUT);
  pinMode(IN3, OUTPUT); pinMode(IN4, OUTPUT);
  stopAll();
}

void loop() {
  forward();  delay(1000); stopAll(); delay(400);
  backward(); delay(1000); stopAll(); delay(400);
  turnLeft(); delay(700);  stopAll(); delay(400);
  turnRight();delay(700);  stopAll(); delay(1500);
}
```

If forward drives the car **backward**, swap that channel’s motor leads or swap the two `digitalWrite` levels in the helper.

## Verify

- [ ] Clear forward and reverse
- [ ] Left/right turns rotate the chassis as expected
- [ ] Stop leaves wheels free / braked (both IN low)

## Next

[Lesson 5 — HC-SR04 ultrasonic](05-ultrasonic-distance.md)
