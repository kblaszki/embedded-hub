# 11-ir-stepper — IR remote stepper

**Board:** Arduino Uno  
**IR remote button presses drive a 28BYJ-48 stepper via ULN2003.**

<img src="schematics/preview.png" width="560" alt="Wokwi simulation preview — IR remote stepper control" />

If you are new to this circuit, read [docs/overview.md](docs/overview.md) first (signal flow), then [hardware](docs/hardware.md) and [wiring](docs/wiring.md).

## Lessons

- [Lesson 19 — IR + stepper](../../lessons/kit-01-uno/19-ir-stepper.md)

## Goal

Decode IR codes with `IRremote` and move stepper with `Stepper` library.

## Quick start

1. Install `IRremote` (pin-compatible fork).
2. Wire ULN2003 to stepper; IR receiver on dedicated pin.
3. Upload; open Serial Monitor for decoded codes.

## Documentation

- [Overview](docs/overview.md)
- [Hardware](docs/hardware.md)
- [Wiring](docs/wiring.md)
