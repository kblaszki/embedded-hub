# Wiring — 08-lcd-sensors

Always wire the I2C LCD. Add only the sensor for your `MODE`.

## Pin map

### I2C LCD (all modes)

| Arduino | LCD backpack | Function |
|---------|--------------|----------|
| 5V | VCC | Power |
| GND | GND | Ground |
| A4 | SDA | I2C data |
| A5 | SCL | I2C clock |

If the screen stays blank, run an I2C scanner or try `LCD_ADDRESS` `0x3F` instead of `0x27`.

### Rain mode

| Arduino | Part | Function |
|---------|------|----------|
| A0 | Rain AO / S | Moisture voltage |
| 5V / GND | Sensor VCC / GND | Power |

### DS18B20 mode

| Arduino | Part | Function |
|---------|------|----------|
| D2 | DQ | OneWire data |
| 5V | VDD (if 3-pin) | Power (some probes are parasitic-powered) |
| GND | GND | Ground |
| — | 4.7 kΩ DQ→5V | Pull-up (required) |
| D13 | → 220 Ω → LED | Temp alarm |

### DHT11 mode

| Arduino | Part | Function |
|---------|------|----------|
| D3 | DATA | Sensor data |
| 5V / GND | VCC / GND | Power |

Wokwi may use `wokwi-dht22` as a stand-in part.

## Diagram

See [schematics/preview.png](../schematics/preview.png). [WOKWI.md](../../../WOKWI.md).

## Notes

- Only one `MODE` runs; unused sensors can stay unwired.
- Rain `map(moisture, 0, 1023, 100, 0)` assumes higher ADC = drier — invert if your module is opposite.
- DHT needs ~2 s between reads (`delay(2000)` in the sketch).
