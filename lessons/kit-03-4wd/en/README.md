# Kit 03 — 4WD Smart Car Course (English)

**Product:** [Smart robot car chassis kit 2WD/4WD for Arduino](https://pl.aliexpress.com/item/1005006682320516.html) — SKU **4WD Kit**  
**Parts manifest:** [inventory/kits/kit-03-4wd.md](../../../inventory/kits/kit-03-4wd.md) · **Also available in:** [Polski](../pl/README.md)

![Assembled 4WD Smart Robot Car](../images/kit-03-4wd-assembled.jpg)

This course teaches **both** how to build a reliable 4-wheel Arduino robot car step by step **and** how every electrical module works under the hood — power requirements, voltage drops, inputs/outputs, current limits, and the wiring mistakes that destroy boards or cause mystery resets.

## Recommended order

| # | Lesson | What you will understand & build |
|---|--------|----------------------------------|
| 00 | [Kit overview & power architecture](00-kit-overview-and-power.md) | Every kit part's I/O & specs, Uno limits, 4×AA vs USB vs standalone power, common GND |
| 01 | [Chassis mechanical assembly](01-chassis-assembly.md) | Lower & upper acrylic decks, 4× TT motor orientation, wheels, standoffs, wire routing |
| 02 | [TT motors & L298N H-bridge](02-l298n-motor-driver.md) | Brushed DC motors, H-bridge truth table, ~2 V drop, `5V_EN` jumper, parallel bench test |
| 03 | [Arduino Sensor Shield V5.0](03-sensor-shield-v5.md) | G–V–S columns, blue power terminal + `SEL` jumper safety, remapping L298N cleanly |
| 04 | [4WD drive & PWM speed control](04-4wd-drive-and-pwm.md) | Differential steering, `ENA`/`ENB` PWM (`D5`/`D6`), deadzone & straight-line trim |
| 05 | [HC-SR04 ultrasonic distance](05-ultrasonic-distance.md) | 40 kHz sonar timing (`TRIG`/`ECHO`), 15° cone, soft/angled walls, median filtering |
| 06 | [SG90 servo ultrasonic pan](06-servo-ultrasonic-pan.md) | 50 Hz 1–2 ms pulse width, 90° mechanical centering, Timer1 rules, current spike safety |
| 07 | [Autonomous obstacle avoidance](07-obstacle-avoidance.md) | Sense–Decide–Act FSM, stop-and-scan left/right, dead-end 180° escape, floor tuning |
| 08 | [3-sensor IR line following](08-line-following.md) | TCRT5000 + LM393 comparator, trim-pot calibration, 8-state PWM steering + recovery |
| 09 | [Upgrades & expansions](09-upgrades-and-expansions.md) | Real upgrades using your owned `parts.yaml` items: `buck-mp1584`, IR remote, encoders, IMU, LCD, ESP32 |

## Conflict-free master pin map

| Function | Pin | Shield row | Notes |
|----------|-----|------------|-------|
| Left speed `ENA` | **`D5`** | `S` (PWM) | Timer0 — works alongside `Servo.h` |
| Left dir `IN1` / `IN2` | **`D4`** / **`D7`** | `S` | Swap `OUT1`/`OUT2` if left side runs backward |
| Right speed `ENB` | **`D6`** | `S` (PWM) | Timer0 — works alongside `Servo.h` |
| Right dir `IN3` / `IN4` | **`D8`** / **`D12`** | `S` | Swap `OUT3`/`OUT4` if right side runs backward |
| Pan servo (`servo-sg90`) | **`D9`** | `G–V–S` | Timer1 (`Servo.h`) |
| HC-SR04 `TRIG` / `ECHO` | **`D10`** / **`D11`** | `G–V–S` | 5 V only |
| IR Line L / C / R | **`A0`** / **`A1`** / **`A2`** | `G–V–S` | Digital `DO` (or analog `AO`) |
| Free upgrade pins | `D2`/`D3`, `A3`, `A4`/`A5`, `D13`, `D0`/`D1` | — | Interrupts, buzzer, I2C, status LED, UART |

## Quick safety rules before you power anything

1. **Always prop the chassis off the desk** (on a box or roll of tape) whenever testing new motor code.
2. **Never power motors from Arduino `5V` or USB** — motor current goes straight from the battery pack to L298N `VMS`/`GND`.
3. **Never connect >5.0 V to the Sensor Shield V5 blue terminal with the `SEL` jumper installed.**
4. **Always connect a common `GND` wire** between L298N `GND` and Uno/Shield `G`.

Start here → [Lesson 00 — Kit overview & power architecture](00-kit-overview-and-power.md)
