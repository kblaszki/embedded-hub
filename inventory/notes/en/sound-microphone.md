# KY-038 microphone

## Basic information

- Name: the kit's other microphone module.
- Model: a KY-038-class board from the 45-sensor kit, separate from `sound-sensor`.
- Type: sensor.
- Use: the same sound threshold, on a different board.
- How it works: an electret, an amplifier, AO, and usually DO. The potentiometer sets the digital threshold. The sensitivity is often different from the Uno kit module.
- Manufacturer: a kit module, with no single brand.

## Technical specification

| Parameter | Value |
| --- | --- |
| Voltage | 5 V |
| Interface | AO and DO |
| Difference | a different board from `sound-sensor`. You do not copy the knob setting blindly |

## Construction and pinout

![KY-038: VCC, GND, AO, DO](../images/sound-microphone-pinout.svg)

Labels VCC, GND, AO, DO. The microphone is the metal can with a hole.

| Pin | Where to find it | Function |
| --- | --- | --- |
| VCC | labeled VCC | 5 V |
| GND | labeled GND | ground |
| AO | labeled AO | level |
| DO | labeled DO | threshold |

## How it works, step by step

1. Sound swings AO.
2. DO reports that the threshold was crossed.

## Wiring

![Uno: A0 and D2](../images/sound-microphone-wiring.svg)

Like `sound-sensor`: AO to A0, DO to D2.

| Arduino Uno | KY-038 microphone | Notes |
| --- | --- | --- |
| 5V | VCC | supply |
| GND | GND | ground |
| A0 | AO | level |
| D2 | DO | threshold |

Wiring and schematic: [lesson 21](/en/components/21-light-flame-and-sound-sensors/).

## Sample code

The same read as `sound-sensor`.

```cpp
void setup() { Serial.begin(9600); }

void loop() {
  Serial.println(analogRead(A0));
  delay(20);
}
```

Silence near mid-scale, a clap as a spike. If there is no spike, turn the gain, when the board has it, or bring the sound closer.

## Limitations and problems

- Two microphone boards from different kits do not share the same zero.
- It is not for recording.

## Applications

- A spare clap sensor.

## Sources

- Lesson in this repository: [lesson 21](/en/components/21-light-flame-and-sound-sensors/).
