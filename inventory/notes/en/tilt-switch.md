# Tilt switch

## Basic information

- Name: a tilt sensor with a ball.
- Model: a ball-switch module, often on a small kit board.
- Type: sensor.
- Use: a tip-over alarm, toy orientation, a lockout when the device is upside down.
- How it works: A ball inside shorts or opens the contacts when you tip the board. This is a level, not a pulse. It stays as you leave it.
- Manufacturer: a kit module, with no single brand.

## Technical specification

| Parameter | Value |
| --- | --- |
| Supply voltage | 5 V |
| Current draw | typically a few to a few tens of mA |
| Interface | digital DO, often active-LOW |
| Threshold | onboard potentiometer, when fitted |

## Construction and pinout

![Tilt switch pinout](../images/tilt-switch-pinout.svg)

The board has a row of pins labeled VCC (or +), GND (or −), and S or DO. A fourth pin AO, when present, is the raw signal ahead of the comparator.

| Pin | Where to find it | Function |
| --- | --- | --- |
| VCC | labeled + or VCC | 5 V supply |
| DO | labeled S or DO | digital output |
| GND | labeled − or GND | common ground |

## How it works, step by step

1. In one orientation the ball sits on the contacts and shorts them.
2. After you tip it, the ball rolls off and the circuit opens.
3. The module output holds that state until you turn the board again.

## Wiring

![Uno: D2 to DO, Tilt switch](../images/tilt-switch-wiring.svg)

On an Uno, DO goes to D2. This is a level, not a pulse, so `digitalRead` in the loop is enough. When the pin floats, enable `INPUT_PULLUP`.

| Arduino Uno | Tilt switch | Notes |
| --- | --- | --- |
| 5V | VCC | supply |
| GND | GND | common ground |
| D2 | DO | signal |

Wiring and schematic: [lesson 10](/en/components/10-motion-shock-tilt-switches/).

## Sample code

The interface is a GPIO pin. No library is required. The sketch prints the level every 200 ms and skips the ball's bounce.

```cpp
constexpr uint8_t PIN_DO = 2;

void setup() {
  Serial.begin(9600);
  pinMode(PIN_DO, INPUT_PULLUP);
}

void loop() {
  Serial.println(digitalRead(PIN_DO) == LOW ? "closed" : "open");
  delay(200);
}
```

`closed` means the pin is LOW and the ball is holding the contacts. After you tip it, the line changes to `open` and stays there until you turn the sensor back.

## Limitations and problems

- The ball bounces when shaken and produces a burst of closures. For an alarm, require the state to hold for a few tens of milliseconds.
- The trip angle is rough, tens of degrees, and varies by piece.
- The contacts bounce. A fast count with no interrupt filtering counts extras.

## Applications

- An alarm when a robot is on its side.
- Cutting heat when a case tips over.

## Sources

- Lesson in this repository: [lesson 10](/en/components/10-motion-shock-tilt-switches/).
