# Lesson 6 — Servo ultrasonic pan

**Source:** [4WD Kit (AliExpress)](https://pl.aliexpress.com/item/1005006682320516.html)

## Goal

Mount the SG90 under the HC-SR04 so the “eyes” can look left and right. Sweep 0°–180° and print distance at a few angles.

## Materials

| Qty | name | `parts.yaml` id |
|-----|------|-----------------|
| 1 | Setup from lesson 5 | — |
| 1 | Micro servo SG90 | `servo-sg90` |
| 1 | Mounting bracket set | `mounting-bracket-set-4wd` |

## Previous knowledge

- [Lesson 5 — HC-SR04 ultrasonic](05-ultrasonic-distance.md)

## Key concepts

- Servo signal on PWM-capable pin (**D3**); G and V from the same header row
- Mechanical center (~90°) should face forward before coding assumptions
- Servo current spikes: prefer battery-backed shield rail / fresh AA cells; USB-only may brown out

## Wiring

| SG90 wire | Shield |
|-----------|--------|
| Brown (GND) | G on **D3** |
| Red (5 V) | V on **D3** |
| Orange (signal) | S on **D3** |

Keep HC-SR04 on D7/D8 as in lesson 5.

## Minimal sketch

```cpp
#include <Servo.h>

Servo pan;
const int TRIG = 7, ECHO = 8;

long distanceCm() {
  digitalWrite(TRIG, HIGH);
  delayMicroseconds(10);
  digitalWrite(TRIG, LOW);
  unsigned long us = pulseIn(ECHO, HIGH, 30000UL);
  return us ? (long)(us / 58) : -1;
}

void setup() {
  Serial.begin(9600);
  pinMode(TRIG, OUTPUT);
  pinMode(ECHO, INPUT);
  pan.attach(3);
  pan.write(90);
  delay(500);
}

void loop() {
  int angles[] = {30, 90, 150};
  for (int a : angles) {
    pan.write(a);
    delay(400);
    Serial.print("angle ");
    Serial.print(a);
    Serial.print(" -> ");
    Serial.print(distanceCm());
    Serial.println(" cm");
  }
  delay(800);
}
```

## Verify

- [ ] Head moves smoothly left / center / right
- [ ] Distances change when you place an object on one side
- [ ] No continuous servo chatter at rest

## Next

[Lesson 7 — Obstacle avoidance](07-obstacle-avoidance.md)
