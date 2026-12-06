# Kit 03 — 4WD Smart Car Chassis (Bilingual Course)

**Product:** [Smart robot car chassis kit 2WD/4WD for Arduino](https://pl.aliexpress.com/item/1005006682320516.html) (AliExpress) — SKU **4WD Kit**.  
**Bill of materials:** [inventory/kits/kit-03-4wd.md](../../inventory/kits/kit-03-4wd.md) · **Parts source of truth:** [inventory/parts.yaml](../../inventory/parts.yaml)

![Assembled 4WD Smart Robot Car](images/kit-03-4wd-assembled.jpg)

A step-by-step bilingual build of one 4WD robot: chassis, bridge, shield, first drive, fixed sonar, scanning head, obstacle avoidance, then the line. Lesson 09 is the pre-start list for that finished wiring. It does not add a second power system.

## Choose your language / Wybierz język

| Locale | Path | Description |
|--------|------|-------------|
| **English** | [en/](en/) | Full 10-lesson course (00–09) in English |
| **Polski** | [pl/](pl/) | Pełny 10-lekcyjny kurs (00–09) po polsku |

Keep **`en/`** and **`pl/`** in sync with matching `NN-kebab-name.md` filenames. Code comments, pin labels (`D5`, `A0`, `5V`, `GND`), APIs, and `parts.yaml` IDs remain in English in both locales.

## Curriculum overview (Lessons 00–09)

| # | English (`en/`) | Polski (`pl/`) | Focus |
|---|-----------------|----------------|-------|
| 00 | [Power before any wire](en/00-kit-overview-and-power.md) | [Zasilanie, zanim cokolwiek podłączysz](pl/00-kit-overview-and-power.md) | 4×AA on `+12V` only, USB for logic, common ground |
| 01 | [Chassis](en/01-chassis-assembly.md) | [Podwozie](pl/01-chassis-assembly.md) | Lower deck, four motors, bridge, empty holder |
| 02 | [First power](en/02-l298n-motor-driver.md) | [Pierwszy prąd](pl/02-l298n-motor-driver.md) | Wheels in the air, `ENA`/`ENB` jumpers on |
| 03 | [Shield](en/03-sensor-shield-v5.md) | [Nakładka](pl/03-sensor-shield-v5.md) | Same four signals on `S`, `V` left empty |
| 04 | [First drive](en/04-4wd-drive-and-pwm.md) | [Pierwsza jazda](pl/04-4wd-drive-and-pwm.md) | `D5`/`D6` PWM, one metre on the floor |
| 05 | [Distance](en/05-ultrasonic-distance.md) | [Odległość](pl/05-ultrasonic-distance.md) | Fixed HC-SR04, wheels stay still |
| 06 | [Scanning head](en/06-servo-ultrasonic-pan.md) | [Głowica](pl/06-servo-ultrasonic-pan.md) | SG90 on `D9`, horn after 90° |
| 07 | [Avoiding obstacles](en/07-obstacle-avoidance.md) | [Omijanie](pl/07-obstacle-avoidance.md) | Same wiring, 25 cm stop and turn |
| 08 | [The line](en/08-line-following.md) | [Linia](pl/08-line-following.md) | Three sensors. Full kit wiring |
| 09 | [The finished robot](en/09-upgrades-and-expansions.md) | [Kompletny robot](pl/09-upgrades-and-expansions.md) | Pre-start list, two sketches, no new wires |

## Conflict-free master pin map (Lessons 02–09)

Designed so **`Servo.h` (Timer1)** never disables motor speed **PWM (`D5`/`D6` on Timer0)**, and high-value upgrade pins stay free:

| Subsystem | Pin / signal | Uno / Shield V5 | Notes |
|-----------|--------------|-----------------|-------|
| L298N Left (Channel A) | `ENA` | **`D5`** (PWM) | Jumper ON in L02–L03; remove for PWM in L04+ |
| L298N Left (Channel A) | `IN1` / `IN2` | **`D4`** / **`D7`** | Shield `S` pins only |
| L298N Right (Channel B) | `ENB` | **`D6`** (PWM) | Jumper ON in L02–L03; remove for PWM in L04+ |
| L298N Right (Channel B) | `IN3` / `IN4` | **`D8`** / **`D12`** | Shield `S` pins only |
| Pan Servo (`servo-sg90`) | Signal / 5 V / GND | **`D9`** (`S` / `V` / `G`) | Uses Timer1 cleanly; never collides with `D5`/`D6` |
| Ultrasonic (`ultrasonic-hcsr04`) | `TRIG` / `ECHO` | **`D10`** / **`D11`** | `VCC` → `V` (5 V), `GND` → `G` |
| IR Line (`line-tracker-module`) | Left / Center / Right | **`A0`** / **`A1`** / **`A2`** | Digital `DO` (or `analogRead` if `AO` present) |
| **Free for upgrades** | UART / INT / Aux / I2C | `D0`/`D1`, `D2`/`D3`, `D13`, `A3`, `A4`/`A5` | Serial/ESP32, Encoders/IR remote, LED, Buzzer, I2C LCD/IMU |

Always connect **GND** together between battery pack, L298N, Arduino Uno, and Sensor Shield V5.
