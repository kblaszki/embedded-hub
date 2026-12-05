# S8550 PNP

## Basic information

- Name: a PNP transistor, the pair of the S8050.
- Model: S8550, TO-92.
- Type: transistor.
- Use: a high-side switch, when the load's minus has to stay tied to ground.
- How it works: it conducts when the base is lower than the emitter. Base current flows out of the base, not in. The emitter is on the plus side. The S8050 sketch, unchanged, will not work here.
- Manufacturer: an S8550.

## Technical specification

| Parameter | Value |
| --- | --- |
| Pin order | E, B, C from the left, flat face toward you |
| Turn-on | base pulled down through a resistor |
| Emitter | to the load's positive rail |
| Difference from the S8050 | the base current and the emitter sit the other way |

## Construction and pinout

![S8550: E, B, C, emitter on plus](../images/transistor-s8550-pinout.svg)

The same E-B-C order as the S8050. You see the difference in the S8550 marking, and in the emitter going to plus, not to ground.

| Pin | Where to find it | Function |
| --- | --- | --- |
| E | left leg | emitter to plus |
| B | middle | base through 1 kΩ to a GPIO |
| C | right leg | collector to the load plus |

## How it works, step by step

1. The emitter sits on the positive rail.
2. The GPIO pulls the base down through 1 kΩ and the transistor conducts.
3. HIGH on the GPIO, close to the emitter voltage, turns the switch off.

## Wiring

![S8550 high-side switch](../images/transistor-s8550-wiring.svg)

With the load supply at the Uno's 5 V, the high-side switch works, because HIGH on the base equals the emitter. With a 9 V load, a 5 V GPIO will not turn the PNP fully off. Stay at 5 V.

| Arduino Uno | S8550 PNP | Notes |
| --- | --- | --- |
| 5V | emiter | plus |
| D5 | baza | through 1 kΩ. LOW turns it on |
| kolektor | plus obciążenia | the load's other end to GND |

Wiring and schematic: [lesson 06](/en/components/06-transistors-and-dc-motors/).

## Sample code

LOW turns it on. That is the opposite of the S8050.

```cpp
void setup() {
  pinMode(5, OUTPUT);
  digitalWrite(5, HIGH);
}

void loop() {
  digitalWrite(5, LOW);
  delay(1000);
  digitalWrite(5, HIGH);
  delay(1000);
}
```

The load runs while the pin is LOW. If it runs all the time, the emitter is at a higher voltage than the pin's HIGH, and the base never reaches the emitter.

## Limitations and problems

- A PNP on a 9 V rail driven from 5 V stays partly on.
- Swapped into a low-side circuit, it does not conduct.

## Applications

- Switching the plus of a load whose ground stays fixed.

## Sources

- Lesson in this repository: [lesson 06](/en/components/06-transistors-and-dc-motors/).
