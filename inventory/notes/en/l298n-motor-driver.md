# L298N

## Basic information

- Name: dual H-bridge.
- Model: L298N module.
- Type: driver.
- Use: two DC motors, or one bipolar stepper, with direction and speed.
- How it works: each channel has two direction inputs and one enable. PWM on the enable sets the speed. Motor current comes from the supply terminal, not from GPIO.
- Manufacturer: a module from the 4WD kit, with no single brand.

## Technical specification

| Parameter | Value |
| --- | --- |
| Motor supply | on the terminal marked +12 V. In practice about 6–12 V. A 4×AA holder is about 6 V |
| Logic | 5 V. The jumper by the terminal takes 5 V from the onboard regulator when the motor supply is above about 7 V. At 6 V that jumper is often too low, and you feed 5 V from the Uno |
| Current | the module heats above about 1 A per channel. TT motors on the bench usually stay under that |
| PWM | ENA and ENB, jumpers removed |

## Construction and pinout

![L298N: ENA, IN1–IN4, ENB, and the terminals](../images/l298n-motor-driver-pinout.svg)

Screw terminals: supply in the middle, motor outputs on the sides. The control pins are ENA, IN1, IN2, IN3, IN4, ENB. A jumper on ENA ties enable on permanently, and then PWM does nothing.

| Pin | Where to find it | Function |
| --- | --- | --- |
| ENA | the pin by IN1 | left-channel speed PWM, jumper off |
| IN1 | direction pair | direction, from D4 |
| IN2 | direction pair | direction, from D7 |
| IN3 | direction pair | direction, from D8 |
| IN4 | direction pair | direction, from D12 |
| ENB | the pin by IN4 | right-channel speed PWM, jumper off |
| +12V | the middle terminal | motor supply plus |
| GND | the middle terminal | ground shared with the battery and the Uno |
| OUT1/2 | the left terminals | left motor |
| OUT3/4 | the right terminals | right motor |

## How it works, step by step

1. IN1 HIGH and IN2 LOW turn the channel one way. Swapped, the other way. Both LOW is a brake or a coast, depending on ENA.
2. PWM on ENA with the jumper off sets the duty cycle, which is the speed.
3. The second channel does the same on IN3, IN4, and ENB.

## Wiring

![Uno and battery to the L298N](../images/l298n-motor-driver-wiring.svg)

The 4WD lesson map avoids pins used by other things: D5 and D6 are PWM, D4 and D7 are the left direction, D8 and D12 are the right direction. Battery plus goes to the motor terminal. Battery ground and Uno ground meet at the module GND.

| Arduino Uno | L298N | Notes |
| --- | --- | --- |
| D5 | ENA | PWM, jumper off |
| D4 | IN1 | left direction |
| D7 | IN2 | left direction |
| D6 | ENB | PWM, jumper off |
| D8 | IN3 | right direction |
| D12 | IN4 | right direction |
| bateria + | +12V | motor supply |
| GND | GND | Uno and battery together |

Wiring and schematic: [lesson 29](/en/components/29-l298n-tt-motors-and-shield/).

## Sample code

Direction is two `digitalWrite` calls, speed is `analogWrite` on a pin marked with a tilde. No library is required.

```cpp
void setup() {
  pinMode(4, OUTPUT);
  pinMode(7, OUTPUT);
  pinMode(5, OUTPUT);
  digitalWrite(4, HIGH);
  digitalWrite(7, LOW);
  analogWrite(5, 180);
}

void loop() {}
```

The left motor runs at a moderate speed. It sits still with the ENA jumper fitted, because PWM never arrives. If it turns the wrong way, swap the wires on OUT1 and OUT2, not the pin map.

## Limitations and problems

- A missing common ground with the Uno produces random directions.
- The 5 V jumper with a 6 V supply from four AA cells is often too weak for the logic. Then you feed 5 V from the Uno and remove that jumper.
- The heatsink is needed when the module burns to the touch. A long stall on a shorted motor finishes it.

## Applications

- Driving two TT motors.
- The left and right side of a 4WD robot, two motors in parallel per channel.

## Sources

- Lesson in this repository: [lesson 29](/en/components/29-l298n-tt-motors-and-shield/).
