# Active buzzer

## Basic information

- Name: a buzzer with its own oscillator.
- Model: an active module from the kit. The top often has a sticker with a plus.
- Type: actuator.
- Use: one fixed beep, an alarm.
- How it works: there is an oscillator inside. You apply a DC voltage and you hear one pitch. `tone()` does not tune it. It only rattles.
- Manufacturer: a kit module, with no single brand.

## Technical specification

| Parameter | Value |
| --- | --- |
| Voltage | 5 V |
| Current | typically 15–30 mA |
| Sound | one frequency, usually about 2 kHz |
| Drive | `digitalWrite`. Some 3-pin boards are active-LOW |

## Construction and pinout

![Active buzzer: plus and minus](../images/buzzer-active-pinout.svg)

Two pins: plus is marked, minus is the other one. A three-pin board has VCC, GND, and I/O. Plus is on the sticker, or the longer leg when the buzzer is bare.

| Pin | Where to find it | Function |
| --- | --- | --- |
| + | the sticker, or VCC | 5 V or a GPIO pin |
| I/O | 3-pin board only | enable. Check whether LOW beeps immediately |
| − | the other pin, or GND | ground |

## How it works, step by step

1. A DC voltage starts the oscillator inside.
2. You hear one pitch.
3. Removing the voltage stops it.

## Wiring

![Uno: D8 to the active buzzer](../images/buzzer-active-wiring.svg)

Two-pin: plus to D8, minus to GND. Three-pin: VCC to 5 V, GND to ground, I/O to D8.

| Arduino Uno | Active buzzer | Notes |
| --- | --- | --- |
| D8 | + albo I/O | signal |
| 5V | VCC | 3-pin board only |
| GND | − | ground |

Wiring and schematic: [lesson 14](/en/components/14-buzzers-active-and-passive/).

## Sample code

No library. No `tone()`.

```cpp
void setup() { pinMode(8, OUTPUT); }

void loop() {
  digitalWrite(8, HIGH);
  delay(100);
  digitalWrite(8, LOW);
  delay(400);
}
```

A short beep twice a second means plus and the GPIO are right. A continuous beep while the pin is LOW means an active-LOW board: swap HIGH and LOW. A rattle under `tone()` means this is an active buzzer after all.

## Limitations and problems

- `tone()` will not change the pitch.
- On an Uno, `tone()` still takes Timer2, even though this buzzer does not need it.
- A long wire and a missing common ground give a quiet, dirty sound.

## Applications

- A threshold alarm.
- A click confirmation.

## Sources

- Lesson in this repository: [lesson 14](/en/components/14-buzzers-active-and-passive/).
