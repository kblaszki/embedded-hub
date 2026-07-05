# Hardware — 08-lcd-sensors

| Mode | Parts | Libraries |
|------|-------|-----------|
| Rain | `water-sensor`, `lcd1602-i2c` | LiquidCrystal_I2C |
| Ds18b20 | `ds18b20`, `lcd1602-i2c`, `led-5mm` | OneWire, DallasTemperature, LiquidCrystal_I2C |
| Dht11 | `dht-temp-humidity`, `lcd1602-i2c` | DHT sensor library, LiquidCrystal_I2C |

LCD I2C address typically `0x27` or `0x3F`.
