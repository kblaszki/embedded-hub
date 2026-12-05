# Large reed switch

## Basic information

- Name: reed switch on a larger board.
- Model: the same kind of contact as `reed-switch-mini`, on a larger kit board.
- Type: sensor.
- Use: a magnet on a door or a guard, when the small board is mechanically too tight.
- How it works: the contacts in the glass tube close in a magnetic field and open when the magnet leaves.
- Manufacturer: a kit module, with no single brand.

## Technical specification

| Parameter | Value |
| --- | --- |
| Module voltage | 5 V |
| Interface | digital DO |
| Difference from the mini | a larger board and often a longer tube, so the magnet works from a slightly greater distance |

## Construction and pinout

![Large reed: VCC, DO, GND](../images/reed-switch-large-pinout.svg)

A larger board, the tube in the middle, pins on the edge. Labels VCC, GND, and DO or S.

| Pin | Where to find it | Function |
| --- | --- | --- |
| VCC | labeled VCC or + | supply |
| DO | labeled DO or S | contact state |
| GND | labeled GND or − | ground |

## How it works, step by step

1. A magnet along the tube closes the contacts.
2. The module presents the state on DO.
3. After you remove the magnet the contact returns and DO returns.

## Wiring

![Uno: D2 to the large reed](../images/reed-switch-large-wiring.svg)

The same as the mini: DO to D2, common ground.

| Arduino Uno | Large reed switch | Notes |
| --- | --- | --- |
| 5V | VCC | supply |
| GND | GND | common ground |
| D2 | DO | state |

Wiring and schematic: [lesson 11](/en/components/11-magnetic-hall-and-reed-sensors/).

## Sample code

The same sketch as for the small reed switch.

```cpp
constexpr uint8_t PIN_DO = 2;

void setup() {
  Serial.begin(9600);
  pinMode(PIN_DO, INPUT_PULLUP);
}

void loop() {
  Serial.println(digitalRead(PIN_DO) == LOW ? "magnet" : "open");
  delay(20);
}
```

`magnet` is LOW. The longer tube usually catches a magnet from a slightly greater distance than the mini.

## Limitations and problems

- The larger board cracks more easily at the tube joint when you force it into a case.
- Contact bounce is the same as in the small tube.
- Do not put motor current through the contact.

## Applications

- A door sensor when the mini is too small for the bracket.
- A magnetic safety guard.

## Sources

- Lesson in this repository: [lesson 11](/en/components/11-magnetic-hall-and-reed-sensors/).
