# 10 kΩ NTC thermistor

## Basic information

- Name: NTC thermistor.
- Model: 10 kΩ at 25 °C. Beta in these kits is usually about 3950. The exact value belongs on a datasheet the kit does not include.
- Type: sensor, a passive part.
- Use: temperature measurement through a voltage divider.
- How it works: the resistance falls as the temperature rises. The thermistor does not make a voltage by itself. The voltage appears in a divider with a 10 kΩ resistor.
- Manufacturer: a kit part, with no single brand.

## Technical specification

| Parameter | Value |
| --- | --- |
| Resistance | 10 kΩ at 25 °C |
| Beta | use about 3950 when the body does not print it |
| Polarity | none. The legs are interchangeable |
| Interface | resistive divider, analog read |
| Practical range | around room temperature. Far from 25 °C the Beta error grows |

## Construction and pinout

![NTC thermistor: two legs, no polarity](../images/thermistor-10k-pinout.svg)

Two legs, with no plus or minus. One goes to 5 V, the other to the node with a 10 kΩ resistor. The other end of the resistor goes to ground. The node goes to A0.

| Pin | Where to find it | Function |
| --- | --- | --- |
| A | either leg | to 5 V |
| B | the other leg | divider node, to A0 and to the 10 kΩ resistor |

## How it works, step by step

1. You build a divider: 5 V, thermistor, node, 10 kΩ resistor, ground.
2. As it gets warmer, the thermistor has fewer ohms and the node voltage falls.
3. From the voltage you calculate resistance, and from the resistance you calculate temperature with the Beta equation.

## Formulas

With the fixed 10 kΩ resistor at the bottom of the divider:

`r = 10000.0 * adc / (1023.0 - adc)`

`tempC = 1.0 / (1.0 / (25.0 + 273.15) + log(r / 10000.0) / 3950.0) - 273.15`

When `adc` is 0 or 1023, the divider is shorted or open and you do not run the formula.

## Wiring

![10 kΩ NTC divider on A0](../images/thermistor-10k-wiring.svg)

The thermistor sits between 5 V and A0. The 10 kΩ resistor sits between A0 and GND.

| Arduino Uno | 10 kΩ NTC thermistor | Notes |
| --- | --- | --- |
| 5V | nóżka A | top of the divider |
| A0 | nóżka B | node |
| GND | rezystor 10 kΩ | bottom of the divider, the resistor's other end on the node |

Wiring and schematic: [lesson 22](/en/components/22-temperature-and-humidity-sensors/).

## Sample code

The interface is `analogRead`. A library is not required. Beta 3950 is an approximation until you measure the part.

```cpp
void setup() {
  Serial.begin(9600);
}

void loop() {
  int adc = analogRead(A0);
  if (adc <= 0 || adc >= 1023) {
    Serial.println("open");
    delay(500);
    return;
  }
  float r = 10000.0f * adc / (1023.0f - adc);
  float inv = (1.0f / (25.0f + 273.15f)) + log(r / 10000.0f) / 3950.0f;
  float tempC = (1.0f / inv) - 273.15f;
  Serial.println(tempC, 1);
  delay(500);
}
```

The printout is in degrees. In a room, with Beta 3950, expect something near 20–30. A large constant error usually means a different Beta, not a wrong pin.

## Limitations and problems

- The curve is nonlinear. The same ADC step means something different at 0 °C and at 40 °C.
- Divider current warms the thermistor slightly. At 5 V and 10 kΩ that is a fraction of a degree.
- Shorted legs give an extreme ADC reading and a false temperature if you do not reject 0 and 1023.

## Applications

- A thermometer when you have neither a DS18B20 nor a DHT.
- An analog threshold for switching a fan on.

## Sources

- Lesson in this repository: [lesson 22](/en/components/22-temperature-and-humidity-sensors/).
