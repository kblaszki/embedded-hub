# 06-proximity-alarms — Tilt and ultrasonic alarms

**Board:** Arduino Uno  
**Tilt switch or HC-SR04 distance threshold drives an active buzzer.**

<img src="schematics/preview.png" width="560" alt="Wokwi simulation preview — tilt or ultrasonic proximity alarm" />

If you are new to this circuit, read [docs/overview.md](docs/overview.md) first (signal flow), then [hardware](docs/hardware.md) and [wiring](docs/wiring.md).

## Lessons

- [Lesson 10 — Tilt sensor](../../lessons/kit-01-uno/10-tilt-sensor.md)
- [Lesson 11 — Ultrasonic](../../lessons/kit-01-uno/11-ultrasonic.md)

## Goal

Set `MODE` to `Tilt` or `Ultrasonic` to match the wired demo.

## Quick start (Arduino IDE)

1. Open `projects/06-proximity-alarms/`.
2. Set `MODE` in `06-proximity-alarms.ino`.
3. Wire per [docs/wiring.md](docs/wiring.md).
4. Upload.

## Expected behavior

**Tilt:** Buzzer on when tilt switch detects inclination.

**Ultrasonic:** Buzzer on when object closer than 50 cm (TODO: complete pulse timing).

## Documentation

- [Overview](docs/overview.md)
- [Hardware](docs/hardware.md)
- [Wiring](docs/wiring.md)
