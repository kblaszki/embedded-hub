# Hardware — 07-joystick-sound-relay

## Board

| Item | Value |
|------|-------|
| MCU board | Arduino Uno |
| Voltage | 5 V |
| Clock | 16 MHz |

## Components

| Component | Qty | Role (why it is here) |
|-----------|-----|------------------------|
| Analog joystick | 1 | Two pots (X/Y); here only X (HORZ) sets brightness |
| LED + 220 Ω | 1 | Visible PWM output |
| Sound / microphone module | 1 | Analog (or digital) loudness for SoundRelay mode |
| Relay module | 1 | Isolates a higher-power load from the MCU pin |
| Status LED (optional) | 1 | Shows relay state (D13 can use Uno built-in) |

## Why these pins

| Pins | Why |
|------|-----|
| A0 / A1 | ADC inputs for pots / analog sound |
| D9 | Hardware PWM (`~`) for `analogWrite` LED dimming |
| D8 | Any digital out for relay IN |
| D13 | Convenient status LED |

## Libraries

None (built-in ADC + PWM).
