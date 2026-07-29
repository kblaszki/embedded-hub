# Wiring — 07-joystick-sound-relay

Set `MODE` to `Joystick` or `SoundRelay` in the sketch.

## Pin map

### Joystick mode (default)

| Arduino | Part | Function |
|---------|------|----------|
| 5V / GND | Joystick VCC / GND | Power |
| A0 | Joystick HORZ / VRx | X axis voltage |
| D9 | → 220 Ω → LED anode | PWM brightness |
| GND | LED cathode | Ground |

(Joystick VRy unused in this sketch.)

### SoundRelay mode

| Arduino | Part | Function |
|---------|------|----------|
| 5V / GND | Sound module + relay VCC/GND | Power (common GND) |
| A1 | Sound AO (analog) | Loudness sample |
| D8 | Relay IN | Coil command |
| D13 | Status LED (+ 220 Ω if external) | Mirrors relay |

Wokwi may substitute a potentiometer for the sound AO — turn it to simulate loud/quiet.

## Diagram

See [schematics/preview.png](../schematics/preview.png). [WOKWI.md](../../../WOKWI.md).

## Notes

- Relay modules often need 5 V for the coil; check if “high level trigger” matches `HIGH` = on.
- Never switch mains without a properly rated relay and safe wiring practice.
- Tune the `> 512` threshold in `loopSoundRelay` for your sensor.
