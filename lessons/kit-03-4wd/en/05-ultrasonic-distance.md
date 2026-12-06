# Lesson 05 — Distance, before the pan

**Source:** [4WD Kit (AliExpress)](https://pl.aliexpress.com/item/1005006682320516.html) · **Also in:** [Polski](../pl/05-ultrasonic-distance.md)

## Goal

Mount the HC-SR04 on the front bracket, fixed, and read centimetres. The wheels stay wired, but this sketch does not turn them. The servo comes next, after it has been centred.

## Success criteria

- [ ] A hand at 20 cm reads near 20, not zero and not 400.
- [ ] A missing echo prints `no echo`, not `0 cm`.
- [ ] Readings are at least 60 ms apart.
- [ ] The sensor faces forward, a few centimetres off the floor, not down into the table.

## Parts

| Qty | Part | id |
| --- | --- | --- |
| 1 | HC-SR04 | `ultrasonic-hcsr04` |
| 1 | Bracket from the kit | `mounting-bracket-set-4wd` |
| 1 | Robot after lesson 04 | `sensor-shield-v5`, `arduino-uno-r3` |

Note: [HC-SR04](../../../inventory/notes/en/ultrasonic-hcsr04.md).

## Basic information

The module does not report centimetres. It sends a 40 kHz burst and holds `ECHO` HIGH for the round trip. On an Uno, `ECHO` is 5 V and lands straight on a pin. This course uses `cm = us / 58.2`.

## Technical specification

| Parameter | Value |
| --- | --- |
| Supply | 5 V from `V`, not from a GPIO pin |
| `TRIG` | `D10` `S`, HIGH for about 10 µs |
| `ECHO` | `D11` `S` |
| Range | about 2–400 cm |
| Gap | at least 60 ms |
| Timeout | 30000 µs. Without it `pulseIn` waits a full second |

## Construction and pinout

![VCC, TRIG, ECHO, GND](../../../inventory/notes/images/ultrasonic-hcsr04-pinout.svg)

![TRIG pulse and ECHO time](../../../inventory/notes/images/ultrasonic-hcsr04-timing.svg)

Transducers toward you, pins down: VCC, TRIG, ECHO, GND from the left. Swapping TRIG and ECHO reads zeros.

## How it works, step by step

1. Screw the sensor to the front bracket. Eyes forward, not at the floor.
2. Holder and USB off.
3. On the `D10` header: `G` to sensor GND, `V` to VCC, `S` to TRIG.
4. `D11` `S` to ECHO. Leave `V` and `G` on `D11` empty. The sensor has one ground and one 5 V.
5. Upload. The holder can stay off: this program does not drive. USB is enough.
6. Check 10 cm, 20 cm, and 40 cm from the face of the transducers with a ruler. Cloth and a wall at a slant return nothing. That is not a missing ground.

## Wiring

![D10 powers and triggers, D11 listens for ECHO](../images/05-ultrasonic-wiring.svg)

The rest of the robot stays as in lesson 04. Only the sensor is new.

| Shield | HC-SR04 |
| --- | --- |
| `D10` `V` | VCC |
| `D10` `G` | GND |
| `D10` `S` | TRIG |
| `D11` `S` | ECHO |

## Sample code

```cpp
const int TRIG_PIN = 10;
const int ECHO_PIN = 11;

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
}

void loop() {
  float cm = readCm();
  if (cm < 0) Serial.println("no echo");
  else Serial.println(cm);
  delay(60);
}
```

## What can damage the hardware

- Feeding `ECHO` from a pin that is left HIGH. `TRIG` is an output for 10 µs only. VCC goes to `V`.
- A sensor aimed at the floor and screwed so a transducer rubs. The case cracks, and the reading is useless anyway.
- A second sonar beside it, on the same rhythm. The echoes mix. This robot has one.
- This sketch cannot drive off a table, because it never calls the bridge. Do not paste `drive()` from lesson 04 in until lesson 07 has a stop distance.

## Verify

- [ ] 20 cm on a ruler reads near 20.
- [ ] Cloth, or open air, prints `no echo`.
- [ ] The motor pins from lesson 04 are still where they were.

## Next

[Lesson 06 — Scanning head](06-servo-ultrasonic-pan.md)
