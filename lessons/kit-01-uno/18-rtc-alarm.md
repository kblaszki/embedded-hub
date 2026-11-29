# Lesson 18 — DS1302 real-time module and LED

**Source:** [TENSTAR ROBOT - RFID Starter Kit (Arduino UNO R3)](https://pl.aliexpress.com/item/1005005970564532.html)

## Goal

Set a time-based alarm with a DS1302 RTC module; turn on an LED when the programmed time is reached.

## Materials

| Qty | name | `parts.yaml` id |
|-----|------|-----------------|
| 1 | Arduino UNO board | `arduino-uno-r3` |
| 1 | Real-time clock module (DS1302) | `rtc-module` |
| 1 | LED 5 mm + resistor | `led-5mm`, `resistor-220` |
| 1 | Breadboard | `breadboard` |
| — | Jumper wires | `jumper-wires` |

## Previous knowledge

- [Lesson 1 — Blinking LED](01-blinking-led.md)

## Key concepts

- RTC keeps time with backup battery (CR2032 on module)
- DS1302 3-wire interface (CLK, DAT, RST)
- Compare `hour:minute:second` to alarm target

## Wiring

![RTC module with alarm LED](images/wiring/18-rtc-alarm.jpg)

| MCU / rail | Part | Notes |
|------------|------|-------|
| 5V / GND | RTC module power | Fit CR2032 coin cell |
| A4 / A5 | SDA / SCL (DS1307 sketch) | Kit DS1302 uses CLK/DAT/RST |
| D13 | Alarm LED via 220 Ω |  |

## Electrical schematic

![Electrical schematic — RTC module with alarm LED](images/schematics/18-rtc-alarm.png)

## Libraries

- DS1302 library (e.g. `Ds1302`, `virtuabotixRTC`, or `RTClib` depending on wiring)

## Repo project

[projects/10-rtc-alarm](../../projects/10-rtc-alarm/)

**Details:** [docs/overview.md](../../projects/10-rtc-alarm/docs/overview.md) — signal flow, pins, and configuration.

## Notes

Install backup battery on the RTC module if not already fitted. Chip may be DS1302 or DS3231 — verify silkscreen on `rtc-module`.
