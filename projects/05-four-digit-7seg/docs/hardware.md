# Hardware — 05-four-digit-7seg

## Board

| Item | Value |
|------|-------|
| MCU board | Arduino Uno |
| Voltage | 5 V |
| Clock | 16 MHz |

## Components

| Component | Qty | Role (why it is here) |
|-----------|-----|------------------------|
| 74HC595 | 1 | Expands 3 MCU pins into 8 segment drive lines |
| 4-digit 7-segment (common cathode) | 1 | Four digits share segment lines; separate DIG cathodes |
| Resistor 220 Ω | 4 | Limit current in each digit cathode path |
| Breadboard + jumpers | — | Prototyping |

## Why these pins

| Pins | Why |
|------|-----|
| D8 / D9 / D10 | Same 3-wire 595 control as project 04 (`shiftOut`) |
| D2–D5 | Four GPIOs for digit enables — any free digitals work if the sketch matches |

OE tied to GND and MR to 5 V so the 595 outputs stay enabled and not reset.

## Libraries

Built-in only (`shiftOut`, `digitalWrite`).
