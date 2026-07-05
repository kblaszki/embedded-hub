# Overview — 08-lcd-sensors

## Behavior

- **Rain:** moisture percent on line 2 of the I2C LCD.
- **Ds18b20:** temperature on LCD; pin 13 LED on at ≥ 30 °C.
- **Dht11:** temperature and humidity on LCD.

## Configuration

```cpp
enum LcdSensorMode { Rain, Ds18b20, Dht11 };
```
