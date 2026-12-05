# Tactile push button

## Basic information

- Name: a momentary push button.
- Model: a tact switch, four legs, contacts shorted in pairs along the sides.
- Type: input.
- Use: a click that lasts while you hold it.
- How it works: a press shorts the two sides. With no pull-up the pin floats. `INPUT_PULLUP` holds HIGH, and the button to ground makes LOW.
- Manufacturer: a kit part.

## Technical specification

| Parameter | Value |
| --- | --- |
| Contact | momentary, normally open |
| Legs | four. The two on one side are already shorted |
| Interface | a GPIO with `INPUT_PULLUP` |
| Bounce | a few milliseconds on press and release |

## Construction and pinout

![Button: the two sides of the contact](../images/pushbutton-tactile-pinout.svg)

The button has four legs and a gap in the body. The legs on one side of the gap are shorted together all the time. For the circuit you take one leg from the left and one from the right. On a breadboard it sits comfortably across the centre channel.

| Pin | Where to find it | Function |
| --- | --- | --- |
| A | one side | to D2 |
| B | the other side | to GND |

## How it works, step by step

1. At rest the pull-up holds D2 HIGH.
2. A press shorts D2 to ground.
3. Release gives the pin back to the pull-up. For a few milliseconds the contact still bounces.

## Wiring

![D2 and GND, pull-up in the pin](../images/pushbutton-tactile-wiring.svg)

One side to D2, the other to GND. No resistor to 5 V, because the pull-up is in the pin.

| Arduino Uno | Tactile push button | Notes |
| --- | --- | --- |
| D2 | jedna strona | `INPUT_PULLUP` |
| GND | druga strona | a press makes LOW |

Wiring and schematic: [lesson 03](/en/components/03-button-input-pullup/).

## Sample code

No library. A short time gate rejects the bounce.

```cpp
void setup() {
  Serial.begin(9600);
  pinMode(2, INPUT_PULLUP);
}

void loop() {
  if (digitalRead(2) == LOW) {
    delay(20);
    if (digitalRead(2) == LOW) Serial.println("down");
    while (digitalRead(2) == LOW) {}
  }
}
```

`down` once per press. A stream of lines with no finger on the button is a floating pin: missing `INPUT_PULLUP`, or both legs from the same already-shorted side.

## Limitations and problems

- Two legs from one side short nothing when you press, because they are already shorted.
- With no filter one click looks like several.

## Applications

- Start, confirm, change mode.

## Sources

- Lesson in this repository: [lesson 03](/en/components/03-button-input-pullup/).
