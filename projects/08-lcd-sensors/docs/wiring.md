# Wiring — 08-lcd-sensors

## I2C LCD (all modes)

| Uno | LCD backpack |
|-----|--------------|
| 5 V | VCC |
| GND | GND |
| A4 (SDA) | SDA |
| A5 (SCL) | SCL |

## Rain mode (default)

| Pin | Connect |
|-----|---------|
| A0 | Rain / moisture sensor analog out |

## DS18B20 mode

| Pin | Connect |
|-----|---------|
| 2 | DS18B20 DQ |
| — | 4.7 kΩ from DQ to 5 V |

## DHT11 mode

| Pin | Connect |
|-----|---------|
| 3 | DHT data (Wokwi uses `wokwi-dht22` stand-in) |

## Alarm LED (DS18B20 temp threshold)

| Pin | Connect |
|-----|---------|
| 13 | LED anode via 220 Ω; cathode → GND |

Set `MODE` in the sketch to `Rain`, `Ds18b20`, or `Dht11`.
