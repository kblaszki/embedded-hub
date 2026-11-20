# Lesson 5 — HC-SR04 ultrasonic

**Source:** [4WD Kit (AliExpress)](https://pl.aliexpress.com/item/1005006682320516.html)

## Goal

Mount the HC-SR04 on the front bracket and read distance over Serial using shield G–V–S headers (Trig D7, Echo D8).

## Materials

| Qty | name | `parts.yaml` id |
|-----|------|-----------------|
| 1 | Uno + Sensor Shield | `arduino-uno-r3`, `sensor-shield-v5` |
| 1 | HC-SR04 | `ultrasonic-hcsr04` |
| 1 | Mounting bracket set | `mounting-bracket-set-4wd` |
| — | Jumpers | `jumper-wires` |

## Previous knowledge

- [Lesson 3 — Sensor Shield V5](03-sensor-shield-v5.md)
- Optional: [kit-01 ultrasonic](../kit-01-uno/11-ultrasonic.md)

## Key concepts

- TRIG short HIGH pulse; ECHO pulse width ∝ distance
- Rough cm ≈ `duration_us / 58`
- 5 V module — use shield **V**, not 3.3 V

## Wiring

| HC-SR04 | Shield |
|---------|--------|
| Vcc | V on D7 or D8 row (or any 5 V) |
| GND | G |
| Trig | S on **D7** |
| Echo | S on **D8** |

## Minimal sketch

```cpp
const int TRIG = 7;
const int ECHO = 8;

void setup() {
  Serial.begin(9600);
  pinMode(TRIG, OUTPUT);
  pinMode(ECHO, INPUT);
  digitalWrite(TRIG, LOW);
}

void loop() {
  digitalWrite(TRIG, HIGH);
  delayMicroseconds(10);
  digitalWrite(TRIG, LOW);
  unsigned long us = pulseIn(ECHO, HIGH, 30000UL);
  if (us == 0) {
    Serial.println("timeout");
  } else {
    Serial.print(us / 58);
    Serial.println(" cm");
  }
  delay(200);
}
```

## Verify

- [ ] Serial shows ~stable cm to a wall
- [ ] Covering the sensor → timeout or large jump
- [ ] Module faces forward, not into the deck

## Next

[Lesson 6 — Servo ultrasonic pan](06-servo-ultrasonic-pan.md)
