# RGB LED module

## Basic information

- Name: an RGB LED on a board.
- Model: a module with R, G, B, and a common pin. The common pin may be cathode or anode. The silkscreen decides.
- Type: diode.
- Use: a color without soldering four legs.
- How it works: like `rgb-led-cc`, except the common pin is labeled. Some boards already have resistors. A second 220 Ω only makes it dimmer.
- Manufacturer: a kit module.

## Technical specification

| Parameter | Value |
| --- | --- |
| Voltage | 5 V through a resistor, if the board does not have one |
| Pins | R, G, B, and a common − or + |
| PWM | three channels |

## Construction and pinout

![RGB module: R, G, B, and common](../images/rgb-led-module-pinout.svg)

Labels R, G, B, and a minus or a plus. Minus is common cathode. Plus is common anode.

| Pin | Where to find it | Function |
| --- | --- | --- |
| R | labeled R | red |
| G | labeled G | green |
| B | labeled B | blue |
| − / + | the common pin | GND or 5 V, matching the label |

## How it works, step by step

1. The common pin matches the label: minus to GND, plus to 5 V.
2. The channels get PWM.
3. With common anode, a low level lights the LED.

## Wiring

![Three PWM pins and the common pin](../images/rgb-led-module-wiring.svg)

For common cathode, as in the table. For anode, the common pin goes to 5 V, and the code uses `255 - value`.

| Arduino Uno | RGB LED module | Notes |
| --- | --- | --- |
| D9 | R | 220 Ω, if the board does not have it |
| D10 | G | 220 Ω |
| D11 | B | 220 Ω |
| GND | − | common cathode. For anode this pin is 5 V |

Wiring and schematic: [lesson 13](/en/components/13-rgb-and-dual-color-leds/).

## Sample code

The common-cathode sketch. For anode, subtract the value from 255.

```cpp
void setup() {}

void loop() {
  analogWrite(9, 40);
  analogWrite(10, 40);
  analogWrite(11, 0);
}
```

A yellow dot is red plus green. Another hue means R and G are swapped. No light with the common pin on ground and warm resistors: this is anode, put the common pin on 5 V.

## Limitations and problems

- A second resistor, when the board already has one, only dims it.
- Anode and cathode do not share one sketch without an inversion.

## Applications

- A status color on a module, without hunting for the longest leg.

## Sources

- Lesson in this repository: [lesson 13](/en/components/13-rgb-and-dual-color-leds/).
