# Wiring — 07-joystick-sound-relay

## Joystick mode (default)

| Pin | Connect |
|-----|---------|
| A0 | Joystick HORZ (horizontal / X axis) |
| 9 | LED anode via 220 Ω; cathode → GND |

## Sound relay mode

| Pin | Connect |
|-----|---------|
| A1 | Sound module analog out (Wokwi: potentiometer stand-in) |
| 8 | Relay IN |
| 13 | Status LED anode via 220 Ω; cathode → GND |

Relay module: VCC → 5 V, GND → GND.

Set `MODE` in the sketch to `Joystick` or `SoundRelay`.
