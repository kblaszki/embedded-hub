# Hall magnetic module

## Basic information

- Name: a digital magnetic-field module.
- Model: a separate board from the 45-sensor kit, beside `hall-switch`.
- Type: sensor.
- Use: the same job as the Hall switch: a magnet, revolutions, a closed door.
- How it works: This is the kit's other digital Hall board. It works like `hall-switch`: a magnet's field switches DO. The difference is the board and the threshold, not the principle.
- Manufacturer: a kit module, with no single brand.

## Technical specification

| Parameter | Value |
| --- | --- |
| Supply voltage | 5 V |
| Current draw | typically a few to a few tens of mA |
| Interface | digital DO, often active-LOW |
| Threshold | onboard potentiometer, when fitted |

## Construction and pinout

![Hall magnetic module pinout](../images/hall-magnetic-pinout.svg)

The board has a row of pins labeled VCC (or +), GND (or −), and S or DO. A fourth pin AO, when present, is the raw signal ahead of the comparator.

| Pin | Where to find it | Function |
| --- | --- | --- |
| VCC | labeled + or VCC | 5 V supply |
| DO | labeled S or DO | digital output |
| GND | labeled − or GND | common ground |

## How it works, step by step

1. The Hall sensor on the board sees the field component perpendicular to its face.
2. A comparator turns that into a DO level.
3. You bring the magnet face-on, not only lay it beside the edge.

## Wiring

![Uno: D2 to DO, Hall magnetic module](../images/hall-magnetic-wiring.svg)

On an Uno, DO goes to D2. When the pin floats at rest, enable `INPUT_PULLUP`. You catch a short pulse with an interrupt, because a loop with `delay` misses it.

| Arduino Uno | Hall magnetic module | Notes |
| --- | --- | --- |
| 5V | VCC | supply |
| GND | GND | common ground |
| D2 | DO | signal |

Wiring and schematic: [lesson 11](/en/components/11-magnetic-hall-and-reed-sensors/).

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

- Two Hall boards from one kit have different thresholds. Do not assume the knob setting from one fits the other.
- Plain steel, with no magnet, is usually not enough.
- Swapping in an analog module (`hall-linear`, `hall-analog`) puts a voltage on the pin you treat as a switch, so DO looks stuck or noisy.

## Applications

- A spare magnet sensor beside `hall-switch`.
- A lid endstop.

## Sources

- Lesson in this repository: [lesson 11](/en/components/11-magnetic-hall-and-reed-sensors/).
