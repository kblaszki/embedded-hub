# Wiring — 10-rtc-alarm

Hardware kit uses **DS1302** (3-wire). Wokwi diagram uses **DS1307** (I2C) as the closest supported RTC module.

| DS1307 (Wokwi) | Uno |
|----------------|-----|
| VCC | 5 V |
| GND | GND |
| SDA | A4 |
| SCL | A5 |

| Alarm LED | Uno |
|-----------|-----|
| Anode via 220 Ω | 13 |
| Cathode | GND |

For real DS1302 wiring, follow module silkscreen (CLK, DAT, RST).
