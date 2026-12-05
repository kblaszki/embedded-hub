# Self-blinking LED

## Basic information

- Name: a module with an LED that blinks by itself.
- Model: a board from the 45-sensor kit, with the oscillator on the PCB.
- Type: output.
- Use: an indicator that blinks with no `delay` in the sketch.
- How it works: a circuit on the board switches the LED itself. Power is enough. A signal pin, when it exists, only enables the blinking or stops it. You will not set the period with `delay`.
- Manufacturer: a kit module, with no single brand.

## Technical specification

| Parameter | Value |
| --- | --- |
| Voltage | 5 V |
| Period | fixed on the board, usually under a second |
| Interface | power. S is optional |

## Construction and pinout

![Self-blinking LED: plus and minus](../images/led-blink-auto-pinout.svg)

Two or three pins. With two, there is only plus and minus. With three, S is added. The LED blinks when it has power and S is not deliberately held off.

| Pin | Where to find it | Function |
| --- | --- | --- |
| + | labeled + or VCC | 5 V |
| − | labeled − or GND | ground |
| S | if fitted | enable |

## How it works, step by step

1. You apply 5 V and ground.
2. The oscillator on the board turns the LED on and off.
3. S, when it exists, left open or HIGH usually allows blinking.

## Wiring

![5 V and ground](../images/led-blink-auto-wiring.svg)

For the test itself, 5 V and GND are enough. You connect S when you want a pin to be able to stop the blinking.

| Arduino Uno | Self-blinking LED | Notes |
| --- | --- | --- |
| 5V | + | supply |
| GND | − | ground |

Wiring and schematic: [lesson 13](/en/components/13-rgb-and-dual-color-leds/).

## Sample code

The LED already blinks with no code. A sketch is needed only when pin S should stop it.

Blinking from power alone confirms the module. A steady light or darkness with a good 5 V means this is an ordinary LED, not this module, or S is held at ground.

## Limitations and problems

- You cannot change the period in code.
- The brightness is fixed.

## Applications

- A “circuit has power” indicator, without taking a GPIO.

## Sources

- Lesson in this repository: [lesson 13](/en/components/13-rgb-and-dual-color-leds/).
