# Knock sensor

## Basic information

- Name: a knock sensor on a piezo disc.
- Model: a board with a piezo disc and a comparator, the 37-in-1 kit class.
- Type: sensor.
- Use: a response to a knock on a table or a case.
- How it works: The piezo disc produces a voltage spike when you tap it. A comparator on the board turns that spike into a digital level. This is not a microphone for speech.
- Manufacturer: a kit module, with no single brand.

## Technical specification

| Parameter | Value |
| --- | --- |
| Supply voltage | 5 V |
| Current draw | typically a few to a few tens of mA |
| Interface | digital DO, often active-LOW |
| Threshold | onboard potentiometer, when fitted |

## Construction and pinout

![Knock sensor pinout](../images/knock-sensor-pinout.svg)

The board has a row of pins labeled VCC (or +), GND (or −), and S or DO. A fourth pin AO, when present, is the raw signal ahead of the comparator.

| Pin | Where to find it | Function |
| --- | --- | --- |
| VCC | labeled + or VCC | 5 V supply |
| DO | labeled S or DO | digital output |
| GND | labeled − or GND | common ground |

## How it works, step by step

1. A tap bends the piezo disc and a short voltage pulse appears.
2. The comparator compares it with the potentiometer threshold.
3. DO changes state for the pulse, usually a few milliseconds.

## Wiring

![Uno: D2 to DO, Knock sensor](../images/knock-sensor-wiring.svg)

On an Uno, DO goes to D2. When the pin floats at rest, enable `INPUT_PULLUP`. You catch a short pulse with an interrupt, because a loop with `delay` misses it.

| Arduino Uno | Knock sensor | Notes |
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

- Waving the board in the air does almost nothing. Tap the surface the module is screwed to.
- A potentiometer set too sensitive hears footsteps in the room. Set too dull, it misses a knock.
- AO, when fitted, is the raw piezo waveform and the peak can exceed 5 V. Take DO into a GPIO.

## Applications

- A tap-to-toggle switch.
- A hit counter.

## Sources

- Lesson in this repository: [lesson 10](/en/components/10-motion-shock-tilt-switches/).
