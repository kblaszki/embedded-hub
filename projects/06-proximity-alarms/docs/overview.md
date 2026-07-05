# Overview — 06-proximity-alarms

## Behavior

- **Tilt:** buzzer on while tilt switch is closed.
- **Ultrasonic:** buzzer on when HC-SR04 range is below 50 cm.

## Configuration

```cpp
enum AlarmMode { Tilt, Ultrasonic };
constexpr AlarmMode MODE = Tilt;
```
