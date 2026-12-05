# Linear Hall sensor

## Basic information

- Name: analog linear Hall sensor.
- Model: a kit module, separate from the digital `hall-switch`. The print can look like `hall-analog`. You tell them apart by measuring, not by the sticker name.
- Type: sensor.
- Use: the strength and sign of a magnetic field, not only the fact that a magnet is present.
- How it works: the voltage on AO rises or falls in proportion to the field component. With no magnet it sits near half the supply.
- Manufacturer: a kit module, with no single brand.

## Technical specification

| Parameter | Value |
| --- | --- |
| Supply voltage | 5 V |
| Idle output | about 2.5 V, so `analogRead` near 512 |
| Interface | analog AO. DO only when the board has a comparator |
| Sensitivity | depends on the chip on the board. Treat the reading as relative until you measure it with a known magnet |

## Construction and pinout

![Linear Hall: VCC, AO, GND](../images/hall-linear-pinout.svg)

Look for AO or S. That is the voltage you bring to A0. A digital pin, when fitted, is a comparator threshold and throws away the field strength.

| Pin | Where to find it | Function |
| --- | --- | --- |
| VCC | labeled VCC or + | 5 V supply |
| AO | labeled AO or S | voltage proportional to the field |
| GND | labeled GND or − | ground |

## How it works, step by step

1. With no magnet, AO sits near half of VCC.
2. One pole raises the voltage, the other lowers it.
3. The closer and stronger the magnet, the farther from 512.

## Formulas

On an Uno, at 5 V:

`volts = analogRead(A0) * 5.0 / 1024.0`

The offset from 2.5 V is proportional to the field. The sign tells you the pole. Converting to gauss needs the chip's sensitivity, which the board usually does not print. For control, keep ADC counts.

## Wiring

![Uno: A0 to AO](../images/hall-linear-wiring.svg)

AO goes to A0. Do not feed that voltage to a digital pin if you want the field strength.

| Arduino Uno | Linear Hall sensor | Notes |
| --- | --- | --- |
| 5V | VCC | supply |
| GND | GND | common ground |
| A0 | AO | field strength |

Wiring and schematic: [lesson 11](/en/components/11-magnetic-hall-and-reed-sensors/).

## Sample code

The interface is `analogRead`. No library is required.

```cpp
void setup() {
  Serial.begin(9600);
}

void loop() {
  int raw = analogRead(A0);
  Serial.println(raw - 512);
  delay(50);
}
```

Zero means no magnet. Positive and negative numbers are the two poles. The value grows as the magnet approaches. A stuck 0 or a stuck 1023 means the supply or ground pin instead of AO.

## Limitations and problems

- A strong magnet saturates the sensor and the reading sticks at the end of the scale.
- A motor's field and a nearby speaker magnet shift the zero.
- On an ESP32, 5 V from AO is too high. Power the module from 3.3 V or divide AO.

## Applications

- Smooth control from how close a magnet is.
- Telling the poles apart.

## Sources

- Lesson in this repository: [lesson 11](/en/components/11-magnetic-hall-and-reed-sensors/).
