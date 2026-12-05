# S8050 NPN

## Basic information

- Name: a small-signal NPN transistor.
- Model: S8050 in a TO-92 package.
- Type: transistor.
- Use: a low-side switch for the 130 motor and the fan.
- How it works: a small base current lets a large current flow from collector to emitter. The emitter sits on ground. The load hangs between the supply plus and the collector.
- Manufacturer: an S8050. The kit usually does not name a brand.

## Technical specification

| Parameter | Value |
| --- | --- |
| Pin order | flat face toward you, legs down: E, B, C from the left |
| Base current | about 4.3 mA through 1 kΩ from 5 V |
| Collector current | hundreds of milliamps in a pulse. A stalled 130 motor for a long time is more than the package can shed |
| Voltage | 5 V or 3.3 V logic on the base through a resistor. The load from a separate rail |

## Construction and pinout

![S8050: E, B, C](../images/transistor-s8050-pinout.svg)

You look at the flat face. From the left: emitter, base, collector. The S8050 marking is on that face.

| Pin | Where to find it | Function |
| --- | --- | --- |
| E | left leg | emitter to GND |
| B | middle | base through 1 kΩ |
| C | right leg | collector to the load minus |

## How it works, step by step

1. Base current flows into the middle leg.
2. The collector pulls the load minus down to ground.
3. With no base current the load is off.

## Wiring

![S8050 low-side switch](../images/transistor-s8050-wiring.svg)

D5 through `resistor-1k` to the base. The emitter and the load-supply ground together with Uno GND. A flyback diode across the motor, cathode toward plus.

| Arduino Uno | S8050 NPN | Notes |
| --- | --- | --- |
| D5 | baza | through 1 kΩ |
| GND | emiter | ground |
| minus silnika | kolektor | load |

Wiring and schematic: [lesson 06](/en/components/06-transistors-and-dc-motors/).

## Sample code

You drive the base. PWM on D5 changes the average current.

```cpp
void setup() { pinMode(5, OUTPUT); }

void loop() {
  digitalWrite(5, HIGH);
  delay(1000);
  digitalWrite(5, LOW);
  delay(1000);
}
```

The load turns on and off. Stuck on while D5 is LOW: the collector is shorted to ground, or the wrong leg. It does not turn on while the base has voltage: the emitter is not at ground, or this is an S8550, not an S8050.

## Limitations and problems

- With no base resistor the pin feeds current straight into the junction.
- A motor with no flyback diode kills the transistor at turn-off.
- This is not a bridge. The motor has one direction.

## Applications

- Switching `dc-motor-130` and `fan-dc-small`.

## Sources

- Lesson in this repository: [lesson 06](/en/components/06-transistors-and-dc-motors/).
