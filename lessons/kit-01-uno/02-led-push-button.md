# Lesson 2 — LED control with push button

**Source:** [TENSTAR ROBOT - RFID Starter Kit (Arduino UNO R3)](https://pl.aliexpress.com/item/1005005970564532.html)

## Goal

Control an external LED with a momentary push button — press to turn the LED on or off.

## Materials

| Qty | name | `parts.yaml` id |
|-----|------|-----------------|
| 1 | Arduino UNO board | `arduino-uno-r3` |
| 1 | LED 5 mm | `led-5mm` |
| 1 | Resistor 220 Ω (from assortment) | `resistor-220` |
| 1 | Tactile push button or key switch module | `pushbutton-tactile` or `key-switch` |
| 1 | Breadboard | `breadboard` |
| — | Jumper wires | `jumper-wires` |

## Previous knowledge

- [Lesson 1 — Blinking LED](01-blinking-led.md)

## Key concepts

- External LED with series current-limiting resistor
- `INPUT_PULLUP` for buttons (active LOW when pressed)
- Reading `digitalRead()` in `loop()`

## Wiring

![LED with ON/OFF push buttons](images/wiring/02-led-push-button.jpg)

| MCU / rail | Part | Notes |
|------------|------|-------|
| D9 | LED anode via 220 Ω | Cathode → GND |
| D10 | ON button | Other leg → GND (`INPUT_PULLUP`) |
| D11 | OFF button | Other leg → GND (`INPUT_PULLUP`) |
| GND | Common ground | LED cathode + both buttons |

## Electrical schematic

![Electrical schematic — LED with ON/OFF push buttons](images/schematics/02-led-push-button.png)

## Libraries

None.

## Repo project

[projects/01-led-buttons](../../projects/01-led-buttons/)

**Details:** [docs/overview.md](../../projects/01-led-buttons/docs/overview.md) — signal flow, pins, and configuration.
