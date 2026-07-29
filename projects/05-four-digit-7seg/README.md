# 05-four-digit-7seg — 4-digit 7-segment via 74HC595

**Board:** Arduino Uno  
**Multiplex a 4-digit common-cathode display through a 74HC595 shift register.**

<img src="schematics/preview.png" width="560" alt="Wokwi simulation preview — 4-digit 7-segment via 74HC595" />

If you are new to this circuit, read [docs/overview.md](docs/overview.md) first (signal flow), then [hardware](docs/hardware.md) and [wiring](docs/wiring.md).

## Lessons

- [Lesson 9 — 74HC595 and 4-digit 7-segment](../../lessons/kit-01-uno/09-74hc595-4digit-7seg.md)

## Goal

Display and scroll characters (e.g. HALO, 0000, EEEE) on a 4-digit 7-segment display using the 74HC595 and three Arduino pins.

## Quick start (Arduino IDE)

1. Open `projects/05-four-digit-7seg/` in Arduino IDE.
2. Select board **Arduino Uno** and your serial port.
3. Wire per [docs/wiring.md](docs/wiring.md).
4. Click **Upload**.

## Expected behavior

Four digits cycle **HALO**, **0000**, and **EEEE**, scrolling left within each message.

## Documentation

- [Overview](docs/overview.md)
- [Hardware](docs/hardware.md)
- [Wiring](docs/wiring.md)
