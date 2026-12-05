# SMD RGB LED

## Basic information

- Name: an SMD RGB LED on a breakout.
- Model: a small module from the 45-sensor kit. The common electrode may differ from `rgb-led-module`.
- Type: diode.
- Use: the same color, on a smaller board.
- How it works: three dice in one SMD package. Pins R, G, B, and a common. Without a label you will not guess the anode. A one-channel test settles it.
- Manufacturer: a kit module.

## Technical specification

| Parameter | Value |
| --- | --- |
| Pins | R, G, B, common |
| Resistor | on the board, or 220 Ω outside |
| Current | a smaller die. Do not feed it like a large 5 mm LED with no resistor |

## Construction and pinout

![SMD RGB: R, G, B, COM](../images/rgb-led-smd-pinout.svg)

Labels next to the pads. The common pin may be marked minus or plus. Follow the label.

| Pin | Where to find it | Function |
| --- | --- | --- |
| R | labeled R | red |
| G | labeled G | green |
| B | labeled B | blue |
| COM | common | as labeled |

## How it works, step by step

1. You connect the common pin as labeled.
2. One channel through a resistor, if the board does not have one.
3. The rest is the same as the RGB module.

## Wiring

![Three PWM channels](../images/rgb-led-smd-wiring.svg)

The same pins D9, D10, D11.

| Arduino Uno | SMD RGB LED | Notes |
| --- | --- | --- |
| D9 | R | channel |
| D10 | G | channel |
| D11 | B | channel |
| GND albo 5V | COM | as printed |

Wiring and schematic: [lesson 13](/en/components/13-rgb-and-dual-color-leds/).

## Sample code

The same sketch as `rgb-led-module`, once you know anode or cathode.

```cpp
void setup() {}

void loop() {
  analogWrite(11, 40);
}
```

A blue dot means B is on D11 and the common electrode matches the cathode sketch. Dark: reverse the common pin or the logic.

## Limitations and problems

- The small die does not take the current of a large LED.
- The board is easy to plug in backwards, because it is square.

## Applications

- A color where the large module does not fit.

## Sources

- Lesson in this repository: [lesson 13](/en/components/13-rgb-and-dual-color-leds/).
