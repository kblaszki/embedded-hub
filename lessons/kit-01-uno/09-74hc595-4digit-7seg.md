# Lesson 9 — 74HC595 and 4-digit 7-segment display

**Source:** [TENSTAR ROBOT - RFID Starter Kit (Arduino UNO R3)](https://pl.aliexpress.com/item/1005005970564532.html)

## Goal

Drive a 4-digit common-cathode 7-segment display through the 74HC595 to show and scroll characters (e.g. HALO, 0000, EEEE).

## Materials

| Qty | name | `parts.yaml` id |
|-----|------|-----------------|
| 1 | Arduino UNO board | `arduino-uno-r3` |
| 1 | 74HC595 shift register | `74hc595` |
| 1 | 4-digit 7-segment display | `7seg-4digit` |
| 4 | Resistor 220 Ω | `resistor-220` |
| 1 | Breadboard | `breadboard` |
| — | Jumper wires | `jumper-wires` |

## Previous knowledge

- [Lesson 8 — 74HC595 + 1-digit 7-segment](08-74hc595-7seg.md)

## Key concepts

- Multiplexing four digits with shared segment lines
- Digit select via 595 outputs or direct pins
- Segment patterns for numbers and limited letters

## Wiring

![74HC595 with 4-digit multiplexed 7-segment](images/wiring/09-74hc595-4digit-7seg.jpg)

| MCU / rail | Part | Notes |
|------------|------|-------|
| D8 / D9 / D10 | 74HC595 DS / STCP / SHCP | Segments A..G, DP |
| D2 | DIG1 cathode via 220 Ω | Active LOW multiplex |
| D3 | DIG2 cathode via 220 Ω |  |
| D4 | DIG3 cathode via 220 Ω |  |
| D5 | DIG4 cathode via 220 Ω |  |

## Electrical schematic

![Electrical schematic — 74HC595 with 4-digit multiplexed 7-segment](images/schematics/09-74hc595-4digit-7seg.png)

## Libraries

None.

## Repo project

[projects/05-four-digit-7seg](../../projects/05-four-digit-7seg/)

**Details:** [docs/overview.md](../../projects/05-four-digit-7seg/docs/overview.md) — signal flow, pins, and configuration.
