# Photoresistor

## Basic information

- Name: photoresistor.
- Model: the kit LDR, bare or on a comparator board. Check whether you have two legs or four pins.
- Type: sensor.
- Use: a light-versus-dark threshold, not a lux meter.
- How it works: the brighter it is, the lower the resistance. A bare part puts out nothing until you build a divider with 10 kΩ. A board with AO has that divider soldered on.
- Manufacturer: a kit part, with no single brand.

## Technical specification

| Parameter | Value |
| --- | --- |
| Polarity | none |
| Divider | 10 kΩ to ground, photoresistor to 5 V, node to A0 |
| Module | VCC, GND, AO, sometimes DO |
| Unit | a raw ADC count |

## Construction and pinout

![Photoresistor: two legs, or VCC, AO, GND](../images/photoresistor-pinout.svg)

Bare: two legs, either one to 5 V, the other to the node. Module: labels VCC, GND, AO. DO is the potentiometer threshold and throws away how bright it is.

| Pin | Where to find it | Function |
| --- | --- | --- |
| A | one leg, or module VCC | 5 V |
| B | the other leg, or AO | node to A0 |
| GND | the end of the 10 kΩ resistor, or module GND | ground |

## How it works, step by step

1. Light lowers the LDR resistance.
2. The node voltage, with the LDR on top of the divider, rises as it gets brighter.
3. Covering it with a finger drops the reading.

## Wiring

![LDR divider on A0](../images/photoresistor-wiring.svg)

A bare part: 5 V, LDR, A0, 10 kΩ resistor, GND. A module: VCC, GND, AO to A0.

| Arduino Uno | Photoresistor | Notes |
| --- | --- | --- |
| 5V | VCC albo nóżka | top |
| A0 | AO albo węzeł | reading |
| GND | GND | bottom of the divider |

Wiring and schematic: [lesson 21](/en/components/21-light-flame-and-sound-sensors/).

## Sample code

Just `analogRead`. Set the threshold 600 after a cover test and a lamp test.

```cpp
void setup() { Serial.begin(9600); }

void loop() {
  int raw = analogRead(A0);
  Serial.println(raw > 600 ? "light" : "dark");
  delay(200);
}
```

Covering it with a finger changes the word. If it is backwards, the LDR is on the bottom of the divider: swap the comparison. A number that does not move means A0 is on a rail, not on the node.

## Limitations and problems

- A slow response, tens of milliseconds. This is not a photodiode for a remote.
- A desk lamp and the sun give different thresholds. You set it where the device will work.
- No lux scale without calibration.

## Applications

- Turning a lamp on after dark.
- Detecting a hand covering the sensor.

## Sources

- Lesson in this repository: [lesson 21](/en/components/21-light-flame-and-sound-sensors/).
