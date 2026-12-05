# Sound sensor

## Basic information

- Name: a microphone module with a threshold.
- Model: a board from the Uno or ESP32 kit, an electret microphone and a comparator.
- Type: sensor.
- Use: a clap, a noise threshold. It does not record speech.
- How it works: the microphone makes a small signal, and an amplifier lifts it onto AO. A comparator compares it with the potentiometer and drives DO. DO is the fact that it was loud, not the shape of the wave.
- Manufacturer: a kit module, with no single brand.

## Technical specification

| Parameter | Value |
| --- | --- |
| Voltage | 5 V |
| AO | raw level, mid-scale in silence |
| DO | threshold from the potentiometer |
| Bandwidth | enough for a clap. Not for hi-fi |

## Construction and pinout

![Sound sensor: VCC, GND, AO, DO](../images/sound-sensor-pinout.svg)

Four pins: VCC, GND, AO, DO. The potentiometer moves only DO. The microphone is on the side with the hole.

| Pin | Where to find it | Function |
| --- | --- | --- |
| VCC | labeled VCC | 5 V |
| GND | labeled GND | ground |
| AO | labeled AO | level to A0 |
| DO | labeled DO | clap threshold |

## How it works, step by step

1. Sound moves the microphone diaphragm.
2. AO swings away from mid-scale.
3. When the swing passes the threshold, DO changes state for a moment.

## Wiring

![Uno: A0 to AO, D2 to DO](../images/sound-sensor-wiring.svg)

AO to A0, DO to D2. A clap is short. With DO alone, use an interrupt or read often.

| Arduino Uno | Sound sensor | Notes |
| --- | --- | --- |
| 5V | VCC | supply |
| GND | GND | ground |
| A0 | AO | level |
| D2 | DO | threshold |

Wiring and schematic: [lesson 21](/en/components/21-light-flame-and-sound-sensors/).

## Sample code

AO tells you how loud. DO is extra.

```cpp
void setup() {
  Serial.begin(9600);
  pinMode(2, INPUT);
}

void loop() {
  int raw = analogRead(A0);
  Serial.print(raw);
  Serial.print(" ");
  Serial.println(digitalRead(2) == LOW ? "loud" : "-");
  delay(20);
}
```

In silence the number sits near the middle and jitters. A clap throws it and briefly prints `loud`, if the threshold is set. A stuck `loud` means the potentiometer is too sensitive. A flat line means AO is on the supply.

## Limitations and problems

- It does not tell words apart.
- A fan nearby holds DO in alarm.
- AO from a 5 V module does not go into an ESP32 without a divider or a 3.3 V supply.

## Applications

- A clap switch.
- A noise indicator.

## Sources

- Lesson in this repository: [lesson 21](/en/components/21-light-flame-and-sound-sensors/).
