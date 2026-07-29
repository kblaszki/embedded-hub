# 12-rfid-servo — RFID servo gate

**Board:** Arduino Uno  
**RC522 RFID reader moves an SG90 servo based on detected tag.**

<img src="schematics/preview.png" width="560" alt="Wokwi simulation preview — RFID servo gate" />

If you are new to this circuit, read [docs/overview.md](docs/overview.md) first (signal flow), then [hardware](docs/hardware.md) and [wiring](docs/wiring.md).

## Lessons

- [Lesson 20 — RFID + servo](../../lessons/kit-01-uno/20-rfid-servo.md)

## Goal

Swipe card or fob; servo moves to a position assigned to that UID.

## Quick start

1. Install `MFRC522` library.
2. Wire SPI (SS pin 10, RST pin 8) and servo on pin 9.
3. Upload; test with `rfid-key-fob` and `rfid-card`.

## Documentation

- [Overview](docs/overview.md)
- [Hardware](docs/hardware.md)
- [Wiring](docs/wiring.md)
