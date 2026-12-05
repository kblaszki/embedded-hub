# PS2 controller

## Basic information

- Name: a PlayStation-style controller module.
- Model: a board or a socket from the 45-sensor kit. This is not `joystick-xy`. It has a protocol, not two potentiometers.
- Type: input.
- Use: many buttons and two sticks on a few wires.
- How it works: the controller speaks serially. The lines are DATA, CMD, ATT (chip select), and CLK, plus 3.3 V power. Without a protocol library, plain `digitalRead` calls tell you nothing.
- Manufacturer: a kit module. The logic is 3.3 V.

## Technical specification

| Parameter | Value |
| --- | --- |
| Voltage | 3.3 V. 5 V on the supply pin damages the controller |
| Interface | serial, the PS2X_lib library |
| Lines | DATA, CMD, ATT, CLK |

## Construction and pinout

![PS2: DATA, CMD, ATT, CLK, 3.3V, GND](../images/ps2-joystick-pinout.svg)

Labels on the plug or the board: DATA, CMD, ATT or CS, CLK, 3.3V, GND. If your piece only has VRx, VRy, and SW, it is `joystick-xy`, not this module.

| Pin | Where to find it | Function |
| --- | --- | --- |
| 3.3V | labeled 3.3V | supply, not 5 V |
| GND | labeled GND | ground |
| DATA | labeled DATA | from the controller to the Uno |
| CMD | labeled CMD | from the Uno to the controller |
| ATT | labeled ATT or CS | chip select |
| CLK | labeled CLK | clock |

## How it works, step by step

1. The library pulls ATT low.
2. It sends bytes on CMD in time with CLK.
3. The controller sends button and stick state back on DATA.

## Wiring

![Uno: 3.3 V and the four protocol lines](../images/ps2-joystick-wiring.svg)

Supply from the Uno's 3.3 V pin. Lines into 5 V GPIO are tolerated by some pads, but a level shifter or an ESP32, which is already 3.3 V, is the safer match. Confirm the labels first, so you do not load the protocol onto a plain analog joystick.

| Arduino Uno | PS2 controller | Notes |
| --- | --- | --- |
| 3.3V | 3.3V | not 5V |
| GND | GND | ground |
| D12 | DATA | an example library pin |
| D11 | CMD | an example pin |
| D10 | ATT | chip select |
| D13 | CLK | clock |

Wiring and schematic: [lesson 07](/en/components/07-joystick-xy-and-ps2-pad/).

## Sample code

The PS2X_lib library. The pins in the constructor have to be the ones you actually wired. This skeleton shows an argument order that library builds often expect: clock, command, attention, data. Check the header of your copy, because forks differ by one position.

```cpp
#include <PS2X_lib.h>

PS2X pad;

void setup() {
  Serial.begin(9600);
  int err = pad.config_gamepad(13, 11, 10, 12, false, false);
  if (err != 0) Serial.println(err);
}

void loop() {
  pad.read_gamepad();
  Serial.println(pad.Analog(PSS_LX));
  delay(50);
}
```

Error code 0 and a stick number that moves with the left stick means the pins and 3.3 V are right. An error other than zero is the wrong wire order or a pad with no supply. A stuck zero on the stick while the pad is alive is the wrong analog index.

## Limitations and problems

- 5 V on the supply damages the pad.
- This is not a KY-023 analog joystick. Different pins, different code.
- Long wires with no common ground drop bits.

## Applications

- Driving a robot from a pad.

## Sources

- Lesson in this repository: [lesson 07](/en/components/07-joystick-xy-and-ps2-pad/).
