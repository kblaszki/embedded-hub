# Wiring — 06-proximity-alarms

## Tilt mode

| Pin | Connect |
|-----|---------|
| 2 | Tilt module digital out |
| 12 | Active buzzer |

## Ultrasonic mode

| Pin | Connect |
|-----|---------|
| 7 | HC-SR04 TRIG |
| 6 | HC-SR04 ECHO |
| 12 | Active buzzer |

Both tilt switch and HC-SR04 appear in the Wokwi diagram; set `MODE` to `Tilt` or `Ultrasonic` in the sketch.
