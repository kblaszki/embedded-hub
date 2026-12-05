# Microphone with gain

## Basic information

- Name: a microphone module with a sensitivity knob.
- Model: a board from the 45-sensor kit, separate from `sound-sensor` and `sound-microphone`.
- Type: sensor.
- Use: setting the sensitivity for a quiet clap or a loud noise.
- How it works: the knob changes gain or threshold. AO is still a voltage, not an audio file. Too much gain holds the output against a rail.
- Manufacturer: a kit module, with no single brand.

## Technical specification

| Parameter | Value |
| --- | --- |
| Voltage | 5 V |
| Adjustment | the onboard potentiometer |
| Interface | AO, and often DO as well |

## Construction and pinout

![Gain microphone: VCC, GND, AO](../images/mic-sensitivity-pinout.svg)

Look for AO. Set the knob to the middle before you decide whether the module is alive.

| Pin | Where to find it | Function |
| --- | --- | --- |
| VCC | labeled VCC | 5 V |
| GND | labeled GND | ground |
| AO | labeled AO | signal |
| DO | if fitted | threshold |

## How it works, step by step

1. You set the knob to halfway.
2. You watch AO in silence. It should sit mid-scale and jitter.
3. You raise the sensitivity until a clap clearly moves the reading, but silence does not sit at 0 or 1023.

## Wiring

![Uno: A0 to AO](../images/mic-sensitivity-wiring.svg)

AO to A0.

| Arduino Uno | Microphone with gain | Notes |
| --- | --- | --- |
| 5V | VCC | supply |
| GND | GND | ground |
| A0 | AO | signal |

Wiring and schematic: [lesson 21](/en/components/21-light-flame-and-sound-sensors/).

## Sample code

A view of the raw signal, so you can set the knob.

```cpp
void setup() { Serial.begin(9600); }

void loop() {
  Serial.println(analogRead(A0));
  delay(10);
}
```

A line stuck at 0 or 1023 is too much gain. A dead line in the middle is too little gain or the wrong pin. A spike on a clap, with the trace near the middle in silence, is a good setting.

## Limitations and problems

- The knob at maximum turns the sensor into a noise generator.
- This is still not a line input for recording.

## Applications

- A clap in a quiet room, after the threshold is set.

## Sources

- Lesson in this repository: [lesson 21](/en/components/21-light-flame-and-sound-sensors/).
