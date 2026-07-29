# Overview — 06-proximity-alarms

## Summary

One sketch, two demos (`MODE`): a tilt switch sounds a buzzer when tipped, or an HC-SR04 ultrasonic sensor sounds the buzzer when something is closer than a distance threshold. Lessons 10–11 share this project.

## Signal flow

### Tilt mode

```mermaid
flowchart LR
  tilt[Tilt module] --> d2["D2 TILT_PIN"]
  d2 --> sketch[digitalRead]
  sketch --> buzz["D12 BUZZER_PIN"]
```

When the module reports HIGH (orientation depends on module silk), the active buzzer is driven HIGH.

### Ultrasonic mode

```mermaid
flowchart LR
  trig["TRIG D7 pulse"] --> sonar[HC-SR04]
  sonar --> echo["ECHO D6 pulseIn"]
  echo --> cm["distance_cm approx durationUs / 58"]
  cm --> buzz["D12 if under threshold"]
```

`/ 58` is the common rule of thumb: sound speed ≈ 343 m/s → ~58 µs per cm round trip.

## Behavior

1. Set `constexpr AlarmMode MODE = Tilt;` or `Ultrasonic` at the top of the sketch.
2. `setup` configures only the pins for that mode.
3. `loop` either mirrors tilt → buzzer, or samples sonar every `SONAR_SAMPLE_MS` and compares to the threshold.

## Configuration

| Constant | Default | Purpose |
|----------|---------|---------|
| `MODE` | `Tilt` | `Tilt` or `Ultrasonic` |
| `TILT_PIN` | 2 | Tilt digital output |
| `BUZZER_PIN` | 12 | Active buzzer |
| `TRIG_PIN` | 7 | HC-SR04 trigger |
| `ECHO_PIN` | 6 | HC-SR04 echo |
| `DISTANCE_THRESHOLD_CM` | 50 | Alarm if closer than this |
| `SONAR_SAMPLE_MS` | 100 | Pause between ultrasonic reads |

## Related lessons

- [Lesson 10 — Tilt sensor](../../lessons/kit-01-uno/10-tilt-sensor.md)
- [Lesson 11 — Ultrasonic](../../lessons/kit-01-uno/11-ultrasonic.md)
