# Dual-color LED

## Basic information

- Name: a two-color LED, the kit's other variant.
- Model: either three legs with a common electrode, or two legs and a color that depends on the current direction.
- Type: diode.
- Use: two colors. The two-leg variant cannot light both at once.
- How it works: with two legs, two LEDs sit back to back. Current one way lights one color, the other way the other color. With three legs it is like `led-dual-3mm-cc`, except the size and the common electrode may differ.
- Manufacturer: a kit part.

## Technical specification

| Parameter | Value |
| --- | --- |
| 2 legs | color from the direction, one 220 Ω resistor |
| 3 legs | a common electrode plus two channels |
| Current | limited by the resistor |

## Construction and pinout

![Dual color: current direction, or three legs](../images/led-dual-color-pinout.svg)

Count the legs. Two: in series with 220 Ω between a pin and ground, and the other color by reversing the ends, or by a second pin on the other side in a two-pin bridge. Three: like the 3 mm dual LED.

| Pin | Where to find it | Function |
| --- | --- | --- |
| A | one leg, or channel 1 | the first color |
| B | the other leg, or channel 2 | the second color, or the common |

## How it works, step by step

1. You settle whether there are two legs or three.
2. With two: current one way, a resistor in series.
3. The opposite direction changes the color.

## Wiring

![D8 through 220 Ω](../images/led-dual-color-wiring.svg)

The safe two-leg variant: D8, 220 Ω, the LED, GND. You check the other color by reversing the LED. A bridge of D8 and D9 needs the series resistor, and never both pins HIGH without it.

| Arduino Uno | Dual-color LED | Notes |
| --- | --- | --- |
| D8 | nóżka A | through 220 Ω |
| GND | nóżka B | one color |

Wiring and schematic: [lesson 13](/en/components/13-rgb-and-dual-color-leds/).

## Sample code

One color. You check the other by reversing the part, if it has two legs.

```cpp
void setup() { pinMode(8, OUTPUT); }

void loop() {
  digitalWrite(8, HIGH);
  delay(400);
  digitalWrite(8, LOW);
  delay(400);
}
```

One color on HIGH. After you reverse the LED, the other color. Neither: the resistor was missing in the past, or the wrong leg on the three-pin version.

## Limitations and problems

- Two legs cannot make both colors at once.
- Two GPIO pins with no resistor, both HIGH, short the pins through the LEDs.

## Applications

- A direction indicator, or a two-state lamp.

## Sources

- Lesson in this repository: [lesson 13](/en/components/13-rgb-and-dual-color-leds/).
