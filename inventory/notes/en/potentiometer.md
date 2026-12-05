# Potentiometer

## Basic information

- Name: a rotary potentiometer.
- Model: usually 10 kΩ in the kit, three legs.
- Type: analog input.
- Use: a knob with a limited angle, a threshold, a brightness.
- How it works: a resistive track between the outer legs, a wiper on the middle one. The wiper voltage goes from 0 to 5 V with the angle. This is not an encoder. It has an end stop.
- Manufacturer: a kit part.

## Technical specification

| Parameter | Value |
| --- | --- |
| Resistance | often 10 kΩ. A mark such as 103 on the body means 10 kΩ |
| Legs | two outer track ends, middle wiper |
| ADC range | 0–1023 on an Uno at 5 V |
| Current | 0.5 mA at 10 kΩ and 5 V |

## Construction and pinout

![Potentiometer: ends and wiper](../images/potentiometer-pinout.svg)

Three legs in a row. The middle one is the wiper and goes to A0. The outer ones can swap: swapping them reverses the knob.

| Pin | Where to find it | Function |
| --- | --- | --- |
| 1 | an outer leg | 5 V |
| 2 | the middle leg | wiper, A0 |
| 3 | the other outer leg | GND |

## How it works, step by step

1. The track gets 5 V and ground.
2. A turn moves the wiper.
3. A0 sees a fraction of the voltage.

## Formulas

`volts = analogRead(A0) * 5.0 / 1024.0`. For PWM: `analogWrite(pin, analogRead(A0) / 4)`, because the ADC is 0–1023 and PWM is 0–255.

## Wiring

![Wiper to A0](../images/potentiometer-wiring.svg)

Outer legs to 5 V and GND, the middle to A0. On an ESP32, power the track from 3.3 V, not from 5 V.

| Arduino Uno | Potentiometer | Notes |
| --- | --- | --- |
| 5V | nóżka 1 | one end of the track |
| A0 | nóżka 2 | wiper |
| GND | nóżka 3 | the other end |

Wiring and schematic: [lesson 05](/en/components/05-potentiometer-analog-input/).

## Sample code

No library.

```cpp
void setup() { Serial.begin(9600); }

void loop() {
  Serial.println(analogRead(A0));
  delay(50);
}
```

A turn from stop to stop runs the scale from about 0 to about 1023. A jump only in the middle of the travel means A0 is on an outer leg. The opposite direction from what you expected: swap 5 V and GND.

## Limitations and problems

- It has stops. Do not force it.
- A 5 V track on an ESP32 ADC goes beyond 3.3 V.
- A worn track crackles at one point in the range.

## Applications

- PWM LED brightness.
- A threshold in the program.

## Sources

- Lesson in this repository: [lesson 05](/en/components/05-potentiometer-analog-input/).
