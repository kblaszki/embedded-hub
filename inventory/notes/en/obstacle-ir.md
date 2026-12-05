# IR obstacle sensor

## Basic information

- Name: reflective obstacle sensor.
- Model: an IR LED and phototransistor pair on a board with a potentiometer, KY-032 class.
- Type: sensor.
- Use: detecting that something is a few centimetres in front of a robot.
- How it works: the LED shines in infrared, and the phototransistor watches whether the light came back. This is not a measurement in centimetres. Either the reflection is above the threshold, or it is not.
- Manufacturer: a kit module, with no single brand.

## Technical specification

| Parameter | Value |
| --- | --- |
| Supply voltage | 5 V |
| Interface | digital DO. AO, when the board has it |
| Reach | a few centimetres, set with the potentiometer |
| Angle | narrow, straight ahead of the LED |

## Construction and pinout

![IR obstacle: VCC, OUT, GND](../images/obstacle-ir-pinout.svg)

Two diodes face the same way: one transmits, one receives. The pins are VCC, GND, and OUT or DO. The potentiometer is on the trace side.

| Pin | Where to find it | Function |
| --- | --- | --- |
| VCC | labeled VCC | 5 V supply |
| OUT | labeled OUT or DO | reflection threshold |
| GND | labeled GND | ground |

## How it works, step by step

1. The IR LED shines continuously or in pulses, depending on the board.
2. A light obstacle reflects some of the light into the phototransistor.
3. The comparator switches OUT when there is enough reflection.

## Wiring

![Uno: D2 to OUT](../images/obstacle-ir-wiring.svg)

OUT to D2. A black or clear obstacle reflects poorly and looks like empty space.

| Arduino Uno | IR obstacle sensor | Notes |
| --- | --- | --- |
| 5V | VCC | supply |
| GND | GND | common ground |
| D2 | OUT | obstacle |

Wiring and schematic: [lesson 12](/en/components/12-touch-and-optical-ir-sensors/).

## Sample code

A digital read. No library is required.

```cpp
void setup() {
  Serial.begin(9600);
  pinMode(2, INPUT);
}

void loop() {
  Serial.println(digitalRead(2) == LOW ? "near" : "far");
  delay(50);
}
```

On most of these boards LOW means something is there. Set the potentiometer so empty space is `far` and a hand at the distance you care about is `near`.

## Limitations and problems

- Black, glass, and sharp angles do not reflect back toward the receiver.
- Sunlight and another IR transmitter fool the threshold.
- The potentiometer at maximum gives a permanent alarm.

## Applications

- Stopping a robot before a wall.
- Detecting a hand at an edge.

## Sources

- Lesson in this repository: [lesson 12](/en/components/12-touch-and-optical-ir-sensors/).
