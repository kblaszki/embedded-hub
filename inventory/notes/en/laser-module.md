# Laser module

## Basic information

- Name: laser diode module.
- Model: KY-008 class, visible light around 650 nm.
- Type: actuator.
- Use: a dot on a wall, a barrier with a photoresistor on the other side.
- How it works: the laser diode shines a narrow beam when it gets current. The module already has a resistor. The beam is small and bright. You do not look into the aperture and you do not aim it at eyes.
- Manufacturer: a kit module, with no single brand.

## Technical specification

| Parameter | Value |
| --- | --- |
| Voltage | 5 V |
| Current | typically under 30 mA, the resistor is on the board |
| Colour | red, about 650 nm |
| Drive | HIGH on S turns it on. This is not a safe PWM dimmer for the diode |

## Construction and pinout

![Laser: S, plus, minus](../images/laser-module-pinout.svg)

Three pins: S, VCC or a middle plus, and minus. On some boards S and VCC are tied by a jumper and the module lights from supply alone. Remove the jumper if you want GPIO control.

| Pin | Where to find it | Function |
| --- | --- | --- |
| S | labeled S | enable from a GPIO |
| + | VCC or the middle pin | 5 V |
| − | labeled − or GND | ground |

## How it works, step by step

1. HIGH on S lets current through the diode.
2. A dot appears on the wall.
3. LOW turns the dot off.

## Wiring

![Uno: D8 to S](../images/laser-module-wiring.svg)

Aim at a wall before you connect power. S on D8.

| Arduino Uno | Laser module | Notes |
| --- | --- | --- |
| 5V | + | supply |
| GND | − | ground |
| D8 | S | enable |

Wiring and schematic: [lesson 17](/en/components/17-laser-and-ir-remote/).

## Sample code

A plain output. Do not use this sketch while looking into the diode.

```cpp
void setup() { pinMode(8, OUTPUT); }

void loop() {
  digitalWrite(8, HIGH);
  delay(200);
  digitalWrite(8, LOW);
  delay(800);
}
```

The dot on the wall blinks. No dot while the board is warm: reversed polarity, or the jumper is off and S is open. You do not check the beam with your eyes.

## Limitations and problems

- A beam in the eye damages sight, even from a “small” kit module.
- A shiny surface reflects the dot somewhere you did not aim.
- PWM can sit outside the current the resistor was chosen for. Keep it on or off.

## Applications

- A wall pointer controlled by a pin.
- A barrier: a photoresistor sees the dot or its absence.

## Sources

- Lesson in this repository: [lesson 17](/en/components/17-laser-and-ir-remote/).
