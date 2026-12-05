# XY joystick

## Basic information

- Name: analog joystick with a push button.
- Model: a KY-023-class module, two 10 kΩ potentiometers and a contact under the stick.
- Type: input.
- Use: driving a robot, a servo, or a menu.
- How it works: tilting turns two potentiometers. A press shorts SW to ground. The module does not send coordinates, only two voltages and a contact.
- Manufacturer: a kit module, with no single brand.

## Technical specification

| Parameter | Value |
| --- | --- |
| Supply voltage | 5 V |
| Current draw | about 1 mA |
| Axes | 0–5 V, about 2.5 V at rest |
| ADC on an Uno | 0–1023, rest usually 495–530 |
| Button | active-LOW, needs `INPUT_PULLUP` |
| Dead zone | about ±45 counts around 512 |

## Construction and pinout

![Joystick: GND, +5V, VRx, VRy, SW](../images/joystick-xy-pinout.svg)

The pins stand in a row on the edge and are labeled GND, +5V, VRx, VRy, SW. The axis that moves left and right is usually VRx, but a cheap board sometimes swaps them. Check with one movement.

| Pin | Where to find it | Function |
| --- | --- | --- |
| +5V | labeled +5V | potentiometer supply |
| GND | labeled GND | ground |
| VRx | labeled VRx | one axis, to A0 |
| VRy | labeled VRy | the other axis, to A1 |
| SW | labeled SW | contact to ground when pressed |

## How it works, step by step

1. Each potentiometer is a divider between 5 V and ground.
2. The stick moves the wiper and changes the VRx or VRy voltage.
3. The spring returns near the centre, rarely exactly to 512.
4. Pressing the stick shorts SW to GND.

## Formulas

From the reading you make a deflection from −1 to 1, with a dead zone:

`delta = analogRead(pin) - 512`

`axis = abs(delta) < 45 ? 0 : delta / 512.0`

Without the dead zone a motor or a servo creeps while the stick is resting.

## Wiring

![Uno: A0, A1, and D2](../images/joystick-xy-wiring.svg)

VRx to A0, VRy to A1, SW to D2 with a pull-up.

| Arduino Uno | XY joystick | Notes |
| --- | --- | --- |
| 5V | +5V | supply |
| GND | GND | common ground |
| A0 | VRx | axis |
| A1 | VRy | axis |
| D2 | SW | `INPUT_PULLUP` |

Wiring and schematic: [lesson 07](/en/components/07-joystick-xy-and-ps2-pad/).

## Sample code

Two `analogRead` calls and one digital pin. No library is required.

```cpp
constexpr uint8_t PIN_SW = 2;

float axis(int pin) {
  int delta = analogRead(pin) - 512;
  if (abs(delta) < 45) return 0.0f;
  return delta / 512.0f;
}

void setup() {
  Serial.begin(9600);
  pinMode(PIN_SW, INPUT_PULLUP);
}

void loop() {
  Serial.print(axis(A0), 2);
  Serial.print(" ");
  Serial.print(axis(A1), 2);
  Serial.print(" ");
  Serial.println(digitalRead(PIN_SW) == LOW ? "click" : "-");
  delay(50);
}
```

The first two numbers are axes from about −1 to 1. Zero at rest is intentional. `click` means the stick is pressed. If left-right moves the second number, swap A0 and A1 in the description, not in the mechanism.

## Limitations and problems

- The mechanical centre is not 512. Without a dead zone the drive will not sit still.
- On an ESP32, 5 V from VRx is too high. Power the joystick from 3.3 V, and the whole scale fits the ADC.
- SW without a pull-up floats and clicks at random.

## Applications

- Driving a robot.
- Positioning a servo.
- Moving a cursor through a menu.

## Sources

- Lesson in this repository: [lesson 07](/en/components/07-joystick-xy-and-ps2-pad/).
