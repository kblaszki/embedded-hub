# Vibration switch

## Basic information

- Name: a spring vibration switch.
- Model: a spring-contact module.
- Type: sensor.
- Use: detecting a tap on a case, an alarm that the device was moved.
- How it works: A thin spring inside touches the shell for a moment when you shake the board. The pulse lasts a few milliseconds and clears itself.
- Manufacturer: a kit module, with no single brand.

## Technical specification

| Parameter | Value |
| --- | --- |
| Supply voltage | 5 V |
| Current draw | typically a few to a few tens of mA |
| Interface | digital DO, often active-LOW |
| Threshold | onboard potentiometer, when fitted |

## Construction and pinout

![Vibration switch pinout](../images/vibration-switch-pinout.svg)

The board has a row of pins labeled VCC (or +), GND (or −), and S or DO. A fourth pin AO, when present, is the raw signal ahead of the comparator.

| Pin | Where to find it | Function |
| --- | --- | --- |
| VCC | labeled + or VCC | 5 V supply |
| DO | labeled S or DO | digital output |
| GND | labeled − or GND | common ground |

## How it works, step by step

1. At rest the spring hangs and the contacts are open.
2. A shock makes the spring touch the shell for a few milliseconds.
3. The module copies that to DO as a short pulse.

## Wiring

![Uno: D2 to DO, Vibration switch](../images/vibration-switch-wiring.svg)

On an Uno, DO goes to D2. When the pin floats at rest, enable `INPUT_PULLUP`. You catch a short pulse with an interrupt, because a loop with `delay` misses it.

| Arduino Uno | Vibration switch | Notes |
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

- A gentle move may not close the spring. It needs a real tap.
- The pulse can be shorter than one `loop` that calls `delay`. Without an interrupt you will not see it.
- One tap rings the spring several times. Count events with a dead time of about 50 ms.

## Applications

- An alarm that someone moved a box.
- A counter of taps on a table.

## Sources

- Lesson in this repository: [lesson 10](/en/components/10-motion-shock-tilt-switches/).
