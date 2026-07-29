# Wiring — 06-proximity-alarms

Set `MODE` in `06-proximity-alarms.ino` to `Tilt` or `Ultrasonic`. Shared: Uno 5 V / GND to modules as labeled.

## Pin map

| Arduino | Part | Function |
|---------|------|----------|
| 5V / GND | Module power | Power both sensors and buzzer per silk |
| D12 | Active buzzer + | Alarm output (buzzer − → GND) |

### Tilt mode only

| Arduino | Part | Function |
|---------|------|----------|
| D2 | Tilt DO / SIG | Tip → logic level |

### Ultrasonic mode only

| Arduino | Part | Function |
|---------|------|----------|
| D7 | HC-SR04 TRIG | Trigger pulse out |
| D6 | HC-SR04 ECHO | Echo pulse in |
| 5V / GND | HC-SR04 VCC / GND | Power |

## Diagram

See [schematics/preview.png](../schematics/preview.png). [WOKWI.md](../../../WOKWI.md).

## Notes

- Active buzzers beep on DC HIGH; passive buzzers need `tone()` (see project 03).
- If ultrasonic always reads `999`, check Trig/Echo swap and 5 V power.
- Some tilt modules are active-LOW; invert the compare in `loopTilt` if behavior is backwards.
