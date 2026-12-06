# Lesson 06 — Scanning head

**Source:** [4WD Kit (AliExpress)](https://pl.aliexpress.com/item/1005006682320516.html) · **Also in:** [Polski](../pl/06-servo-ultrasonic-pan.md)

## Goal

Wire the SG90 on `D9`, command 90°, and only then screw the horn on with the sensor facing forward. The working sweep is 60°–120°, not a drive into the mechanical stop.

## Success criteria

- [ ] After upload, before you touch the horn, the servo sits still and does not buzz.
- [ ] The horn screwed on in that position aims the sensor forward.
- [ ] The sketch sweeps 60° to 120° and Serial prints centimetres.
- [ ] The Uno does not reset while the head moves. If it does, you stop the trial.

## Parts

| Qty | Part | id |
| --- | --- | --- |
| 1 | SG90 servo | `servo-sg90` |
| 1 | HC-SR04 already checked | `ultrasonic-hcsr04` |
| 1 | Head bracket | `mounting-bracket-set-4wd` |

Note: [SG90](../../../inventory/notes/en/servo-sg90.md). Pulse width: `us = 1000 + angle * 1000 / 180`. Centre is about 1500 µs. The `Servo` library does that sum.

## Technical specification

| Lead | Shield `D9` |
| --- | --- |
| brown or black | `G` |
| red | `V` |
| orange or yellow | `S` |

Servo current comes from `V`, which is Uno 5 V over USB. One light SG90 on the bench usually gets away with that. A stall against the stop, or a horn you are holding, resets the Uno. That is not a reason to pour 6 V from the holder into `V`.

`Servo.h` takes Timer1. PWM on `D9` and `D10` then dies. The wheels stayed on `D5` and `D6` for that reason. `TRIG` on `D10` is still a plain `digitalWrite`.

## Construction and pinout

![Brown, red, orange](../../../inventory/notes/images/servo-sg90-pinout.svg)

A cheap servo’s colours wander. The signal is the lead that goes to `S`, not to `V`.

## How it works, step by step

1. USB and holder off. Servo plug on `D9`, colours as in the table. No horn yet.
2. Upload the sketch. It waits in `setup` at 90°. The servo moves there and stops.
3. Fit the horn so the sensor arm points forward, and fit the small screw.
4. Move the lesson 05 sensor from the fixed bracket onto that arm. The leads get a loose loop. At 60° and at 120° they are not tight.
5. Only then let the loop run. Watch that the case does not hit a deck screw. If it buzzes at the end, narrow the angles. Do not push harder.

## Wiring

![SG90 on D9, sensor stays on D10 and D11](../images/06-servo-pan-wiring.svg)

| SG90 | `D9` |
| --- | --- |
| GND | `G` |
| +5V | `V` |
| SIG | `S` |

Motors, `ENA`, `ENB`, and the HC-SR04 stay as they were.

## Sample code

```cpp
#include <Servo.h>

const int SERVO_PIN = 9;
const int TRIG_PIN = 10;
const int ECHO_PIN = 11;
Servo head;

float readCm() {
  digitalWrite(TRIG_PIN, LOW);
  delayMicroseconds(2);
  digitalWrite(TRIG_PIN, HIGH);
  delayMicroseconds(10);
  digitalWrite(TRIG_PIN, LOW);
  unsigned long us = pulseIn(ECHO_PIN, HIGH, 30000UL);
  if (us == 0) return -1.0f;
  return us / 58.2f;
}

void setup() {
  Serial.begin(9600);
  pinMode(TRIG_PIN, OUTPUT);
  pinMode(ECHO_PIN, INPUT);
  head.attach(SERVO_PIN);
  head.write(90);
  delay(500);
  Serial.println("horn on now, sensor forward");
  delay(4000);
}

void loop() {
  for (int angle = 60; angle <= 120; angle += 30) {
    head.write(angle);
    delay(250);
    Serial.print(angle);
    Serial.print(" ");
    Serial.println(readCm());
    delay(60);
  }
}
```

The four seconds after start are there so you can fit the horn at 90°. On later uploads the horn is already on. Do not call `write(0)` or `write(180)` if you hear the stop.

## What can damage the hardware

- A horn screwed on before centring, then a `write(90)` that drives into the screw. SG90 gears are plastic and they strip.
- Holder 6 V on a shield `V` pin, “because the servo resets the Uno”. That kills the 5 V rail. A reset means a lighter move, a smaller angle, or the end of the trial. Not a new voltage.
- A sensor lead pulled tight at the end of the sweep. It rips an HC-SR04 pin.
- `tone()` together with `Servo.h` on an Uno. This course does not use `tone()`.
- The servo on `D5`. Wheel speed would die, and the timer would be shared.

## Verify

- [ ] At 90° the sensor faces the front of the car.
- [ ] 60°, 90°, and 120° give three different readings when a hand is on one side.
- [ ] The Uno stays up through a sweep.

## Next

[Lesson 07 — Avoiding obstacles](07-obstacle-avoidance.md)
