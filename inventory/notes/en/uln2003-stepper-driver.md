# ULN2003 driver

## Basic information

- Name: driver board for the stepper.
- Model: ULN2003, with a socket for the 28BYJ-48.
- Type: driver.
- Use: switching the motor coils from logic pins.
- How it works: each ULN2003 channel is a switch to ground. HIGH on INx turns on the matching coil. Coil current comes from the 5 V rail, not from an Arduino pin.
- Manufacturer: a kit board, with no single brand.

## Technical specification

| Parameter | Value |
| --- | --- |
| Coil supply | 5 V on the + terminal or pin |
| Inputs | IN1–IN4, 5 V logic |
| LED per channel | lights when that phase is on |
| Socket | the 28BYJ-48 plug |

## Construction and pinout

![ULN2003: IN1–IN4, plus and minus](../images/uln2003-stepper-driver-pinout.svg)

On one side are the four pins IN1–IN4. Next to them are the + and − supply pins. On the other side is the white motor socket. Four LEDs show which phase is on.

| Pin | Where to find it | Function |
| --- | --- | --- |
| IN1 | the first of the four | phase A, from D4 |
| IN2 | second | phase B, from D5 |
| IN3 | third | phase C, from D6 |
| IN4 | fourth | phase D, from D7 |
| + | the supply pin | 5 V for the coils |
| − | the ground pin | ground shared with the Uno |

## How it works, step by step

1. HIGH on an IN pulls the matching coil to ground.
2. The LED beside that IN lights.
3. The order IN1, IN3, IN2, IN4, or a pair of neighbours, moves the rotor. The library knows that sequence when you pass the pins as 4, 6, 5, 7.

## Wiring

![Uno: D4–D7 to IN1–IN4](../images/uln2003-stepper-driver-wiring.svg)

The 5 V supply can come from the 5 V pin for one motor on the bench. For a longer run, take it from a rail that does not reset USB. Ground is always common.

| Arduino Uno | ULN2003 driver | Notes |
| --- | --- | --- |
| D4 | IN1 | phase |
| D5 | IN2 | phase |
| D6 | IN3 | phase |
| D7 | IN4 | phase |
| 5V | + | coils |
| GND | − | common ground |

Wiring and schematic: [lesson 28](/en/components/28-servo-sg90-and-stepper-28byj48/).

## Sample code

The code lives in the `stepper-28byj-48` note. Here you only see that HIGH on IN1 lights one LED and one coil.

```cpp
void setup() {
  for (uint8_t pin = 4; pin <= 7; pin++) pinMode(pin, OUTPUT);
  digitalWrite(4, HIGH);
}

void loop() {}
```

One LED on the board means IN1 and the supply are right. All four LEDs at once heat the motor for no reason. No LED means missing ground or the signal on the wrong IN.

## Limitations and problems

- The ULN2003 is not an H-bridge. You will not drive a DC motor both ways with it without another circuit.
- An input left open can light an LED when you touch it.

## Applications

- The predictable way to run the kit's `stepper-28byj-48`.

## Sources

- Lesson in this repository: [lesson 28](/en/components/28-servo-sg90-and-stepper-28byj48/).
