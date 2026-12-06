# Kit 03 — 4WD Smart Car Course (English)

**Product:** [Smart robot car chassis kit 2WD/4WD for Arduino](https://pl.aliexpress.com/item/1005006682320516.html) — SKU **4WD Kit**  
**Parts manifest:** [inventory/kits/kit-03-4wd.md](../../../inventory/kits/kit-03-4wd.md) · **Also available in:** [Polski](../pl/README.md)

![Assembled 4WD Smart Robot Car](../images/kit-03-4wd-assembled.jpg)

This course builds one robot. Each lesson adds one part and leaves the previous wires where they are. At the end there are two sketches: avoid a box, or follow tape. Logic comes from USB, the wheels from four AA cells, and the bridge `+5V` pin and the shield’s blue terminal stay empty.

## Recommended order

| # | Lesson | What you add to the robot |
|---|--------|----------------------------|
| 00 | [Power before any wire](00-kit-overview-and-power.md) | The only allowed net: 4×AA on `+12V`, USB on the Uno, common ground. Bridge `+5V` and the blue terminal stay empty |
| 01 | [Chassis](01-chassis-assembly.md) | Lower deck, four motors, bridge, holder with no cells. Upper deck not locked yet |
| 02 | [First power](02-l298n-motor-driver.md) | Wheels in the air. `ENA`/`ENB` jumpers on. Direction is fixed at the screws |
| 03 | [Shield](03-sensor-shield-v5.md) | The same four signals on `S`. `V` empty. The same sketch |
| 04 | [First drive](04-4wd-drive-and-pwm.md) | `ENA`/`ENB` jumpers off. `D5` and `D6`. One metre on the floor |
| 05 | [Distance](05-ultrasonic-distance.md) | HC-SR04 fixed. The sketch does not turn the wheels. `cm = us / 58.2` |
| 06 | [Scanning head](06-servo-ultrasonic-pan.md) | SG90 on `D9`. Horn only after 90°. Sweep 60°–120° |
| 07 | [Avoiding obstacles](07-obstacle-avoidance.md) | Same wiring. 25 cm stop, scan, turn. First run on its own |
| 08 | [The line](08-line-following.md) | Three sensors on `A0`–`A2`. This is the full kit wiring |
| 09 | [The finished robot](09-upgrades-and-expansions.md) | The list before every power-up. Two sketches, no new wires |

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
