# Sensor Shield V5

## Basic information

- Name: a shield that breaks out the Uno pins.
- Model: Sensor Shield V5.
- Type: shield.
- Use: plugging sensors and servos into G-V-S headers instead of bare pins.
- How it works: the shield does not process signals. D7 on the shield is the same D7 as on the Uno. The three-pin header at D7 is ground, 5 V, and signal, in the printed order G V S.
- Manufacturer: a shield from the 4WD kit, with no single brand.

## Technical specification

| Parameter | Value |
| --- | --- |
| Logic supply | from the Uno, 5 V |
| External terminal | a separate supply for servos or motors. Do not confuse it with the 5 V pin |
| Headers | G-V-S for the digital and analog pins |
| Interface | none of its own. It is an extension of the pins |

## Construction and pinout

![Sensor Shield: G V S headers](../images/sensor-shield-v5-pinout.svg)

You stack it on the Uno so the pin labels line up. Each servo header has three pins: G at the edge is usually ground, then V, then S. Check the silkscreen on your piece, because cheap shields are sometimes labeled the other way. A wrong GVS burns a servo or a sensor.

| Pin | Where to find it | Function |
| --- | --- | --- |
| G | the first header pin, check the silkscreen | ground |
| V | the middle pin | 5 V from the Uno, unless you switch the supply |
| S | signal, the same number as on the Uno | the GPIO or ADC of that number |

## How it works, step by step

1. The sketch still uses Uno pin numbers.
2. The sensor plug goes into the G-V-S header of that number.
3. Take servo and motor current from the external terminal, not from the 5 V pin through the shield.

## Wiring

![Servo in the shield's D9 header](../images/sensor-shield-v5-wiring.svg)

Example: a servo in the D9 header, brown at G, red at V, orange at S. A three-pin analog sensor in the A0 header in the same order.

| Arduino Uno | Sensor Shield V5 | Notes |
| --- | --- | --- |
| D9 na nakładce | SIG serwa | S |
| 5V na nakładce | +5V serwa | V. A separate rail when loaded |
| GND na nakładce | GND serwa | G |

Wiring and schematic: [lesson 29](/en/components/29-l298n-tt-motors-and-shield/).

## Sample code

The shield has no address and no library. The servo code is the same as without it.

```cpp
#include <Servo.h>

Servo arm;

void setup() {
  arm.attach(9);
  arm.write(90);
}

void loop() {}
```

The servo moves, so GVS on D9 matches the silkscreen. A hot, dead servo means V and G are swapped. An analog sensor on A0 gives the same numbers as without the shield.

## Limitations and problems

- The Uno 5 V pin still has the same current limit. The shield does not raise it.
- A short from V to G on one header resets the board or burns a trace.
- Bluetooth and I2C on the shield are the same pins as on the Uno, not a second bus.

## Applications

- A quick plug-in for the servo and sensors on the 4WD robot.

## Sources

- Lesson in this repository: [lesson 29](/en/components/29-l298n-tt-motors-and-shield/).
