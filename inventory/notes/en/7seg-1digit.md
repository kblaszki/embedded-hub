# 1-digit 7-segment display

## Basic information

- Name: one-digit 7-segment display.
- Model: a 10-pin package. The kit is more often common cathode. You recognise common anode when a segment lights on LOW while COM is at 5 V.
- Type: display.
- Use: one digit, a status, a counter from 0 to 9.
- How it works: seven bars and a dot are separate LEDs. The common cathode goes to ground. Each bar gets its own resistor. One resistor on COM makes the digit 1 brighter than 8.
- Manufacturer: a kit part, with no single brand.

## Technical specification

| Parameter | Value |
| --- | --- |
| Segment voltage | like a red LED, about 2 V, always through 220 Ω from 5 V |
| Segment current | about 10–15 mA with 220 Ω and 5 V |
| Common electrode | cathode to GND. The two COM pins are tied together |
| Interface | 8 GPIO pins plus ground |

## Construction and pinout

![7-segment package, common cathode](../images/7seg-1digit-pinout.svg)

Look at the front, with the DP dot at the lower right. Top row from the left: g, f, COM, a, b. Bottom row from the left: e, d, COM, c, DP. Typical package pin numbers: a=7, b=6, c=4, d=2, e=1, f=9, g=10, DP=5, COM=3 and 8.

| Pin | Where to find it | Function |
| --- | --- | --- |
| a | top bar, pin 7 | segment, through 220 Ω |
| b | upper right, pin 6 | segment |
| c | lower right, pin 4 | segment |
| d | bottom, pin 2 | segment |
| e | lower left, pin 1 | segment |
| f | upper left, pin 9 | segment |
| g | middle, pin 10 | segment |
| DP | dot, pin 5 | dot |
| COM | pin 3 and pin 8 | common cathode to GND |

## How it works, step by step

1. You tie COM to ground.
2. HIGH on a segment pin, through a resistor, lights a bar.
3. A digit is a mask of eight bits. An eight lights every bar except the dot.

## Wiring

![Uno: D2–D9 through 220 Ω, COM to GND](../images/7seg-1digit-wiring.svg)

Each segment through its own 220 Ω. COM to GND. Pins D2–D9 as in lesson 18.

| Arduino Uno | 1-digit 7-segment display | Notes |
| --- | --- | --- |
| D2 | a | 220 Ω in series |
| D3 | b | 220 Ω |
| D4 | c | 220 Ω |
| D5 | d | 220 Ω |
| D6 | e | 220 Ω |
| D7 | f | 220 Ω |
| D8 | g | 220 Ω |
| D9 | DP | 220 Ω |
| GND | COM | both common pins |

Wiring and schematic: [lesson 18](/en/components/18-seven-segment-displays/).

## Sample code

No library. The mask is for common cathode. For common anode you invert the bits and put COM at 5 V.

```cpp
const uint8_t SEG[8] = {2, 3, 4, 5, 6, 7, 8, 9};
const uint8_t DIGIT[10] = {
  0b00111111, 0b00000110, 0b01011011, 0b01001111, 0b01100110,
  0b01101101, 0b01111101, 0b00000111, 0b01111111, 0b01101111
};

void show(uint8_t mask) {
  for (uint8_t i = 0; i < 8; i++) digitalWrite(SEG[i], (mask >> i) & 1);
}

void setup() {
  for (uint8_t i = 0; i < 8; i++) pinMode(SEG[i], OUTPUT);
  show(DIGIT[3]);
}

void loop() {}
```

A digit 3 means the a–DP order is right. Random bars mean swapped pins. No light with a single resistor on COM is too little current or the wrong common electrode.

## Limitations and problems

- One resistor on COM makes digits with few bars brighter.
- Eight pins are a lot of GPIO. For several digits, a 74HC595 or a TM1637 is the better fit.
- Common anode with this mask lights the complement, not the digit.

## Applications

- A counter from 0 to 9.
- A single status digit.

## Sources

- Lesson in this repository: [lesson 18](/en/components/18-seven-segment-displays/).
