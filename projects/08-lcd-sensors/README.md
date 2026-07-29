# 08-lcd-sensors — LCD sensor readouts

**Board:** Arduino Uno  
**16×2 I2C LCD with rain, DS18B20, or DHT11 sensor modes.**

<img src="schematics/preview.png" width="560" alt="Wokwi simulation preview — I2C LCD with sensor modes" />

If you are new to this circuit, read [docs/overview.md](docs/overview.md) first (signal flow), then [hardware](docs/hardware.md) and [wiring](docs/wiring.md).

## Lessons

- [Lesson 14 — Rain + LCD](../../lessons/kit-01-uno/14-rain-lcd.md)
- [Lesson 15 — DS18B20 + LCD](../../lessons/kit-01-uno/15-ds18b20-lcd.md)
- [Lesson 16 — DHT11 + LCD](../../lessons/kit-01-uno/16-dht11-lcd.md)

## Goal

Set `MODE` to `Rain`, `Ds18b20`, or `Dht11`. Install libraries listed in [docs/hardware.md](docs/hardware.md).

## Quick start

1. Install `LiquidCrystal_I2C`, `OneWire`, `DallasTemperature`, `DHT sensor library`.
2. Set `MODE` in sketch.
3. Upload.

## Documentation

- [Overview](docs/overview.md)
- [Hardware](docs/hardware.md)
- [Wiring](docs/wiring.md)
