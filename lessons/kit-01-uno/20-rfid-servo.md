# Lesson 20 — RFID RC522 and SG90 servo motor

**Source:** [TENSTAR ROBOT - RFID Starter Kit (Arduino UNO R3)](https://pl.aliexpress.com/item/1005005970564532.html)

## Goal

Read RFID tags (card or key fob) with an RC522 module over SPI and move an SG90 servo to different angles based on the detected UID.

## Materials

| Qty | name | `parts.yaml` id |
|-----|------|-----------------|
| 1 | Arduino UNO board | `arduino-uno-r3` |
| 1 | RFID reader module (RC522) | `rfid-rc522` |
| 1 | RFID key fob | `rfid-key-fob` |
| 1 | RFID white card | `rfid-card` |
| 1 | Micro servo (SG90 class) | `servo-sg90` |
| 1 | Breadboard | `breadboard` |
| — | Jumper wires | `jumper-wires` |

## Previous knowledge

- [Lesson 19 — IR + stepper](19-ir-stepper.md) (actuator control)

## Key concepts

- SPI: MOSI, MISO, SCK, SS (Uno pins 11, 12, 13, 10)
- RC522 operates at 3.3 V logic — many modules are 3.3 V tolerant on Uno
- Servo PWM pulse width 1–2 ms for 0–180°

## Wiring

![RFID-RC522 SPI reader with SG90 servo lock](images/wiring/20-rfid-servo.jpg)

| MCU / rail | Part | Notes |
|------------|------|-------|
| 3.3V (not 5V!) | RC522 VCC | 5V destroys the module |
| D10 / D13 / D11 / D12 / D8 | SS / SCK / MOSI / MISO / RST | SPI bus |
| 5V / GND | SG90 servo power | External 5V recommended under load |
| D9~ | Servo SIG (orange) | PWM |

## Electrical schematic

![Electrical schematic — RFID-RC522 SPI reader with SG90 servo lock](images/schematics/20-rfid-servo.png)

## Libraries

- `MFRC522` (GithubCommunity fork in Library Manager)

## Repo project

[projects/12-rfid-servo](../../projects/12-rfid-servo/)

**Details:** [docs/overview.md](../../projects/12-rfid-servo/docs/overview.md) — signal flow, pins, and configuration.
