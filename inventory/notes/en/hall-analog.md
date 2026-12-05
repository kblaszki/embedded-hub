# Analog Hall sensor

## Basic information

- Name: analog Hall module.
- Model: the kit's other analog board, beside `hall-linear`. The silkscreen can mislead. The one that reads about 512 on A0 with no magnet, and moves both ways when you apply a pole, is the analog one.
- Type: sensor.
- Use: a relative field measurement, the same job as `hall-linear`.
- How it works: the output voltage moves around half the supply with the field component. This is not a contact.
- Manufacturer: a kit module, with no single brand.

## Technical specification

| Parameter | Value |
| --- | --- |
| Supply voltage | 5 V |
| Idle | about half of VCC |
| Interface | analog AO or S |
| Difference from hall-linear | a separate kit board. You compare sensitivity with a magnet, not with the name |

## Construction and pinout

![Analog Hall: VCC, S, GND](../images/hall-analog-pinout.svg)

The board has three pins: supply, signal, ground. The signal is sometimes labeled S, not AO. You measure it on A0.

| Pin | Where to find it | Function |
| --- | --- | --- |
| VCC | labeled + or VCC | 5 V supply |
| S | middle, labeled S or AO | field voltage |
| GND | labeled − or GND | ground |

## How it works, step by step

1. At rest the ADC reading sits near 512.
2. A magnet on one face raises the reading and on the other face lowers it.
3. Distance changes the value smoothly, until the sensor saturates.

## Wiring

![Uno: A0 to S](../images/hall-analog-wiring.svg)

S goes to A0. Common ground is required, otherwise “half supply” floats.

| Arduino Uno | Analog Hall sensor | Notes |
| --- | --- | --- |
| 5V | VCC | supply |
| GND | GND | common ground |
| A0 | S | field voltage |

Wiring and schematic: [lesson 11](/en/components/11-magnetic-hall-and-reed-sensors/).

## Sample code

The same read as `hall-linear`. No library is required.

```cpp
void setup() {
  Serial.begin(9600);
}

void loop() {
  Serial.println(analogRead(A0));
  delay(50);
}
```

Near 512 means no magnet. A move up or down is a pole. If the reading is only 0 or 1, you connected the digital output of a different board.

## Limitations and problems

- Without a label it is easy to mix this board up with `hall-linear`. After the first measurement, mark which is which.
- A 5 V output does not go into an ESP32 GPIO.
- Saturation with a strong magnet looks like a stuck reading.

## Applications

- An analog axis driven by a magnet.
- Comparing the kit's two Hall boards.

## Sources

- Lesson in this repository: [lesson 11](/en/components/11-magnetic-hall-and-reed-sensors/).
