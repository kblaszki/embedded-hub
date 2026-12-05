# 3 mm dual-color LED

## Basic information

- Name: a 3 mm two-color LED, common cathode.
- Model: a module or a diode from the kit, two colors and a common cathode.
- Type: diode.
- Use: two states, for example busy and free, without a third color.
- How it works: two LEDs, one cathode. You light one or the other. Both at once make a mix, if both colors share the lens.
- Manufacturer: a kit part.

## Technical specification

| Parameter | Value |
| --- | --- |
| Common | cathode to GND |
| Resistor | 220 Ω on each color |
| Size | 3 mm, less current than a large LED for the same sense of brightness |

## Construction and pinout

![Dual color: two anodes and a cathode](../images/led-dual-3mm-cc-pinout.svg)

Three leads. The middle one, or the one marked minus, is the cathode. The two outer ones are the two colors.

| Pin | Where to find it | Function |
| --- | --- | --- |
| C1 | the first color | through 220 Ω |
| COM | middle, or minus | cathode to GND |
| C2 | the second color | through 220 Ω |

## How it works, step by step

1. Cathode to ground.
2. HIGH on one channel lights one color.
3. The other channel stays LOW.

## Wiring

![D8 and D9](../images/led-dual-3mm-cc-wiring.svg)

D8 and D9 through resistors, the common on GND.

| Arduino Uno | 3 mm dual-color LED | Notes |
| --- | --- | --- |
| D8 | C1 | 220 Ω |
| D9 | C2 | 220 Ω |
| GND | COM | cathode |

Wiring and schematic: [lesson 13](/en/components/13-rgb-and-dual-color-leds/).

## Sample code

Two outputs.

```cpp
void setup() {
  pinMode(8, OUTPUT);
  pinMode(9, OUTPUT);
}

void loop() {
  digitalWrite(8, HIGH);
  digitalWrite(9, LOW);
  delay(400);
  digitalWrite(8, LOW);
  digitalWrite(9, HIGH);
  delay(400);
}
```

Two colors in turn. Both at once on a single HIGH: the common leg is not the cathode, or the channels are shorted. Dark: the cathode is not on ground.

## Limitations and problems

- A 3 mm LED at the current of a large LED does not last. 220 Ω at 5 V is the upper end.
- Common anode with this sketch does not light.

## Applications

- Two states in one light.

## Sources

- Lesson in this repository: [lesson 13](/en/components/13-rgb-and-dual-color-leds/).
