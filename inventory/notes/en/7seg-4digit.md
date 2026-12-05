# 4-digit 7-segment display

## Basic information

- Name: four-digit 7-segment display.
- Model: either a bare 12-pin package for multiplexing, or a TM1637 module with four pins. Count the pins before you pick a sketch.
- Type: display.
- Use: a clock, a counter, a voltage in four digits.
- How it works: four digits share the same bars. Either you enable one digit for about 2 ms and switch them faster than the eye follows, or a TM1637 does that itself and you send two wires.
- Manufacturer: a kit part, with no single brand.

## Technical specification

| Parameter | Value |
| --- | --- |
| 12-pin variant | 8 segments plus 4 digit selects. A 220 Ω resistor on every bar |
| TM1637 variant | 4 pins: VCC, GND, CLK, DIO. The resistors are on the module |
| Voltage | 5 V |
| Multiplex | about 2 ms per digit, otherwise the image flickers |

## Construction and pinout

![12-pin package, front view, dot on the right](../images/7seg-4digit-pinout.svg)

This is the bare package in the catalog: four digits, six pins on the top and six on the bottom. You look at the front. Top row, left to right: 12 DIG1, 11 a, 10 f, 9 DIG2, 8 DIG3, 7 b. Bottom row, left to right: 1 e, 2 d, 3 DP, 4 c, 5 g, 6 DIG4. A TM1637 module is a different board, with four pins in one row, and it does not use this drawing.

| Pin | Where to find it | Function |
| --- | --- | --- |
| 12 DIG1 | top, far left | digit 1 select |
| 11 a | top | segment a, through 220 Ω |
| 10 f | top | segment f, through 220 Ω |
| 9 DIG2 | top | digit 2 select |
| 8 DIG3 | top | digit 3 select |
| 7 b | top, far right | segment b, through 220 Ω |
| 1 e | bottom, far left | segment e, through 220 Ω |
| 2 d | bottom | segment d, through 220 Ω |
| 3 DP | bottom | decimal point, through 220 Ω |
| 4 c | bottom | segment c, through 220 Ω |
| 5 g | bottom | segment g, through 220 Ω |
| 6 DIG4 | bottom, far right | digit 4 select |

## How it works, step by step

1. You count the pins.
2. With four pins you send digits to the TM1637. The chip multiplexes by itself.
3. With twelve pins you keep only one digit enabled and change it about every 2 ms.

## Wiring

![12 separate wires: segments through 220 Ω, digits on D10–D13](../images/7seg-4digit-wiring.svg)

Every segment has its own 220 Ω. Every digit has its own select pin. On a common-cathode package, LOW on a DIG pin enables that digit.

| Arduino Uno | 4-digit 7-segment display | Notes |
| --- | --- | --- |
| D2 | 11 a | 220 Ω |
| D3 | 7 b | 220 Ω |
| D4 | 4 c | 220 Ω |
| D5 | 2 d | 220 Ω |
| D6 | 1 e | 220 Ω |
| D7 | 10 f | 220 Ω |
| D8 | 5 g | 220 Ω |
| D9 | 3 DP | 220 Ω |
| D10 | 12 DIG1 | digit select |
| D11 | 9 DIG2 | digit select |
| D12 | 8 DIG3 | digit select |
| D13 | 6 DIG4 | digit select |

Wiring and schematic: [lesson 18](/en/components/18-seven-segment-displays/).

## Sample code

The drawing above is the bare 12-pin package. The sketch below is for a different part: a four-pin TM1637 module with CLK and DIO. Do not mix the two.

For the four-pin module: the TM1637Display library. For the bare package in the drawing, enable one digit at a time and do not use a long `delay`.

```cpp
#include <TM1637Display.h>

TM1637Display disp(2, 3);

void setup() {
  disp.setBrightness(2);
  disp.showNumberDec(1234);
}

void loop() {}
```

The number 1234 means this is a TM1637 and CLK/DIO are right. Nothing lights on a bare 12-pin package, because this sketch is not for it. Brightness 7 is harsh. Leave it at 2.

## Limitations and problems

- A long `delay` while multiplexing a bare package blanks three digits or flickers.
- A TM1637 and a bare package do not share code.
- The colon on a clock module is a separate segment, and not every library drives it.

## Applications

- An HH:MM clock.
- A four-digit counter.

## Sources

- Lesson in this repository: [lesson 18](/en/components/18-seven-segment-displays/).
