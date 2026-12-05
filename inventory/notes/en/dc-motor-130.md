# 130-size DC motor

## Basic information

- Name: small DC motor.
- Model: 130 size.
- Type: actuator.
- Use: a small fan, vibration, a one-direction drive.
- How it works: voltage on the two wires turns the shaft. You reverse direction by swapping the wires. A GPIO turns it only through a transistor, because the starting current is too high for a pin.
- Manufacturer: a kit motor, with no single brand.

## Technical specification

| Parameter | Value |
| --- | --- |
| Voltage | 3–6 V |
| Current | depends on the load. Start and stall are much higher than free running |
| Leads | two wires, no printed polarity |

## Construction and pinout

![130 motor: two wires](../images/dc-motor-130-pinout.svg)

Two soft wires from the back. There is no signal pin.

| Pin | Where to find it | Function |
| --- | --- | --- |
| + | one wire | to the motor supply plus |
| − | the other wire | to the transistor collector or a bridge |

## How it works, step by step

1. The motor supply is a separate 5 V rail.
2. An NPN transistor shorts the motor minus to ground when the base has a signal.
3. PWM on the base, through a 1 kΩ resistor, changes the speed.

## Wiring

![The S8050 switches the 130 motor](../images/dc-motor-130-wiring.svg)

The lesson 06 circuit: D5 through 1 kΩ to the S8050 base, emitter to ground, collector to the motor minus, motor plus to an external 5 V. A flyback diode across the motor, cathode toward plus, extends the transistor's life.

| Arduino Uno | 130-size DC motor | Notes |
| --- | --- | --- |
| D5 | baza S8050 | through 1 kΩ |
| GND | emiter i minus zasilania | common ground |
| zewn. 5V | plus silnika | not from GPIO |
| kolektor | minus silnika | low-side switch |

Wiring and schematic: [lesson 06](/en/components/06-transistors-and-dc-motors/).

## Sample code

You drive the transistor base, not the motor. No library is required.

```cpp
void setup() {
  pinMode(5, OUTPUT);
}

void loop() {
  analogWrite(5, 180);
  delay(1000);
  analogWrite(5, 0);
  delay(1000);
}
```

The motor runs and stops. If it sits still while the circuit is warm, the transistor leg is wrong or the plus supply is missing. If the Uno resets, the motor is hanging on the board's 5 V pin.

## Limitations and problems

- Stall current is more than an S8050 can take for long. Do not hold the shaft.
- Without a flyback diode the coil spike kills the transistor.
- One transistor does not reverse direction. Both ways need a bridge.

## Applications

- A small one-direction drive.
- Vibration.

## Sources

- Lesson in this repository: [lesson 06](/en/components/06-transistors-and-dc-motors/).
