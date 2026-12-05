# IR line tracker

## Basic information

- Name: reflectance sensor for a line.
- Model: a single IR board from the 4WD kit. A robot uses three: left, centre, and right.
- Type: sensor.
- Use: telling a dark line from a light floor.
- How it works: an IR LED shines at the floor and the receiver measures the reflection. Dark tape reflects less than a light board. The potentiometer sets the threshold. This is not a camera image.
- Manufacturer: a module from the 4WD kit, with no single brand.

## Technical specification

| Parameter | Value |
| --- | --- |
| Supply voltage | 5 V |
| Interface | digital DO. Some boards also have AO |
| Height above the floor | a few millimetres. Too high and the reflection disappears |
| Count in the kit | 3 separate boards |

## Construction and pinout

![Line tracker: VCC, OUT, GND](../images/line-tracker-module-pinout.svg)

A small board, two diodes facing down once it is mounted under the robot. Pins VCC, GND, and OUT. You trim the potentiometer on the floor the robot actually drives, not on a nearby desk.

| Pin | Where to find it | Function |
| --- | --- | --- |
| VCC | labeled VCC | 5 V supply |
| OUT | labeled OUT or DO | line or floor |
| GND | labeled GND | ground |

## How it works, step by step

1. The LED shines at the surface a few millimetres below.
2. A light floor reflects more than black tape.
3. The comparator turns that into one bit.
4. Three bits side by side say whether the line is under the left, centre, or right sensor.

## Wiring

![Uno: D2 to OUT](../images/line-tracker-module-wiring.svg)

One sensor: OUT to D2. Three sensors get three pins, for example D2, D3, and D4. VCC and GND are shared.

| Arduino Uno | IR line tracker | Notes |
| --- | --- | --- |
| 5V | VCC | shared by all three |
| GND | GND | common ground |
| D2 | OUT | one sensor. The others on D3 and D4 |

Wiring and schematic: [lesson 12](/en/components/12-touch-and-optical-ir-sensors/).

## Sample code

One bit per sensor. No library is required.

```cpp
constexpr uint8_t PIN_L = 2;
constexpr uint8_t PIN_C = 3;
constexpr uint8_t PIN_R = 4;

void setup() {
  Serial.begin(9600);
  pinMode(PIN_L, INPUT);
  pinMode(PIN_C, INPUT);
  pinMode(PIN_R, INPUT);
}

void loop() {
  Serial.print(digitalRead(PIN_L) == LOW ? "L" : "-");
  Serial.print(digitalRead(PIN_C) == LOW ? "C" : "-");
  Serial.println(digitalRead(PIN_R) == LOW ? "R" : "-");
  delay(50);
}
```

`-C-` means the line is under the centre, when LOW is black on your board. If the letters appear on a white floor, invert the test. Trimming should produce only dashes on the floor and a letter on the tape.

## Limitations and problems

- Height and the floor material change the threshold. A trim done on a desk does not fit a wood floor.
- Shiny tape and sunlight fool the receiver.
- A gap between the three boards wider than the line misses corners.

## Applications

- A robot following black tape.
- Detecting a table edge, when the floor suddenly disappears.

## Sources

- Lesson in this repository: [lesson 12](/en/components/12-touch-and-optical-ir-sensors/).
