# Wiring — 09-keypad-door

## Pin map

### Keypad matrix

Matches `rowPins` / `colPins` in `09-keypad-door.ino` and Wokwi:

| Keypad | Arduino | Sketch array |
|--------|---------|--------------|
| R1 | D4 | `rowPins[0]` |
| R2 | D5 | `rowPins[1]` |
| R3 | D6 | `rowPins[2]` |
| R4 | D7 | `rowPins[3]` |
| C1 | D2 | `colPins[0]` |
| C2 | D3 | `colPins[1]` |
| C3 | D8 | `colPins[2]` |
| C4 | D12 | `colPins[3]` |

If keys come out wrong, swap row/col order to match your ribbon pinout (often printed on the flex tail).

### RGB (common cathode)

| Arduino | RGB | Function |
|---------|-----|----------|
| D9 | R | Red PWM |
| D10 | G | Green PWM |
| D11 | B | Blue PWM |
| GND | COM / cathode | Common |

Use series resistors if the LED is bare (not a module with built-ins).

## Diagram

See [schematics/preview.png](../schematics/preview.png). [WOKWI.md](../../../WOKWI.md).

## Notes

- Common-**anode** RGB would invert PWM logic and tie COM to 5 V — this project assumes **cathode** (COM → GND), same as Wokwi `common: cathode`.
- `#` submits early; `*` clears (see sketch).
