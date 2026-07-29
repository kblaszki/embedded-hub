# Wiring — 12-rfid-servo

## Pin map

### RC522 (SPI)

| RC522 label | Arduino Uno | Function |
|-------------|-------------|----------|
| 3.3V (or VCC per silk) | 3.3V | Module power |
| GND | GND | Ground |
| SDA / SS / NSS | D10 | Chip select (`SS_PIN`) |
| SCK | D13 | SPI clock |
| MOSI | D11 | SPI data out from MCU |
| MISO | D12 | SPI data in to MCU |
| RST / RESET | D8 | Reset (`RST_PIN`) |
| IRQ | (unused) | Optional interrupt |

### Servo

| Servo wire | Arduino | Function |
|------------|---------|----------|
| Signal (usually yellow/orange) | D9 | `SERVO_PIN` |
| V+ (red) | 5V (or external 5 V) | Motor power |
| GND (brown/black) | GND | Common ground |

## Diagram

See [schematics/preview.png](../schematics/preview.png). [WOKWI.md](../../../WOKWI.md).

## Notes

- Present the tag parallel to the antenna; metal desks can detune the field.
- Serial Monitor @ 9600 prints `UID[0]` and the commanded angle — use that to verify tags.
- Angle range is clamped roughly 15–165° to avoid many hobby servos’ hard stops.
