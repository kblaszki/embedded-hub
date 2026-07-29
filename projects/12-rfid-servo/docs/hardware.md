# Hardware — 12-rfid-servo

## Board

| Item | Value |
|------|-------|
| MCU board | Arduino Uno |
| Voltage | 5 V MCU; **RC522 logic is 3.3 V** |
| Clock | 16 MHz |

## Components

| Component | Qty | Role (why it is here) |
|-----------|-----|------------------------|
| MFRC522 RFID reader | 1 | Reads ISO14443 tags over SPI |
| RFID tags / cards | 1+ | Each has a unique UID |
| Hobby servo | 1 | Physical “gate” angle from UID |
| Breadboard + jumpers | — | Prototyping |

## Why these pins

| Pins | Why |
|------|-----|
| D11 / D12 / D13 | Hardware SPI MOSI / MISO / SCK on Uno |
| D10 | SPI SS (slave select) — `MFRC522` constructor |
| D8 | RC522 RST |
| D9 | Servo library signal (PWM timer) |

## Power notes

- Prefer **3.3 V** for RC522 VCC (Wokwi diagram uses `3.3V`). Some “5 V tolerant” boards still prefer 3.3 V — follow your module label.
- Servos can draw large current spikes: USB-only power may brown out the Uno; use a separate 5 V supply for the servo with **common GND** when possible.

## Libraries

| Library | Source | Role |
|---------|--------|------|
| `SPI` | Built-in | Bus to RC522 |
| `MFRC522` | Library Manager | Card detect + UID |
| `Servo` | Built-in | Pulse angle on D9 |
