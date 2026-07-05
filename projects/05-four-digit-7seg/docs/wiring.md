# Wiring — 05-four-digit-7seg

## Pin map

### 74HC595 control (3-wire)

| Arduino | 74HC595 | Function |
|---------|---------|----------|
| D8 | DS | Serial data |
| D9 | STCP | Latch |
| D10 | SHCP | Shift clock |
| 5V | VCC, MR | Power, reset held high |
| GND | GND, OE | Ground, output enabled |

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

Each digit cathode is driven LOW through a 220 Ω resistor to enable that digit.

| Arduino | Resistor | Display | Digit |
|---------|----------|---------|-------|
| D2 | 220 Ω | DIG1 | Leftmost |
| D3 | 220 Ω | DIG2 | |
| D4 | 220 Ω | DIG3 | |
| D5 | 220 Ω | DIG4 | Rightmost |

## Notes

- Display module: common cathode, 4-digit (`attrs.common = "cathode"` in Wokwi).
- Multiplex loop: set segment pattern on the 595, enable one digit pin at a time, repeat quickly.
- See TENSTAR Lesson 9 connection diagram on the kit product page.
