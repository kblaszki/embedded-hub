# Kit 03 — 4WD Smart Car Chassis (Bilingual Course)

**Product:** [Smart robot car chassis kit 2WD/4WD for Arduino](https://pl.aliexpress.com/item/1005006682320516.html) (AliExpress) — SKU **4WD Kit**.  
**Bill of materials:** [inventory/kits/kit-03-4wd.md](../../inventory/kits/kit-03-4wd.md) · **Parts source of truth:** [inventory/parts.yaml](../../inventory/parts.yaml)

![Assembled 4WD Smart Robot Car](images/kit-03-4wd-assembled.jpg)

A complete, step-by-step bilingual course taking you from unboxing every part in the kit, understanding how each component works electrically (inputs, outputs, voltages, currents, and hazards), assembling the 4-wheel chassis, driving with PWM speed control, adding ultrasonic obstacle avoidance and 3-sensor line following, and finally upgrading the car with additional parts you already own.

## Choose your language / Wybierz język

| Locale | Path | Description |
|--------|------|-------------|
| **English** | [en/](en/) | Full 10-lesson course (00–09) in English |
| **Polski** | [pl/](pl/) | Pełny 10-lekcyjny kurs (00–09) po polsku |

Keep **`en/`** and **`pl/`** in sync with matching `NN-kebab-name.md` filenames. Code comments, pin labels (`D5`, `A0`, `5V`, `GND`), APIs, and `parts.yaml` IDs remain in English in both locales.

## Curriculum overview (Lessons 00–09)

| # | English (`en/`) | Polski (`pl/`) | Focus |
|---|-----------------|----------------|-------|
| 00 | [Kit overview & power architecture](en/00-kit-overview-and-power.md) | [Przegląd zestawu i architektura zasilania](pl/00-kit-overview-and-power.md) | Every part's I/O, voltage/current limits, power & safety |
| 01 | [Chassis mechanical assembly](en/01-chassis-assembly.md) | [Montaż mechaniczny podwozia 4WD](pl/01-chassis-assembly.md) | Decks, 4× TT motors, tires, standoffs, cable routing |
| 02 | [TT motors & L298N H-bridge](en/02-l298n-motor-driver.md) | [Silniki TT i sterownik L298N (mostek H)](pl/02-l298n-motor-driver.md) | H-bridge theory, truth table, parallel wiring, bench test |
| 03 | [Arduino Sensor Shield V5.0](en/03-sensor-shield-v5.md) | [Nakładka Sensor Shield V5.0](pl/03-sensor-shield-v5.md) | G–V–S headers, `SEL` jumper trap, clean signal routing |
| 04 | [4WD drive & PWM speed control](en/04-4wd-drive-and-pwm.md) | [Jazda 4WD i sterowanie prędkością PWM](pl/04-4wd-drive-and-pwm.md) | Differential steering, `ENA`/`ENB` PWM, straight-line trim |
| 05 | [HC-SR04 ultrasonic distance](en/05-ultrasonic-distance.md) | [Czujnik ultradźwiękowy HC-SR04](pl/05-ultrasonic-distance.md) | 40 kHz sonar physics, timing diagram, median filtering |
| 06 | [SG90 servo ultrasonic pan](en/06-servo-ultrasonic-pan.md) | [Serwo SG90 i głowica skanująca (pan)](pl/06-servo-ultrasonic-pan.md) | 50 Hz pulse control, 90° centering, Timer1 rules |
| 07 | [Autonomous obstacle avoidance](en/07-obstacle-avoidance.md) | [Autonomiczne omijanie przeszkód](pl/07-obstacle-avoidance.md) | Sense–Decide–Act state machine, scan & dead-end escape |
| 08 | [3-sensor IR line following](en/08-line-following.md) | [Śledzenie linii (3× czujnik IR)](pl/08-line-following.md) | TCRT5000 + LM393 calibration, smooth PWM tracking |
| 09 | [Upgrades & expansions](en/09-upgrades-and-expansions.md) | [Rozbudowa i ulepszenia pojazdu](pl/09-upgrades-and-expansions.md) | Power buck, IR remote, encoders, IMU, LCD, ESP32 Wi-Fi |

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
