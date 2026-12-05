# Key switch

## Basic information

- Name: a taller button, or a small button module.
- Model: the kit key switch. It is sometimes the button with a cap, sometimes a board with an S pin.
- Type: input.
- Use: the same click as a tact switch, easier under a finger.
- How it works: the contact shorts the signal to ground. A three-pin module sometimes has its own resistor. You still read it as active-LOW.
- Manufacturer: a kit part.

## Technical specification

| Parameter | Value |
| --- | --- |
| Contact | momentary |
| 3-pin module | VCC, GND, S |
| Bare button | two sides, like `pushbutton-tactile` |

## Construction and pinout

![Key switch: S and GND](../images/key-switch-pinout.svg)

If you see three labeled pins, use those. If you see only the button, treat it as a tact switch: two sides, a pull-up, ground.

| Pin | Where to find it | Function |
| --- | --- | --- |
| S | labeled S, or one side | to D2 |
| GND | labeled GND, or the other side | ground |
| VCC | module only | 5 V, when the board has its own pull-up |

## How it works, step by step

1. At rest the pin is HIGH.
2. A press makes LOW.

## Wiring

![D2 to S](../images/key-switch-wiring.svg)

D2 and GND. VCC only when the board really has a third pin.

| Arduino Uno | Key switch | Notes |
| --- | --- | --- |
| D2 | S | `INPUT_PULLUP` |
| GND | GND | press |

Wiring and schematic: [lesson 03](/en/components/03-button-input-pullup/).

## Sample code

The same read as the tactile button.

```cpp
void setup() {
  Serial.begin(9600);
  pinMode(2, INPUT_PULLUP);
}

void loop() {
  Serial.println(digitalRead(2) == LOW ? "down" : "up");
  delay(50);
}
```

`down` while you hold it. If the module is active-HIGH, the word is reversed, and you keep the test that matches your finger.

## Limitations and problems

- A module and a bare button have different pins. Do not add 5 V across the two legs of a bare button.

## Applications

- A more comfortable button in a case.

## Sources

- Lesson in this repository: [lesson 03](/en/components/03-button-input-pullup/).
