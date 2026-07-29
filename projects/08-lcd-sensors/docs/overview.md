# Overview — 08-lcd-sensors

## Summary

One sketch, three demos (`MODE`): show rain/moisture %, DS18B20 temperature (with LED alarm), or DHT11 temp/humidity on a 16×2 I2C LCD. Lessons 14–16 share this project. The LCD bus is shared; only the selected sensor is active in code.

## Signal flow

### Shared LCD path

```mermaid
flowchart LR
  i2c["A4 A5 hardware I2C"] --> lcd["LCD backpack LCD_ADDRESS"]
  lcd --> print[LiquidCrystal_I2C]
```

### Rain mode

```mermaid
flowchart LR
  rain[Rain probe] --> a0["A0 analogRead"]
  a0 --> pct["map to wetter percent"]
  pct --> lcd[LCD line 2]
```

### DS18B20 mode

```mermaid
flowchart LR
  ds["DS18B20 DQ D2"] --> lib[OneWire DallasTemperature]
  lib --> lcd[LCD temp]
  lib --> alarm{"temp ge TEMP_ALARM_C"}
  alarm --> led["D13 LED"]
```

### DHT11 mode

```mermaid
flowchart LR
  dht["DHT data D3"] --> lib[DHT library]
  lib --> lcd["LCD temp + humidity"]
```

(Wokwi may use a DHT22 part as a stand-in; API still reads via `DHT`.)

## Behavior

1. Set `MODE` to `Rain`, `Ds18b20`, or `Dht11`.
2. `setup` initializes I2C LCD (and the sensor for that mode).
3. `loop` refreshes the display on a delay suited to the sensor (DHT needs longer gaps).

## Configuration

| Constant | Default | Purpose |
|----------|---------|---------|
| `MODE` | `Rain` | Which sensor demo runs |
| `RAIN_PIN` | A0 | Moisture analog |
| `DS18B20_PIN` | 2 | OneWire DQ |
| `DHT_PIN` | 3 | DHT data |
| `ALARM_LED_PIN` | 13 | Temp alarm LED |
| `TEMP_ALARM_C` | 30.0 | DS18B20 LED threshold |
| `LCD_ADDRESS` | `0x27` | I2C address (try `0x3F` if blank) |

## Related lessons

- [Lesson 14 — Rain + LCD](../../lessons/kit-01-uno/14-rain-lcd.md)
- [Lesson 15 — DS18B20](../../lessons/kit-01-uno/15-ds18b20.md)
- [Lesson 16 — DHT11](../../lessons/kit-01-uno/16-dht11.md)
