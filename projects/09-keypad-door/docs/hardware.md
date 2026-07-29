# Hardware — 09-keypad-door

## Board

| Item | Value |
|------|-------|
| MCU board | Arduino Uno |
| Voltage | 5 V |
| Clock | 16 MHz |

## Components

| Component | Qty | Role (why it is here) |
|-----------|-----|------------------------|
| 4×4 membrane keypad | 1 | 16 keys with only 8 MCU wires (matrix) |
| Common-cathode RGB LED | 1 | Immediate visual grant/deny feedback |
| Resistors on RGB (if not on module) | 3× ~220 Ω | Limit LED current per channel |
| Breadboard + jumpers | — | Prototyping |

## Why these pins

| Pins | Why |
|------|-----|
| D4–D7, D2, D3, D8, D12 | Eight free GPIOs for rows/cols — order must match `keys[][]` layout |
| D9, D10, D11 | Hardware PWM (`~`) for `analogWrite` RGB mixing |

## Libraries

| Library | Source | Role |
|---------|--------|------|
| `Keypad` | Library Manager | Matrix scan → character |
