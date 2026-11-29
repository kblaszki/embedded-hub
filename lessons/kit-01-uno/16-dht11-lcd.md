# Lesson 16 — DHT11 temperature and humidity sensor

**Source:** [TENSTAR ROBOT - RFID Starter Kit (Arduino UNO R3)](https://pl.aliexpress.com/item/1005005970564532.html)

## Goal

Read temperature and relative humidity from a DHT11 module and display both values on the I2C LCD.

## Materials

| Qty | name | `parts.yaml` id |
|-----|------|-----------------|
| 1 | Arduino UNO board | `arduino-uno-r3` |
| 1 | DHT11 temperature/humidity module | `dht-temp-humidity` |
| 1 | LCD 1602 with I2C backpack | `lcd1602-i2c` |
| 1 | Breadboard | `breadboard` |
| — | Jumper wires | `jumper-wires` |

## Previous knowledge

- [Lesson 14 — Rain sensor + LCD](14-rain-lcd.md)

## Key concepts

- Single-wire DHT protocol (timing-sensitive)
- Humidity % and temperature °C
- Minimum interval between reads (~2 s)

## Wiring

![DHT11 humidity/temp with I2C LCD](images/wiring/16-dht11-lcd.jpg)

| MCU / rail | Part | Notes |
|------------|------|-------|
| 5V / GND | LCD + DHT11 power |  |
| A4 / A5 | LCD SDA / SCL | I2C 0x27 |
| D3 | DHT11 DATA | Module includes pull-up |

## Electrical schematic

![Electrical schematic — DHT11 humidity/temp with I2C LCD](images/schematics/16-dht11-lcd.png)

## Libraries

- `DHT sensor library` (Adafruit or Rob Tillaart)
- `LiquidCrystal_I2C`

## Repo project

[projects/08-lcd-sensors](../../projects/08-lcd-sensors/) — set `MODE` to `Dht11`

**Details:** [docs/overview.md](../../projects/08-lcd-sensors/docs/overview.md) — signal flow, pins, and configuration.

## Notes

TENSTAR kit lists DHT11 explicitly. If your board is labeled differently, check whether `temp-sensor-module` in inventory is DHT11 or another chip (LM35/NTC).
