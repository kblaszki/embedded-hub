# Small DC fan

## Basic information

- Name: a small fan on a DC motor.
- Model: a blade on a 130-class motor from the ESP32 kit.
- Type: actuator.
- Use: airflow, and a sign that the transistor is really switching current.
- How it works: this is a `dc-motor-130` with a blade. Two wires, direction from polarity, switching through an S8050.
- Manufacturer: a kit part, with no single brand.

## Technical specification

| Parameter | Value |
| --- | --- |
| Voltage | 5 V on the motor, from a separate rail |
| Control | an NPN transistor, PWM on the base |
| Direction | the blade has one useful airflow direction. Reversed polarity blows weakly |

## Construction and pinout

![Fan: two wires](../images/fan-dc-small-pinout.svg)

Two wires. Red is usually plus and black minus, but a cheap fan is not consistent. Check which way the air moves more strongly.

| Pin | Where to find it | Function |
| --- | --- | --- |
| + | red, when it is red | to the external 5 V |
| − | black | to the S8050 collector |

## How it works, step by step

1. The transistor lets current through the motor.
2. The blade pushes air in the direction the blade shape sets.
3. PWM lowers the average current and you hear slower spinning.

## Wiring

![The S8050 switches the fan](../images/fan-dc-small-wiring.svg)

The same circuit as `dc-motor-130` and `transistor-s8050`. Fingers away from the blade before you upload.

| Arduino Uno | Small DC fan | Notes |
| --- | --- | --- |
| D5 | baza S8050 | through 1 kΩ |
| zewn. 5V | + | fan plus |
| kolektor | − | switch |
| GND | emiter | common ground |

Wiring and schematic: [lesson 06](/en/components/06-transistors-and-dc-motors/).

## Sample code

The same PWM as the bare 130 motor.

```cpp
void setup() {
  pinMode(5, OUTPUT);
  analogWrite(5, 200);
}

void loop() {}
```

Air from the front of the blade means the polarity is the useful one. A weak draft with a warm motor means the wires are reversed. No motion is the transistor circuit, not the blade.

## Limitations and problems

- The blade cuts a finger and rips a wire when it catches a cable.
- Holding the blade while power is on is the motor's stall current.

## Applications

- Air over a heatsink.
- An NPN switch exercise.

## Sources

- Lesson in this repository: [lesson 06](/en/components/06-transistors-and-dc-motors/).
