# Kit 03 — 4WD smart car chassis

**Product:** [Smart robot car chassis kit 2WD/4WD for Arduino](https://pl.aliexpress.com/item/1005006682320516.html) — SKU **4WD Kit**.

Hardware matches [inventory/kits/kit-03-4wd.md](../../inventory/kits/kit-03-4wd.md). Build the car in order: mechanical chassis → motor drive → shield/sensors → autonomy modes.

Repo projects for this track are **Planned** (sketches live in each lesson until `projects/` is scaffolded).

## Lessons

| # | Lesson | Status | Focus |
|---|--------|--------|-------|
| 01 | [Chassis assembly](01-chassis-assembly.md) | Ready | Motors, decks, wheels, battery mount |
| 02 | [L298N motor driver](02-l298n-motor-driver.md) | Ready | Power, parallel motors, channel test |
| 03 | [Sensor Shield V5](03-sensor-shield-v5.md) | Ready | G–V–S headers, power terminal |
| 04 | [4WD drive basics](04-4wd-drive-basics.md) | Ready | Forward / back / turn / stop |
| 05 | [HC-SR04 ultrasonic](05-ultrasonic-distance.md) | Ready | Distance on the shield |
| 06 | [Servo ultrasonic pan](06-servo-ultrasonic-pan.md) | Ready | SG90 looks left/right |
| 07 | [Obstacle avoidance](07-obstacle-avoidance.md) | Ready | Drive + pan + distance |
| 08 | [Line following](08-line-following.md) | Ready | Three IR sensors → steer |

## Suggested pin map (lessons 02–08)

| Function | Uno / shield pin | Notes |
|----------|------------------|-------|
| L298N IN1 / IN2 | D5 / D6 | Left motors (channel A) |
| L298N IN3 / IN4 | D9 / D10 | Right motors (channel B) |
| L298N ENA / ENB | jumper to 5 V | Full speed first; PWM later on D5/D9 if jumpers removed |
| HC-SR04 Trig / Echo | D7 / D8 | Shield G–V–S |
| Servo signal | D3 | Ultrasonic pan |
| Line IR L / C / R | A0 / A1 / A2 | Digital threshold or `analogRead` |

Always share **GND** between battery pack, L298N, and Uno.
