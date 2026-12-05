# RGB LED, common cathode

## Basic information

- Name: an RGB LED with a common cathode.
- Model: four legs, the longest is the common cathode. A board module may be common anode. The test is in the steps.
- Type: diode.
- Use: one dot of a color you choose.
- How it works: three LEDs in one lens. The common cathode goes to ground. HIGH on a channel, through its own resistor, lights that color. A shared resistor on the cathode mixes the brightness.
- Manufacturer: a kit part.

## Technical specification

| Parameter | Value |
| --- | --- |
| Legs | the longest is common. Next to it is usually red, and across is green or blue. Check with a test |
| Resistor | 220 Ω on every channel |
| PWM | three pins with a tilde, for example D9, D10, D11 |
| Common anode | the longest leg to 5 V, a color lights on LOW |

## Construction and pinout

![RGB: R, G, B, and the common cathode](../images/rgb-led-cc-pinout.svg)

The longest leg is the common one. The others are R, G, and B. Which is which comes from a test: HIGH through a resistor, one at a time, cathode on ground.

| Pin | Where to find it | Function |
| --- | --- | --- |
| COM | the longest leg | cathode to GND |
| R | red channel | through 220 Ω to D9 |
| G | green channel | through 220 Ω to D10 |
| B | blue channel | through 220 Ω to D11 |

## How it works, step by step

1. You tie the common leg to ground.
2. Each color gets its own resistor and PWM pin.
3. `analogWrite` from 0 to 255 mixes the brightness.

## Wiring

![D9, D10, D11, and GND](../images/rgb-led-cc-wiring.svg)

If nothing lights in this test, and it lights when the common leg is at 5 V and the pin is LOW, you have common anode. Leave the anode at 5 V and invert the logic.

| Arduino Uno | RGB LED, common cathode | Notes |
| --- | --- | --- |
| D9 | R | 220 Ω |
| D10 | G | 220 Ω |
| D11 | B | 220 Ω |
| GND | COM | common cathode |

Wiring and schematic: [lesson 13](/en/components/13-rgb-and-dual-color-leds/).

## Sample code

Three PWM outputs. No library is required.

```cpp
void setup() {
  pinMode(9, OUTPUT);
  pinMode(10, OUTPUT);
  pinMode(11, OUTPUT);
}

void loop() {
  analogWrite(9, 80);
  analogWrite(10, 0);
  analogWrite(11, 80);
  delay(500);
  analogWrite(9, 0);
  analogWrite(11, 0);
  delay(500);
}
```

Violet twice a second means red and blue are on D9 and D11. Another color means the channels are swapped. Swap the pins in the code until violet is violet.

## Limitations and problems

- One resistor on the common leg changes the color as the number of lit channels changes.
- Blue has a higher Vf, and at the same PWM value it can look brighter or dimmer than red.
- Common anode with this sketch lights the complement.

## Applications

- A status in color.
- Mixing a color from three potentiometers.

## Sources

- Lesson in this repository: [lesson 13](/en/components/13-rgb-and-dual-color-leds/).
