# Lesson 09 — The finished robot

**Source:** [4WD Kit (AliExpress)](https://pl.aliexpress.com/item/1005006682320516.html) · **Also in:** [Polski](../pl/09-upgrades-and-expansions.md)

## Goal

Close the build. One wiring diagram, from lesson 08, and two sketches to upload: avoid, or follow the line. This lesson adds no wires. It says what to check before every power-up, and what not to connect later.

## Success criteria

- [ ] The pre-start list is ticked on the real robot, not from memory.
- [ ] The lesson 07 sketch avoids a box.
- [ ] The lesson 08 sketch holds the tape.
- [ ] You can say why the holder does not go to `VIN`, to the `5V` pin, or to the blue terminal.

## Parts

The robot after lesson 08. On the wiring: `arduino-uno-r3`, `sensor-shield-v5`, `l298n-motor-driver`, `gear-motor-tt`, `battery-holder-4aa`, `servo-sg90`, `ultrasonic-hcsr04`, `line-tracker-module`.

## Basic information

The finished kit robot runs on USB (logic) and four AA cells (wheels). The head and the three line sensors can stay plugged in together. The avoid sketch does not read the line sensors. The line sketch does not move the servo. You do not upload both at once: you upload one file.

`encoder-disc-tt` stays in the bag. Without `optical-break` the discs measure nothing.

## Technical specification

| Stays | State |
| --- | --- |
| `5V_EN` | on, bridge `+5V` pin empty |
| `ENA` / `ENB` | jumpers off, wires on `D5` and `D6` |
| `SEL` and the blue terminal | terminal empty, `V` takes 5 V from the Uno |
| holder | only the bridge `+12V` and `GND` |

## Construction and pinout

![The wiring you no longer move](../images/08-line-robot-wiring.svg)

You can screw the upper deck down now if the USB socket, the holder switch, and the horn are still reachable without taking the wheels off.

## How it works, step by step

Before every power-up, including “just for a second”:

1. Wheels in the air if the sketch is new or you just moved a wire.
2. Holder red on `+12V`. Black on `GND`. A separate ground wire to a shield `G`.
3. Bridge `+5V` pin empty, `5V_EN` on.
4. Blue terminal empty.
5. `D5` and `D6` on the pin in line with `IN`, not on the rear jumper pin.
6. USB, upload, the monitor if the sketch uses it, and only then the holder.
7. A hand on the switch for the first metre.

Then upload either [lesson 07](07-obstacle-avoidance.md) or [lesson 08](08-line-following.md). The trim from lesson 04 stays in both.

## Wiring

There are no new connections. If something fell off, go back to the lesson 08 drawing, not to a “similar” wire in `V`.

## Sample code

There is no third sketch. The two you already have are the robot’s program. Before the line upload, set `onLine` the way lesson 08 ended. Before the avoid upload, set `STOP_CM` the way it stood at the box.

## What can damage the hardware

This course does not do the following. Each one kills a board when it is done “while you are there”:

- The 6 V holder on `VIN`. The Uno regulator wants about 7 V. At 6 V the 5 V rail sags and the board resets in a loop. On the `5V` pin those 6 V skip the regulator and kill the chip.
- `battery-snap-9v` on the blue terminal or on the `5V` pin. Nine volts on the 5 V rail ends the Uno and the HC-SR04. If you ever leave USB behind, 9 V goes only to the barrel jack or to `VIN`, the wheels stay on the holder, and the grounds are tied. A small 9 V battery sags when the servo moves anyway. That is not an invitation to raise its voltage.
- A `buck-mp1584` set by eye and plugged into 5 V. Meter on the output first, target 5.0 V, **before** a lead touches the Uno. Then remove `5V_EN`, and only then feed the bridge `+5V` pin. The other order, or 12 V from the converter on the 5 V pin, kills everything on that rail.
- `VMS` above about 12 V with `5V_EN` still on. The regulator on the bridge gets too much. The jumper comes off before you raise the motor voltage.
- `ECHO` straight into an ESP32 pin. That is 5 V into 3.3 V logic. The [HC-SR04 note](../../../inventory/notes/en/ultrasonic-hcsr04.md) has the divider. This robot stays on the Uno.
- Cells in the holder while you solder or refit the horn. One shorted lead heats the cells.

## Verify

- [ ] The seven points above match the robot in front of you.
- [ ] One box, sketch 07, a turn instead of a hit.
- [ ] A metre of tape, sketch 08, the center stays over the tape.
- [ ] After a run you can touch the heatsink, and the bridge `+5V` pin still has no wire.

## Next

The kit robot is built. The measurement this course does not add is an `encoder-disc-tt` plus an `optical-break` from another shelf. Until that sensor is there, the disc stays in the bag.
