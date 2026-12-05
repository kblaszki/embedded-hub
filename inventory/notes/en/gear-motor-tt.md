# TT gear motor

## Basic information

- Name: DC motor with a yellow gearbox.
- Model: TT class, 3–6 V.
- Type: actuator.
- Use: a robot wheel.
- How it works: voltage on the two tabs turns the shaft. Swapping the tabs reverses the direction. Speed comes from the average voltage, which is PWM on the bridge, not from a GPIO.
- Manufacturer: a motor from the 4WD kit, with no single brand.

## Technical specification

| Parameter | Value |
| --- | --- |
| Voltage | 3–6 V. Five to six volts from the bridge is the right range |
| Current | tens to a few hundred mA, more with the wheel stalled |
| Leads | two tabs. No plus marked on the case |
| Shaft | for a `tire-tt` tyre and an `encoder-disc-tt` disc |

## Construction and pinout

![TT motor: two tabs](../images/gear-motor-tt-pinout.svg)

Two tabs on the back of the yellow case. You solder wires or use a connector. There is no third encoder wire. A disc, when you fit one, needs a separate slot sensor.

| Pin | Where to find it | Function |
| --- | --- | --- |
| M+ | one tab | to a bridge OUT |
| M− | the other tab | to the other OUT of the same channel |

## How it works, step by step

1. The bridge puts a voltage across the two tabs.
2. The shaft turns in the direction set by the polarity.
3. PWM lowers the average voltage and slows the wheel.

## Wiring

![Bridge output to the TT motor](../images/gear-motor-tt-wiring.svg)

The left motor on OUT1 and OUT2, the right motor on OUT3 and OUT4. GPIO does not touch the motor.

| L298N | TT gear motor | Notes |
| --- | --- | --- |
| L298N OUT1 | blaszka A | left motor |
| L298N OUT2 | blaszka B | left motor |

Wiring and schematic: [lesson 29](/en/components/29-l298n-tt-motors-and-shield/).

## Sample code

The motor has no code of its own. You drive the bridge, as in the `l298n-motor-driver` note.

```cpp
void setup() {
  pinMode(4, OUTPUT);
  pinMode(7, OUTPUT);
  pinMode(5, OUTPUT);
  digitalWrite(4, HIGH);
  digitalWrite(7, LOW);
  analogWrite(5, 150);
}

void loop() {}
```

The wheel turns. The wrong direction is fixed by swapping that motor's two wires. If it sits still and the bridge is hot, the wheel is stalled or the tabs are shorted.

## Limitations and problems

- 6 V continuously with the wheel stalled heats the winding.
- Power straight from an Arduino pin resets the board.
- The plastic gearbox does not take an axial hit.

## Applications

- Four robot wheels, two motors per L298N channel.

## Sources

- Lesson in this repository: [lesson 29](/en/components/29-l298n-tt-motors-and-shield/).
