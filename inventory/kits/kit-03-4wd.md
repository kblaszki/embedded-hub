# Learning kit 03 — 4WD smart car chassis set

**Product:** [Smart robot car chassis kit 2WD/4WD for Arduino](https://pl.aliexpress.com/item/1005006682320516.html) (AliExpress) — SKU **4WD Kit**.

Lesson track: [lessons/kit-03-4wd/](../../lessons/kit-03-4wd/).

Confirmed against seller photo BOM (Sensor Shield V5, SG90, encoder discs, 4×AA holder, three IR line modules).

## Contents

| Qty | name | `parts.yaml` id |
|-----|------|-----------------|
| 1 | Arduino UNO board | `arduino-uno-r3` |
| 1 | Arduino Sensor Shield V5.0 | `sensor-shield-v5` |
| 1 | L298N dual H-bridge motor driver | `l298n-motor-driver` |
| 1 | Ultrasonic distance sensor module (HC-SR04 class) | `ultrasonic-hcsr04` |
| 1 | Micro servo 9 g (SG90 class) | `servo-sg90` |
| 3 | IR line tracking sensor module | `line-tracker-module` |
| 4 | Gear motor (TT class) | `gear-motor-tt` |
| 4 | Tire (plastic, TT motor) | `tire-tt` |
| 4 | Speed encoder disc (TT shaft) | `encoder-disc-tt` |
| 4 | Motor mounting bracket | `motor-mount-tt` |
| 2 | Acrylic chassis plate | `chassis-acrylic-4wd` |
| 1 | Arduino Uno mounting plate | `uno-mount-plate` |
| 1 | Sensor board mounting plate | `sensor-board-mount-4wd` |
| 1 | Mounting bracket set (ultrasonic / servo / misc) | `mounting-bracket-set-4wd` |
| 1 | Battery holder (4×AA) | `battery-holder-4aa` |
| 1 | USB cable | `usb-cable-uno` |
| 1 | Jumper wire bundle | `jumper-wires` |
| 1 | Standoffs, nuts, and screws (assorted) | `standoff-screw-kit` |
| 1 | 3D assembly drawing sheet | `assembly-drawings-4wd` |

## Typical wiring

- Left pair of TT motors in parallel → L298N channel A; right pair → channel B (swap polarity if a side runs backward).
- Battery pack → L298N `VMS`/`GND`; logic `5V` jumper or shield rail as needed; **common GND** with Uno.
- Sensor Shield V5 stacks on Uno; HC-SR04, servo, and line sensors use G–V–S headers.
- Differential steering (no Ackermann linkage): turn by driving left/right channels at different speeds or directions.
