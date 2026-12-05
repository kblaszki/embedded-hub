# Mini reed switch

## Basic information

- Name: reed switch, small board.
- Model: a glass tube with contacts, on a small kit module.
- Type: sensor.
- Use: detecting a magnet on a door, a window, or a lid.
- How it works: two contacts in the tube close when you bring a magnet close. They do not use a Hall sensor. When the magnet leaves, they spring open again.
- Manufacturer: a kit module, with no single brand.

## Technical specification

| Parameter | Value |
| --- | --- |
| Module voltage | 5 V, when the board has a resistor or a comparator |
| The contact itself | passive. It carries a small current, not a relay coil |
| Interface | digital, closed or open |
| Reach | a few to a few tens of millimetres, depending on the magnet |

## Construction and pinout

![Mini reed: VCC, DO, GND](../images/reed-switch-mini-pinout.svg)

A small board, with the tube on top. VCC, GND, and DO (or S) are labeled. A bare tube has only two legs, and then you add the pull-up yourself.

| Pin | Where to find it | Function |
| --- | --- | --- |
| VCC | labeled + or VCC | board supply |
| DO | labeled S or DO | contact state |
| GND | labeled − or GND | ground |

## How it works, step by step

1. At rest the contacts in the tube are open.
2. The magnet's field pulls them together and the circuit closes.
3. The module copies that to a digital pin. With a bare tube you short the pin to ground and read `INPUT_PULLUP`.

## Wiring

![Uno: D2 to the reed switch](../images/reed-switch-mini-wiring.svg)

DO goes to D2. You bring the magnet along the tube, not necessarily at its end.

| Arduino Uno | Mini reed switch | Notes |
| --- | --- | --- |
| 5V | VCC | supply |
| GND | GND | common ground |
| D2 | DO | contact state |

Wiring and schematic: [lesson 11](/en/components/11-magnetic-hall-and-reed-sensors/).

## Sample code

The interface is GPIO. No library is required. The contact bounces, so a short filter in the sketch belongs here.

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

`magnet` means LOW on D2. If your board's label is the other way, swap the words in the code, not the wiring.

## Limitations and problems

- The tube cracks if you bend the legs right at the glass.
- The contact does not like coil or lamp current. Keep it on a GPIO.
- Contact bounce produces several edges for one approach.

## Applications

- A door-open sensor.
- A lid switch without a Hall sensor.

## Sources

- Lesson in this repository: [lesson 11](/en/components/11-magnetic-hall-and-reed-sensors/).
