# 5 mm LED, green

## Basic information

- Name: 5 mm LED, green.
- Model: a kit LED, with no maker mark on the lens.
- Type: diode.
- Use: a green indicator.
- How it works: current flows only from anode to cathode, and then the junction lights. Inserted backwards, the LED stays dark. With no series resistor, only the pin or the LED itself limits the current, and one of them fails.
- Manufacturer: a kit part, with no single brand.

## Technical specification

| Parameter | Value |
| --- | --- |
| Forward voltage | około 2,0–3,2 V. Czysta zieleń jest bliżej 3 V |
| Resistor at 5 V | 220 Ω |
| Current at 5 V and 220 Ω | około 8–14 mA |
| Uno pin current | keep a margin under 20 mA. One LED per pin |
| Polarity | the longer leg is the anode. Inside, the larger cup is the cathode |

## Construction and pinout

![green LED: anode and cathode](../images/led-5mm-green-pinout.svg)

Two legs. The longer one is plus. Once you have trimmed them to length, that clue is gone: you look under the lens. The larger cup is the cathode.

| Pin | Where to find it | Function |
| --- | --- | --- |
| A | the longer leg | anode, on the resistor side |
| K | the shorter leg | cathode to GND |

A high-Vf green on 3.3 V and 220 Ω can look pale. At 5 V, 220 Ω is right.

## How it works, step by step

1. A GPIO or the 5 V rail feeds the anode through a resistor.
2. Current returns through the cathode to ground.
3. HIGH on the pin lights the LED, LOW turns it off.

## Formulas

`I = (5.0 - Vf) / 220`

With the Vf from the table you get the current listed beside it. At 3.3 V the same resistor gives less current, and a high-Vf LED can be barely visible.

## Wiring

![Uno: D8 through 220 Ω](../images/led-5mm-green-wiring.svg)

D8, a 220 Ω resistor, the anode, the cathode, GND. The resistor and the LED can swap order in the series path.

| Arduino Uno | 5 mm LED, green | Notes |
| --- | --- | --- |
| D8 | anoda | through 220 Ω |
| GND | katoda | the shorter leg |

Wiring and schematic: [lesson 01](/en/components/01-breadboard-led-resistor/).

## Sample code

A plain output. No library is required.

```cpp
void setup() { pinMode(8, OUTPUT); }

void loop() {
  digitalWrite(8, HIGH);
  delay(300);
  digitalWrite(8, LOW);
  delay(300);
}
```

The LED blinks. Dark while the pin is warm: reversed polarity, or the resistor was missing and the LED is already dead. A dim light on an ESP32 at 3.3 V matches the Vf. It is not a bad sketch.

## Limitations and problems

- With no resistor the pin or the LED gets too much current.
- Several LEDs in parallel on one pin share the current unevenly.
- PWM dims with the average current. The pin has to be marked with a tilde, D9 on an Uno for example.

## Applications

- A status indicator.
- A sign that the sketch is alive.

## Sources

- Lesson in this repository: [lesson 01](/en/components/01-breadboard-led-resistor/).
