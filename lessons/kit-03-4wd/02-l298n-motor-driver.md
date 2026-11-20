# Lesson 2 — L298N motor driver

**Source:** [4WD Kit (AliExpress)](https://pl.aliexpress.com/item/1005006682320516.html)

## Goal

Wire the L298N to the 4×AA pack and the four TT motors (left pair // right pair). Confirm each side spins with a temporary jumper test, then with Uno digital pins — **wheels off the ground**.

## Materials

| Qty | name | `parts.yaml` id |
|-----|------|-----------------|
| 1 | Assembled chassis (lesson 1) | — |
| 1 | L298N dual H-bridge | `l298n-motor-driver` |
| 1 | Battery holder 4×AA | `battery-holder-4aa` |
| 1 | Arduino Uno | `arduino-uno-r3` |
| 1 | USB cable | `usb-cable-uno` |
| — | Jumpers | `jumper-wires` |

## Previous knowledge

- [Lesson 1 — Chassis assembly](01-chassis-assembly.md)
- Kit-01 style upload (e.g. [kit-01 blink](../kit-01-uno/01-blinking-led.md)) helps

## Key concepts

- H-bridge: direction via IN1/IN2 (A) and IN3/IN4 (B); enable via ENA/ENB
- Leave ENA/ENB **jumpers on** for full speed until PWM lessons
- Motor supply on `VMS` (+ battery) and `GND`; do not feed motor current through USB alone
- Parallel same-side motors: red–red, black–black (swap whole channel if that side runs backward)

## Wiring

| L298N | Connection |
|-------|------------|
| VMS | Battery red (+) |
| GND | Battery black (−) **and** Uno GND |
| +5V | Leave open if 5V jumper onboard supplies logic; else see module silk |
| OUT1 / OUT2 | Left motors (parallel) |
| OUT3 / OUT4 | Right motors (parallel) |
| ENA / ENB | Jumpers installed |
| IN1 | Uno D5 |
| IN2 | Uno D6 |
| IN3 | Uno D9 |
| IN4 | Uno D10 |

## Minimal sketch

```cpp
const int IN1 = 5, IN2 = 6, IN3 = 9, IN4 = 10;

void bothStop() {
  digitalWrite(IN1, LOW); digitalWrite(IN2, LOW);
  digitalWrite(IN3, LOW); digitalWrite(IN4, LOW);
}

void setup() {
  pinMode(IN1, OUTPUT); pinMode(IN2, OUTPUT);
  pinMode(IN3, OUTPUT); pinMode(IN4, OUTPUT);
  bothStop();
}

void loop() {
  // Left forward
  digitalWrite(IN1, HIGH); digitalWrite(IN2, LOW);
  delay(1500);
  bothStop(); delay(500);
  // Right forward
  digitalWrite(IN3, HIGH); digitalWrite(IN4, LOW);
  delay(1500);
  bothStop(); delay(2000);
}
```

## Common mistakes

- No common GND → erratic or no motion
- Opposite polarity on one motor of a pair → that side fights itself
- Testing with car on the floor before direction is verified

## Verify

- [ ] Left wheels spin, then right wheels spin, then stop
- [ ] L298N heatsink warm but not scorching after a short run
- [ ] USB remains connected only for upload / Serial; motors on battery

## Next

[Lesson 3 — Sensor Shield V5](03-sensor-shield-v5.md)
