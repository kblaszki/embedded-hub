# Digital Hall switch

## Basic information

- Name: a digital Hall switch.
- Model: a small module with a Hall sensor and usually a comparator.
- Type: sensor.
- Use: magnet detection, a revolution counter, a contactless endstop.
- How it works: A semiconductor in a magnetic field switches the output. It responds to a pole, not to plain metal coming close. It returns by itself when the magnet leaves.
- Manufacturer: a kit module, with no single brand.

## Technical specification

| Parameter | Value |
| --- | --- |
| Supply voltage | 5 V |
| Current draw | typically a few to a few tens of mA |
| Interface | digital DO, often active-LOW |
| Threshold | onboard potentiometer, when fitted |

## Construction and pinout

![Digital Hall switch pinout](../images/hall-switch-pinout.svg)

The board has a row of pins labeled VCC (or +), GND (or −), and S or DO. A fourth pin AO, when present, is the raw signal ahead of the comparator.

| Pin | Where to find it | Function |
| --- | --- | --- |
| VCC | labeled + or VCC | 5 V supply |
| DO | labeled S or DO | digital output |
| GND | labeled − or GND | common ground |

## How it works, step by step

1. With no magnet the output holds its idle state.
2. Bringing the right pole close switches the sensor.
3. Removing the magnet restores idle. This is not a latch.

## Wiring

![Uno: D2 to DO, Digital Hall switch](../images/hall-switch-wiring.svg)

On an Uno, DO goes to D2. When the pin floats at rest, enable `INPUT_PULLUP`. You catch a short pulse with an interrupt, because a loop with `delay` misses it.

| Arduino Uno | Digital Hall switch | Notes |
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

- The wrong magnet pole may never switch a unipolar sensor.
- A magnet that is too far or too weak leaves DO at rest. Start at a few millimetres.
- Next to a DC motor the field disturbs the reading.

## Applications

- A wheel revolution counter with a magnet on a spoke.
- A door-closed sensor.

## Sources

- Lesson in this repository: [lesson 11](/en/components/11-magnetic-hall-and-reed-sensors/).
