# Wiring — 10-rtc-alarm

## Pin map — Wokwi / this sketch (DS1307 I2C)

| Arduino | DS1307 module | Function |
|---------|---------------|----------|
| 5V | VCC | Power |
| GND | GND | Ground |
| A4 | SDA | I2C data |
| A5 | SCL | I2C clock |

| Arduino | LED path | Function |
|---------|----------|----------|
| D13 | → 220 Ω → LED anode | Alarm output |
| GND | LED cathode | Ground |

## Kit DS1302 (hardware, different sketch needed)

Typical module labels (confirm silk on your board):

| Arduino (example) | DS1302 | Function |
|-------------------|--------|----------|
| 5V | VCC | Power |
| GND | GND | Ground |
| Any GPIO | CLK | Serial clock |
| Any GPIO | DAT / IO | Serial data |
| Any GPIO | RST / CE | Chip enable |

Do **not** plug a DS1302 into A4/A5 expecting this `RTC_DS1307` sketch to work.

## Diagram

See [schematics/preview.png](../schematics/preview.png) (DS1307). Simulation: [WOKWI.md](../../../WOKWI.md).

## Notes

- Install the backup battery before expecting time to survive resets.
- Uno I2C already has onboard pull-ups on many boards; external pull-ups on the module are fine.
- Pin 13 drives both the external LED (if wired) and the Uno’s built-in LED.
