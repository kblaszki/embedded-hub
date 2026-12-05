# Impact sensor

## Basic information

- Name: an impact sensor.
- Model: a shock module from the kit, separate from `vibration-switch`.
- Type: sensor.
- Use: detecting a drop or a hard hit on a case.
- How it works: Inside is a switch or a ball that briefly shorts the contacts on a hard shock. The threshold is higher than a vibration switch: a light tap often does nothing.
- Manufacturer: a kit module, with no single brand.

## Technical specification

| Parameter | Value |
| --- | --- |
| Supply voltage | 5 V |
| Current draw | typically a few to a few tens of mA |
| Interface | digital DO, often active-LOW |
| Threshold | onboard potentiometer, when fitted |

## Construction and pinout

![Impact sensor pinout](../images/impact-sensor-pinout.svg)

The board has a row of pins labeled VCC (or +), GND (or −), and S or DO. A fourth pin AO, when present, is the raw signal ahead of the comparator.

| Pin | Where to find it | Function |
| --- | --- | --- |
| VCC | labeled + or VCC | 5 V supply |
| DO | labeled S or DO | digital output |
| GND | labeled − or GND | common ground |

## How it works, step by step

1. At rest the contacts are open.
2. A hard impact shorts them for a short moment.
3. DO repeats that pulse.

## Wiring

![Uno: D2 to DO, Impact sensor](../images/impact-sensor-wiring.svg)

On an Uno, DO goes to D2. When the pin floats at rest, enable `INPUT_PULLUP`. You catch a short pulse with an interrupt, because a loop with `delay` misses it.

| Arduino Uno | Impact sensor | Notes |
| --- | --- | --- |
| 5V | VCC | supply |
| GND | GND | common ground |
| D2 | DO | signal |

Wiring and schematic: [lesson 10](/en/components/10-motion-shock-tilt-switches/).

## Sample code

The interface is a GPIO pin. No library is required. This sketch catches an edge on D2 and holds a flag until the loop prints it.

```cpp
constexpr uint8_t PIN_DO = 2;
volatile bool hit = false;

void onEdge() { hit = true; }

void setup() {
  Serial.begin(9600);
  pinMode(PIN_DO, INPUT_PULLUP);
  attachInterrupt(digitalPinToInterrupt(PIN_DO), onEdge, CHANGE);
}

void loop() {
  if (hit) {
    hit = false;
    Serial.println(digitalRead(PIN_DO) == LOW ? "closed" : "open");
  }
}
```

`closed` means the pin is LOW. On comparator modules the direction depends on the potentiometer: turn it until rest is stable and the event changes the line.

## Limitations and problems

- A motor vibrating nearby can sit under the threshold or, with a bad mount, cause false alarms.
- The pulse is short. Read it with an interrupt on D2.
- Several bounces of the ball after one hit look like several events.

## Applications

- A drop alarm.
- Robot collision detection.

## Sources

- Lesson in this repository: [lesson 10](/en/components/10-motion-shock-tilt-switches/).
