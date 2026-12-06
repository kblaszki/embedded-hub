# Lesson 02 — First power: four motors in the air

**Source:** [4WD Kit (AliExpress)](https://pl.aliexpress.com/item/1005006682320516.html) · **Also in:** [Polski](../pl/02-l298n-motor-driver.md)

## Goal

Run the left pair and the right pair forward and back, with the wheels in the air. The `ENA` and `ENB` jumpers stay on. The shield is not on yet.

## Success criteria

- [ ] On `LEFT FORWARD` both left wheels roll forward and both right wheels stay still.
- [ ] The same is true of the other three steps.
- [ ] The heatsink is cool or barely warm afterwards.
- [ ] The upper deck is still off, because a wrong direction is fixed at the screws, not in the sketch.

## Parts

| Qty | Part | id |
| --- | --- | --- |
| 1 | Lower deck from lesson 01 | `chassis-acrylic-4wd`, `gear-motor-tt` |
| 1 | Bridge | `l298n-motor-driver` |
| 1 | Holder and 4 fresh alkaline AA cells | `battery-holder-4aa` |
| 1 | Uno and USB cable | `arduino-uno-r3`, `usb-cable-uno` |
| 1 | Jumpers | `jumper-wires` |

Note: [L298N](../../../inventory/notes/en/l298n-motor-driver.md).

## Basic information

- Name: dual H-bridge.
- One channel is two direction inputs and one enable. The enable is jumpered, so the channel is either full on or off.
- Wheel current comes from the `+12V` screw, not from an Uno pin.
- The two motors on one side are in parallel. Their currents add.

## Technical specification

| Input | This lesson |
| --- | --- |
| `ENA`, `ENB` | jumper on. Do not land an Uno wire here |
| `5V_EN` | on. `+5V` pin empty |
| `IN1` | `D4` |
| `IN2` | `D7` |
| `IN3` | `D8` |
| `IN4` | `D12` |
| `+12V` | holder red |
| `GND` | holder black, and a separate wire to Uno `GND` |

`IN1` HIGH and `IN2` LOW spin the channel one way. Swap them for the other way. Both LOW release it. With the `ENA` / `ENB` jumpers there is no speed control. That arrives in lesson 04.

## Construction and pinout

![L298N pinout](../../../inventory/notes/images/l298n-motor-driver-pinout.svg)

The `ENA` jumper sits on two pins. The one in line with `IN1`–`IN4` is the input. The one behind it is tied to 5 V. This lesson leaves the jumper on, so you touch neither pin with a wire.

## How it works, step by step

1. Put the deck on a box. All four wheels hang.
2. Holder switch off, or cells out. USB unplugged.
3. Land the motor pairs as in the table. Two strands under one screw are twisted together, not laid in loose.
4. Holder red on `+12V`, black on `GND`, and a second wire from that same `GND` to Uno `GND`.
5. `D4` `D7` `D8` `D12` to `IN1` `IN2` `IN3` `IN4`.
6. Upload over USB. Open Serial Monitor at 9600. Only then switch the holder on.

## Wiring

![Bench test, ENA and ENB jumpers on](../images/02-l298n-bench-wiring.svg)

| Uno | L298N | Motors |
| --- | --- | --- |
| `D4` | `IN1` | |
| `D7` | `IN2` | |
| `D8` | `IN3` | |
| `D12` | `IN4` | |
| `GND` | `GND` | |
| | `OUT1` / `OUT2` | left pair, parallel |
| | `OUT3` / `OUT4` | right pair, parallel |
| | `+12V` | holder red |

If both left wheels run backward on `LEFT FORWARD`, swap the whole of `OUT1` with `OUT2`. If they run against each other, swap only the motor that is wrong. Do the same on the right with `OUT3` and `OUT4`. After that the sketch never compensates for them.

## Sample code

```cpp
const int IN1 = 4;
const int IN2 = 7;
const int IN3 = 8;
const int IN4 = 12;

void stopAll() {
  digitalWrite(IN1, LOW);
  digitalWrite(IN2, LOW);
  digitalWrite(IN3, LOW);
  digitalWrite(IN4, LOW);
}

void setup() {
  Serial.begin(9600);
  pinMode(IN1, OUTPUT);
  pinMode(IN2, OUTPUT);
  pinMode(IN3, OUTPUT);
  pinMode(IN4, OUTPUT);
  stopAll();
  Serial.println("wheels off the desk");
  delay(2000);
}

void loop() {
  Serial.println("LEFT FORWARD");
  digitalWrite(IN1, HIGH);
  digitalWrite(IN2, LOW);
  delay(1200);
  stopAll();
  delay(600);

  Serial.println("LEFT REVERSE");
  digitalWrite(IN1, LOW);
  digitalWrite(IN2, HIGH);
  delay(1200);
  stopAll();
  delay(600);

  Serial.println("RIGHT FORWARD");
  digitalWrite(IN3, HIGH);
  digitalWrite(IN4, LOW);
  delay(1200);
  stopAll();
  delay(600);

  Serial.println("RIGHT REVERSE");
  digitalWrite(IN3, LOW);
  digitalWrite(IN4, HIGH);
  delay(1200);
  stopAll();
  delay(1500);
}
```

## What can damage the hardware

- Wheels on the desk for the first upload. The car drives off and rips the USB plug out. Air first.
- A reversed holder. Red only on `+12V`.
- No ground between Uno and bridge. Directions go random, and the usual next move is to add voltage “so it will move”.
- An `ENA` or `ENB` jumper removed and nothing wired in its place. The channel is off. Do not cure that with battery plus on the 5 V pin.
- A `D5` wire in the rear pin of the `ENA` jumper. That pin is 5 V. When the Uno pin is LOW it is a short. This lesson puts nothing there.
- `OUT1` shorted to `OUT2` by a stray strand. The heatsink burns in a few seconds. Switch the holder off.
- Holding a wheel still for a long run. One stalled TT motor draws about an amp, and two of them on a channel heat the bridge.

## Verify

- [ ] The four messages match the four wheels, looking from behind the car: the top of the tire moves toward the front.
- [ ] The wheels stop in the pauses.
- [ ] You can keep a finger on the heatsink.

## Next

[Lesson 03 — Shield](03-sensor-shield-v5.md)
