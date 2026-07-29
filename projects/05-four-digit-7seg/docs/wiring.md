# Wiring — 05-four-digit-7seg

## Pin map

### 74HC595 control (3-wire)

| Arduino | 74HC595 | Function |
|---------|---------|----------|
| D8 | DS | Serial data |
| D9 | STCP | Latch |
| D10 | SHCP | Shift clock |
| 5V | VCC, MR | Power; master reset held inactive |
| GND | GND, OE | Ground; outputs enabled |

### Segments via 74HC595 (LSBFIRST, `0bABCDEFGX`)

| 74HC595 | Display | Segment |
|---------|---------|---------|
| Q0 | DP | Decimal point |
| Q1 | G | Middle |
| Q2 | F | Top-left |
| Q3 | E | Bottom-left |
| Q4 | D | Bottom |
| Q5 | C | Bottom-right |
| Q6 | B | Top-right |
| Q7 | A | Top |

Same bit order as [04-shift-register](../04-shift-register/) `SEGMENT_DIGITS`.

### Digit select (multiplex, common cathode)

Drive a digit **LOW** (through 220 Ω) to turn it on; keep others **HIGH**.

| Arduino | Resistor | Display | Digit |
|---------|----------|---------|-------|
| D2 | 220 Ω | DIG1 | Leftmost |
| D3 | 220 Ω | DIG2 | |
| D4 | 220 Ω | DIG3 | |
| D5 | 220 Ω | DIG4 | Rightmost |

## Diagram

See [schematics/preview.png](../schematics/preview.png). [WOKWI.md](../../../WOKWI.md).

## Notes

- Module must be **common cathode** (Wokwi `attrs.common = "cathode"`).
- If digits ghost or look dim, check multiplex timing and that only one DIG is low at a time.
- Kit Lesson 9 diagram on the product page is an alternate visual of the same nets.
