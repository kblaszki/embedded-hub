# Passive buzzer

## Basic information

- Name: a buzzer with no oscillator.
- Model: a small transducer from the kit, often with no plus sticker.
- Type: actuator.
- Use: notes, a melody, a tone at a pitch you choose.
- How it works: the diaphragm moves with a square wave. HIGH alone gives a click at most. You set the pitch with the frequency of `tone()`.
- Manufacturer: a kit part, with no single brand.

## Technical specification

| Parameter | Value |
| --- | --- |
| Voltage | 5 V as a wave, not as a steady supply |
| Current | typically a few tens of mA |
| Useful range | a few hundred hertz to a few kilohertz |
| Drive | `tone(pin, Hz)` and `noTone(pin)` |

## Construction and pinout

![Passive buzzer: signal and ground](../images/buzzer-passive-small-pinout.svg)

Two pins. Polarity is weaker than on an active buzzer, but plus still belongs on the GPIO side. A three-pin board has VCC, GND, and S.

| Pin | Where to find it | Function |
| --- | --- | --- |
| S | the signal pin, or one leg | the wave from a GPIO |
| GND | the other leg, or GND | ground |
| VCC | 3-pin board only | 5 V, with the signal separate on S |

## How it works, step by step

1. `tone` toggles the pin at the frequency you asked for.
2. The diaphragm follows and you hear a note.
3. `noTone` leaves the pin silent.

## Wiring

![Uno: D8 to the passive buzzer](../images/buzzer-passive-small-wiring.svg)

S on D8. On an Uno, `tone` uses Timer2 and disables PWM on D3 and D11 while it plays.

| Arduino Uno | Passive buzzer | Notes |
| --- | --- | --- |
| D8 | S | wave |
| GND | GND | ground |

Wiring and schematic: [lesson 14](/en/components/14-buzzers-active-and-passive/).

## Sample code

No external library. `tone` is in the core.

```cpp
void setup() {}

void loop() {
  tone(8, 440, 200);
  delay(300);
  noTone(8);
  delay(700);
}
```

The note A once a second means this is a passive buzzer and D8 is the signal. Silence under `tone` and a beep on plain HIGH means you plugged in an active buzzer.

## Limitations and problems

- On an Uno, do not combine `tone` with PWM on D3 and D11.
- A servo and `tone` share timer resources. Together they fight.
- A frequency under about 100 Hz is clicking, not a tone.

## Applications

- A simple melody.
- A tone whose pitch depends on a sensor.

## Sources

- Lesson in this repository: [lesson 14](/en/components/14-buzzers-active-and-passive/).
