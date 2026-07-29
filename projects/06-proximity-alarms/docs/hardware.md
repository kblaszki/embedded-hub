# Hardware — 06-proximity-alarms

## Board

| Item | Value |
|------|-------|
| MCU board | Arduino Uno |
| Voltage | 5 V |
| Clock | 16 MHz |

## Components

| Component | Qty | Role (why it is here) |
|-----------|-----|------------------------|
| Tilt / ball switch module | 1 | Mechanical orientation → open/closed → digital HIGH/LOW |
| HC-SR04 ultrasonic | 1 | Distance via sound pulse timing (Ultrasonic mode) |
| Active buzzer | 1 | Alarm sound when driven HIGH (DC tone module) |
| Breadboard + jumpers | — | Prototyping |

Wire only the parts for the `MODE` you select (Wokwi may show both).

## Why these pins

| Pins | Why |
|------|-----|
| D2 | Any digital input for tilt |
| D6 / D7 | Echo needs `pulseIn` (input); Trig is a short output pulse — any free GPIOs |
| D12 | Any digital output for an active buzzer |

No PWM or I2C required.

## Libraries

None (built-in `digitalRead` / `digitalWrite` / `pulseIn`).
