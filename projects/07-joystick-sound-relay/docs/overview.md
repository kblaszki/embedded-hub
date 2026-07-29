# Overview — 07-joystick-sound-relay

## Summary

One sketch, two demos (`MODE`): joystick X-axis dims an LED with PWM, or a sound sensor (analog) closes a relay when the reading is “loud.” Lessons 12–13 share this project.

## Signal flow

### Joystick mode

```mermaid
flowchart LR
  joy["Joystick HORZ pot"] --> a0["A0 analogRead"]
  a0 --> mapv["map to 0-255"]
  mapv --> pwm["analogWrite D9"]
  pwm --> led[LED brightness]
```

### SoundRelay mode

```mermaid
flowchart LR
  sound["Sound module analog"] --> a1["A1 analogRead"]
  a1 --> thr{"greater than 512"}
  thr --> relay["RELAY_PIN D8"]
  thr --> status["STATUS_LED D13"]
```

The relay IN pin is a logic-level command; the relay coil/contacts switch a separate load (follow module ratings).

## Behavior

1. Set `MODE` to `Joystick` or `SoundRelay`.
2. Joystick: continuously map A0 → PWM on D9.
3. SoundRelay: if A1 > 512, energize relay and status LED; else release. Tune `512` for your module.

## Configuration

| Constant | Default | Purpose |
|----------|---------|---------|
| `MODE` | `Joystick` | `Joystick` or `SoundRelay` |
| `JOY_X_PIN` | A0 | Joystick horizontal axis |
| `LED_PIN` | 9 | PWM LED |
| `SOUND_PIN` | A1 | Sound analog |
| `RELAY_PIN` | 8 | Relay module IN |
| `STATUS_LED_PIN` | 13 | Onboard / external status LED |

## Related lessons

- [Lesson 12 — Joystick](../../lessons/kit-01-uno/12-joystick.md)
- [Lesson 13 — Sound + relay](../../lessons/kit-01-uno/13-sound-relay.md)
