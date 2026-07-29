# Hardware — 08-lcd-sensors

## Board

| Item | Value |
|------|-------|
| MCU board | Arduino Uno |
| Voltage | 5 V |
| Clock | 16 MHz |

## Components

| Component | Qty | Role (why it is here) |
|-----------|-----|------------------------|
| 16×2 LCD + I2C backpack | 1 | Human-readable output without 6+ GPIO data lines |
| Rain / moisture sensor | 1 | Analog wetness for Rain mode |
| DS18B20 | 1 | Digital temperature (OneWire) |
| 4.7 kΩ resistor | 1 | Required OneWire pull-up on DQ |
| DHT11 (or kit DHT) | 1 | Combined temp + humidity |
| LED + 220 Ω | 1 | Over-temperature flag in DS18B20 mode |

## Why these pins

| Pins | Why |
|------|-----|
| A4 / A5 | Hardware I2C (SDA / SCL) on Uno — fixed for the LCD backpack |
| A0 | ADC for rain analog out |
| D2 | OneWire bit-bang (any GPIO; 2 is conventional here) |
| D3 | DHT single-wire data |
| D13 | Alarm LED |

## Libraries

| Library | Source | Role |
|---------|--------|------|
| `Wire` | Built-in | I2C |
| `LiquidCrystal_I2C` | Library Manager | LCD text |
| `OneWire` + `DallasTemperature` | Library Manager | DS18B20 |
| `DHT sensor library` | Library Manager | DHT11/22 |
