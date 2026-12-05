# Temperature module (KY-013 / KY-028)

## Basic information

- Name: temperature module on a board.
- Model: kits usually include a KY-013 (NTC and a resistor) or a KY-028 (NTC plus a comparator). Read the silkscreen.
- Type: sensor.
- Use: the same measurement as a bare thermistor, without building the divider.
- How it works: the board holds an NTC thermistor and a resistor. AO is the divider voltage. A board with DO also compares that voltage with a potentiometer threshold.
- Manufacturer: a kit module, with no single brand.

## Technical specification

| Parameter | Value |
| --- | --- |
| Supply voltage | 5 V |
| Sensor | NTC, usually 10 kΩ at 25 °C |
| Interface | analog AO. Digital DO only on boards with a comparator |
| DO threshold | the onboard potentiometer, when present |

## Construction and pinout

![Temperature module: VCC, AO, GND](../images/temp-sensor-module-pinout.svg)

Three or four pins. With three, they are usually VCC, S, and GND, but some KY-013 boards swap the S and minus labels. With four, DO is added. Before you trust the silkscreen, check which pin is tied to the board ground.

| Pin | Where to find it | Function |
| --- | --- | --- |
| VCC | labeled + or VCC | 5 V supply |
| AO / S | labeled S or AO | divider voltage to A0 |
| DO | the fourth pin, if present | comparator output |
| GND | labeled − or GND | ground |

## How it works, step by step

1. The module powers the NTC divider from its own VCC.
2. AO tracks temperature nonlinearly, the same way a bare thermistor does.
3. On a KY-028 the knob sets the threshold, and DO changes state when the voltage crosses it.

## Formulas

When the board has a 10 kΩ NTC and a 10 kΩ resistor, you use the same Beta equation as for a bare `thermistor-10k`. Confirm the divider with an ohmmeter first, because some modules put the thermistor on the bottom and the formula for resistance flips.

## Wiring

![Uno: A0 to AO](../images/temp-sensor-module-wiring.svg)

AO goes to A0. DO, when it exists, goes to any digital pin.

| Arduino Uno | Temperature module (KY-013 / KY-028) | Notes |
| --- | --- | --- |
| 5V | VCC | supply |
| GND | GND | common ground |
| A0 | AO | raw voltage |

Wiring and schematic: [lesson 22](/en/components/22-temperature-and-humidity-sensors/).

## Sample code

The analog interface needs no library. This sketch prints the raw ADC before you fit a formula to your board.

```cpp
void setup() {
  Serial.begin(9600);
}

void loop() {
  Serial.println(analogRead(A0));
  delay(500);
}
```

In a room the reading should sit mid-scale and fall or rise when you breathe on the sensor. The direction tells you whether the thermistor is on the top of the divider. A stuck 0 or 1023 means the wrong pin or reversed polarity.

## Limitations and problems

- Swapped S and − labels on a KY-013 give a stuck zero or a stuck 1023.
- The potentiometer on a KY-028 does not calibrate degrees. It only moves the DO threshold.
- Without Beta and the divider arrangement, a raw ADC value is not a temperature.

## Applications

- A quick temperature threshold without soldering a divider.
- A comparison with an LM35 and a DS18B20 in one lesson.

## Sources

- Lesson in this repository: [lesson 22](/en/components/22-temperature-and-humidity-sensors/).
