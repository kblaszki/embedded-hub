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

![TM1637: VCC, GND, CLK, DIO](../images/7seg-4digit-pinout.svg)

A TM1637 module has four pins in a row, labeled. A bare package has six pins on the top and six on the bottom: segments and DIG1–DIG4. Do not mix the two sketches.

| Pin | Where to find it | Function |
| --- | --- | --- |
| VCC | the 4-pin module | 5 V |
| GND | the 4-pin module | ground |
| CLK | the TM1637 module | clock |
| DIO | the TM1637 module | data |

A bare 12-pin package has no CLK and DIO pins. Then the segments go through resistors, and you enable the digits one after another from D10–D13.

## How it works, step by step

1. You count the pins.
2. With four pins you send digits to the TM1637. The chip multiplexes by itself.
3. With twelve pins you keep only one digit enabled and change it about every 2 ms.

## Wiring

![Uno: D2 to CLK, D3 to DIO](../images/7seg-4digit-wiring.svg)

Below is the TM1637 variant, because that is what most four-wire modules look like. A bare package is wired like the one-digit display, plus four digit-select pins.

| Arduino Uno | 4-digit 7-segment display | Notes |
| --- | --- | --- |
| 5V | VCC | module supply |
| GND | GND | ground |
| D2 | CLK | TM1637 clock |
| D3 | DIO | TM1637 data |

Wiring and schematic: [lesson 18](/en/components/18-seven-segment-displays/).

## Sample code

For the four-pin module: the TM1637Display library. For a bare package: the SevSeg library, or your own digit switching in `loop` with no long `delay`.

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
