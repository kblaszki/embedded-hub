# Buzzer module

## Basic information

- Name: the buzzer board from the Uno kit.
- Model: a module that may be active or passive. The kit does not settle that on the label.
- Type: actuator.
- Use: an alarm or a note, depending on what is on the board.
- How it works: you try a steady HIGH first. A beep means an active buzzer. Silence, and a note under `tone()`, means a passive one. Only then do you keep one way of driving it.
- Manufacturer: a kit module, with no single brand.

## Technical specification

| Parameter | Value |
| --- | --- |
| Voltage | 5 V |
| Pins | usually S, VCC, GND |
| Test | HIGH = beep, it is active. `tone` = a note, it is passive |

## Construction and pinout

![Buzzer module: VCC, GND, S](../images/buzzer-module-pinout.svg)

Three labeled pins. S is the signal. Do not assume the type before you run the test in this note.

| Pin | Where to find it | Function |
| --- | --- | --- |
| VCC | labeled VCC | 5 V |
| GND | labeled GND | ground |
| S | labeled S or I/O | signal from D8 |

## How it works, step by step

1. You put HIGH on S for a quarter of a second.
2. A beep means an oscillator inside.
3. No beep, and a clean tone with `tone(8, 440, 200)`, means a passive transducer.

## Wiring

![Uno: D8 to S](../images/buzzer-module-wiring.svg)

VCC, GND, and S to D8.

| Arduino Uno | Buzzer module | Notes |
| --- | --- | --- |
| 5V | VCC | supply |
| GND | GND | ground |
| D8 | S | signal |

Wiring and schematic: [lesson 14](/en/components/14-buzzers-active-and-passive/).

## Sample code

The DC test comes first. Then, if it is silent, uncomment `tone` in your copy. This is the DC test alone.

```cpp
void setup() { pinMode(8, OUTPUT); }

void loop() {
  digitalWrite(8, HIGH);
  delay(250);
  digitalWrite(8, LOW);
  delay(750);
}
```

A beep once a second: treat the module as `buzzer-active`. Silence: upload the sketch from `buzzer-passive-small`. A rattle on both tests: the wrong S pin or a missing ground.

## Limitations and problems

- One name in the box covers two different ways of driving it.
- Active-LOW on S beeps when the pin is low, or while it is an input after reset.

## Applications

- The same alarm as the separate buzzers, once you know the type.

## Sources

- Lesson in this repository: [lesson 14](/en/components/14-buzzers-active-and-passive/).
