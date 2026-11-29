# Lesson 10 — Tilt sensor

**Source:** [TENSTAR ROBOT - RFID Starter Kit (Arduino UNO R3)](https://pl.aliexpress.com/item/1005005970564532.html)

## Goal

Detect inclination with a ball / tilt switch module and trigger an alarm output when the board tilts beyond a threshold angle.

## Materials

| Qty | name | `parts.yaml` id |
|-----|------|-----------------|
| 1 | Arduino UNO board | `arduino-uno-r3` |
| 1 | Tilt / ball switch module | `tilt-switch` |
| 1 | LED 5 mm + resistor | `led-5mm`, `resistor-220` |
| 1 | Breadboard | `breadboard` |
| — | Jumper wires | `jumper-wires` |

## Previous knowledge

- [Lesson 2 — LED + push button](02-led-push-button.md)

## Key concepts

- Digital tilt switch (SW-520D class)
- `digitalRead()` for orientation alarm
- Debouncing optional for mechanical bounce

## Wiring

![Tilt switch module with active buzzer alarm](images/wiring/10-tilt-sensor.jpg)

| MCU / rail | Part | Notes |
|------------|------|-------|
| 5V / GND | Tilt module power | SW-520D style |
| D2 | Tilt DO / SIG | Digital level |
| D12 | Active buzzer signal | Alarm output |

## Electrical schematic

![Electrical schematic — Tilt switch module with active buzzer alarm](images/schematics/10-tilt-sensor.png)

## Libraries

None.

## Repo project

[projects/06-proximity-alarms](../../projects/06-proximity-alarms/) — set `MODE` to `Tilt`

**Details:** [docs/overview.md](../../projects/06-proximity-alarms/docs/overview.md) — signal flow, pins, and configuration.
