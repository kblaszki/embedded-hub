# 10-rtc-alarm — RTC scheduled alarm

**Board:** Arduino Uno  
**RTC clock turns on an LED at a programmed time (Wokwi: DS1307 I2C; kit may use DS1302).**

<img src="schematics/preview.png" width="560" alt="Wokwi simulation preview — RTC scheduled alarm" />

If you are new to this circuit, read [docs/overview.md](docs/overview.md) first (signal flow), then [hardware](docs/hardware.md) and [wiring](docs/wiring.md).

## Lessons

- [Lesson 18 — RTC alarm](../../lessons/kit-01-uno/18-rtc-alarm.md)

## Goal

Set alarm time constants; LED activates when RTC matches.

## Quick start

1. Install DS1302-compatible RTC library.
2. Fit CR2032 battery on RTC module.
3. Set `ALARM_HOUR`, `ALARM_MINUTE`, `ALARM_SECOND`.
4. Upload.

## Documentation

- [Overview](docs/overview.md)
- [Hardware](docs/hardware.md)
- [Wiring](docs/wiring.md)
