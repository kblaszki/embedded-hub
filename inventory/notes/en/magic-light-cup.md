# Magic light cup

## Basic information

- Name: a tilt module with an LED.
- Model: a kit board, four pins G, +, S, L. The box sometimes includes two, because the “pouring” effect shows up as a pair.
- Type: a sensor and an LED on one board.
- Use: a tilt that turns one LED off and the other on.
- How it works: a tilt contact puts a level on S. The LED on L is separate. The module does not pour light by itself. The sketch does that: it reads S and sets PWM on the other board's L.
- Manufacturer: a kit module, with no single brand.

## Technical specification

| Parameter | Value |
| --- | --- |
| Voltage | 5 V |
| S | tilt output |
| L | LED anode, you drive it like a normal LED |
| Interface | GPIO, a level plus PWM |

## Construction and pinout

![Light cup: G, +, S, L](../images/magic-light-cup-pinout.svg)

Four pins in a row: G, +, S, L. The LED and a ball or a mercury bead are on the board. Do not open the tube.

| Pin | Where to find it | Function |
| --- | --- | --- |
| G | labeled G | ground |
| + | labeled + | 5 V |
| S | labeled S | tilt state |
| L | labeled L | LED, PWM |

## How it works, step by step

1. A tilt changes S.
2. The sketch reads S on one board.
3. PWM on the other board's L rises, and on the first board it falls.

## Wiring

![Uno: D2 to S, D9 to L](../images/magic-light-cup-wiring.svg)

One board: S to D2, L to D9. A second board, if you have it: its own pins, shared + and G.

| Arduino Uno | Magic light cup | Notes |
| --- | --- | --- |
| 5V | + | supply |
| GND | G | ground |
| D2 | S | tilt |
| D9 | L | LED PWM |

Wiring and schematic: [lesson 10](/en/components/10-motion-shock-tilt-switches/).

## Sample code

No library. This sketch drives one board.

```cpp
void setup() {
  pinMode(2, INPUT);
  pinMode(9, OUTPUT);
}

void loop() {
  analogWrite(9, digitalRead(2) == LOW ? 255 : 0);
}
```

The LED lights in one orientation and goes out in the other. If it is backwards, swap the test. The second board gets the opposite PWM if you want the pouring effect.

## Limitations and problems

- A mercury tube, if that is the variant, is not for breaking open.
- Shaking bounces S, the same way a tilt switch does.

## Applications

- A pair of boards imitating poured light.
- A position indicator.

## Sources

- Lesson in this repository: [lesson 10](/en/components/10-motion-shock-tilt-switches/).
