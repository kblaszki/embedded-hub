# Optical slot sensor

## Basic information

- Name: optical slot interrupter.
- Model: a module with a transmitter and a receiver on opposite sides of a slot.
- Type: sensor.
- Use: counting teeth on a disc, an endstop, detecting that something entered the slot.
- How it works: an IR beam crosses the slot. An object in the slot breaks it and DO changes state. This does not look at a distance in front of a robot.
- Manufacturer: a kit module, with no single brand.

## Technical specification

| Parameter | Value |
| --- | --- |
| Supply voltage | 5 V |
| Interface | digital DO |
| Slot | a few millimetres wide, for a disc or a card |

## Construction and pinout

![Slot sensor: VCC, DO, GND](../images/optical-break-pinout.svg)

A fork with a slot in the middle. VCC, GND, and DO are on the board beside it. Do not present an object to the diodes from the front. The object has to enter the slot.

| Pin | Where to find it | Function |
| --- | --- | --- |
| VCC | labeled VCC | 5 V supply |
| DO | labeled DO or OUT | beam clear or broken |
| GND | labeled GND | ground |

## How it works, step by step

1. The transmitter shines across the slot onto the receiver.
2. An empty slot holds one DO state.
3. A card, a disc tooth, or a finger in the slot switches DO.

## Wiring

![Uno: D2 to DO](../images/optical-break-wiring.svg)

DO to D2. On an encoder disc the teeth have to enter the slot, not pass beside it.

| Arduino Uno | Optical slot sensor | Notes |
| --- | --- | --- |
| 5V | VCC | supply |
| GND | GND | common ground |
| D2 | DO | beam |

Wiring and schematic: [lesson 12](/en/components/12-touch-and-optical-ir-sensors/).

## Sample code

To count teeth, catch the edge. Do not sample the level in a loop with a long `delay`.

```cpp
constexpr uint8_t PIN_DO = 2;
volatile uint16_t teeth = 0;

void onTooth() { teeth++; }

void setup() {
  Serial.begin(9600);
  pinMode(PIN_DO, INPUT);
  attachInterrupt(digitalPinToInterrupt(PIN_DO), onTooth, FALLING);
}

void loop() {
  Serial.println(teeth);
  delay(200);
}
```

The counter grows when a tooth cuts the beam with a falling edge. If it stays put, switch the edge to `RISING`, or check that the disc really enters the slot.

## Limitations and problems

- Clear plastic often does not break the beam.
- Dust in the slot looks like a permanent obstacle.
- A fast disc and a `delay` in the loop drop teeth if you are not using an interrupt.

## Applications

- A revolution counter with the `encoder-disc-tt` disc.
- An endstop: a flag enters the slot.

## Sources

- Lesson in this repository: [lesson 12](/en/components/12-touch-and-optical-ir-sensors/).
