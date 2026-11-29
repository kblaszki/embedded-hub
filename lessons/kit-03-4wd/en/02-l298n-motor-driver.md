# Lesson 02 — TT Motors & L298N Dual H-Bridge Motor Driver

**Source:** [4WD Kit (AliExpress)](https://pl.aliexpress.com/item/1005006682320516.html) · **Also available in:** [Polski](../pl/02-l298n-motor-driver.md)

## Goal

Understand how brushed DC TT gear motors and an H-bridge work electrically, wire both left and right motor pairs plus the 4×AA battery pack to the L298N, and verify independent forward/reverse spinning of each side from Arduino Uno — **with all four wheels propped off the desk**.

## Success criteria

- [ ] You can explain how an H-bridge reverses motor direction by flipping polarity with four internal switches.
- [ ] You know the exact L298N truth table (`ENA/ENB`, `IN1–IN4`: Forward, Reverse, Coast, Active Brake).
- [ ] You understand the `5V_EN` jumper rule, the ~2 V internal Darlington drop, and why common `GND` is mandatory.
- [ ] Both left wheels spin together forward and backward, then both right wheels spin together forward and backward, cleanly controlled by the Uno.

## Parts

| Qty | Part | `parts.yaml` id | Notes |
|-----|------|-----------------|-------|
| 1 | Assembled lower chassis (4× TT motors + tires) | `chassis-acrylic-4wd`, `gear-motor-tt`, `tire-tt` | From Lesson 01 |
| 1 | L298N dual H-bridge driver | `l298n-motor-driver` | Dual channel (A = Left, B = Right) |
| 1 | Battery holder 4×AA + 4× fresh alkaline AA cells | `battery-holder-4aa` | ~6.0 V motor supply |
| 1 | Arduino Uno R3 | `arduino-uno-r3` | Powered via USB during this bench test |
| 1 | USB cable | `usb-cable-uno` | Power + Serial Monitor |
| 5+ | Female-to-male jumper wires | `jumper-wires` | `IN1–IN4` + common `GND` |

## Prerequisites

- [Lesson 00 — Kit overview & power architecture](00-kit-overview-and-power.md)
- [Lesson 01 — Chassis mechanical assembly](01-chassis-assembly.md)

## How the components work

### 1. Yellow TT Gear Motor (`gear-motor-tt`)
Inside the yellow plastic box is a tiny **130-size brushed DC motor** (spinning at ~9,000–12,000 RPM) coupled to a **~1:48 plastic reduction gearbox** that trades speed for torque (~150–200 RPM at the tire).
- **Inputs:** 2 wires (DC voltage, 3–6 V). **No built-in electronics!** Swapping `+` and `−` reverses rotation.
- **Current behavior:**
  - Spinning in air (no load): ~150–250 mA per motor.
  - Driving on floor: ~300–500 mA per motor.
  - **Stalled (blocked wheel or sudden start):** ~0.8–1.5 A **per motor**!
- **Parallel pairing:** Wiring Front-Left + Rear-Left in parallel to `OUT1`/`OUT2` gives both motors the same voltage, while their currents **add up** (`I_total = I_front + I_rear`). Keep runs brief if stalled so you stay inside L298N's ~2 A per channel rating.

### 2. L298N Dual H-Bridge (`l298n-motor-driver`)
The L298N contains **two independent H-bridge circuits** (Channel A = `OUT1/OUT2`, Channel B = `OUT3/OUT4`) plus eight flyback protection diodes and an onboard 78M05 5 V regulator.

![L298N Dual H-Bridge Pinout, Wiring & Truth Table](../images/02-l298n-hbridge-wiring.svg)

#### Why is it called an H-bridge?
Four transistor switches (`S1–S4`) are arranged like the letter **H**, with the motor across the center bar:
- Close **`S1 + S4`** → current flows Left → Right → motor spins **Forward**.
- Close **`S3 + S2`** → current flows Right → Left → motor spins **Reverse**.
- Open all switches (`ENA = LOW`) → motor **coasts** freely.
- Close both bottom (`S2 + S4`) or both top (`S1 + S3`) switches (`IN1 == IN2` while `ENA = HIGH`) → motor terminals short together → **fast electromagnetic brake**!
- Internal logic guarantees `S1` and `S2` (same side) can never close together (which would short-circuit the battery).

#### Complete Channel Truth Table (same logic for Channel B: `ENB`, `IN3`, `IN4`)

| `ENA` | `IN1` | `IN2` | Motor behavior | Use case |
|-------|-------|-------|----------------|----------|
| `LOW` (0) | `X` | `X` | **Coast (freewheel)** | Gentle stop, zero holding current |
| `HIGH` (1) | `HIGH` | `LOW` | **Forward (100% speed)** | Full-speed forward (Lesson 02–03) |
| `PWM` (0–255) | `HIGH` | `LOW` | **Forward (variable speed)** | Smooth cruising & turns (Lesson 04+) |
| `HIGH` (1) | `LOW` | `HIGH` | **Reverse (100% speed)** | Full-speed reverse |
| `PWM` (0–255) | `LOW` | `HIGH` | **Reverse (variable speed)** | Controlled backing up |
| `HIGH` (1) | `LOW` | `LOW` | **Fast Active Brake** | Crisp stop before obstacle / turn |
| `HIGH` (1) | `HIGH` | `HIGH` | **Fast Active Brake** | Same as `LOW`/`LOW` |

#### Inputs, Outputs & Jumpers on the L298N Board

| Pin / Jumper | Type | Electrical spec & rules |
|--------------|------|-------------------------|
| `VMS` (often labeled `+12V`) | Power Input | Motor battery `+` (5–35 V; 4×AA ≈ 6 V, ideal 7.4–12 V). **Drops ~2 V before reaching `OUT1–4`!** |
| `GND` | Ground | Battery `−` **AND** Arduino Uno `GND` (mandatory!). |
| `+5V` | Power Out/In | With `5V_EN` jumper **ON**: outputs 5 V from onboard 78M05 (only stable if `VMS ≥ 7 V`!). With `5V_EN` **OFF** (required if `VMS > 12 V`): must receive external 5 V logic power here. |
| `5V_EN` jumper | Config | **Leave ON** for 4×AA / 2S / 9 V / 12 V. **Remove immediately** if `VMS > 12 V` or you will burn the 78M05! |
| `ENA` / `ENB` | Logic / PWM Input | **Leave jumpers ON** for Lesson 02–03 (pins tied to 5 V = 100% speed). Remove jumpers in Lesson 04 to connect `D5` / `D6` for PWM speed control. |
| `IN1`, `IN2`, `IN3`, `IN4` | Logic Inputs (5 V) | High-impedance inputs (<1 mA draw from Uno pins!). |
| `OUT1`, `OUT2` | Motor Power Out | Left TT motor pair in parallel. |
| `OUT3`, `OUT4` | Motor Power Out | Right TT motor pair in parallel. |

## Signal & power flow

```mermaid
flowchart LR
  BAT["4xAA Pack (~6 V)<br/>battery-holder-4aa"] -->|"Red (+) -> VMS"| L298["L298N Driver<br/>5V_EN=ON, ENA/ENB jumpers ON"]
  BAT -->|"Black (-) -> GND"| L298
  UNO["Arduino Uno R3<br/>(USB 5 V)"] -->|"D4->IN1, D7->IN2"| L298
  UNO -->|"D8->IN3, D12->IN4"| L298
  UNO <-->|"Common GND"| L298
  L298 -->|"OUT1/OUT2 (~4 V)"| ML["Left Pair (FL // RL)"]
  L298 -->|"OUT3/OUT4 (~4 V)"| MR["Right Pair (FR // RR)"]
```

## Wiring (Conflict-free master pin map)

> **Important:** Power OFF (USB unplugged, battery switch OFF) while wiring!

| L298N terminal / pin | Connect to | Notes |
|----------------------|------------|-------|
| `OUT1` | Front-Left red + Rear-Left red | Twist cleanly before tightening screw terminal |
| `OUT2` | Front-Left black + Rear-Left black | Swap `OUT1`/`OUT2` later if Left side spins backward |
| `OUT3` | Front-Right red + Rear-Right red | Twist cleanly before tightening |
| `OUT4` | Front-Right black + Rear-Right black | Swap `OUT3`/`OUT4` later if Right side spins backward |
| `VMS` (`+12V`) | 4×AA Battery Red (`+`) | Never reverse polarity! |
| `GND` | 4×AA Battery Black (`−`) **AND** Uno `GND` | Two wires under one screw terminal (or split via jumper) |
| `+5V` | **Leave disconnected** | Uno is powered by USB for this lesson |
| `5V_EN` jumper | **Installed (ON)** | Powers L298N internal logic |
| `ENA` / `ENB` jumpers | **Installed (ON)** | Full speed for now; removed in Lesson 04 |
| `IN1` | Uno **`D4`** | Left direction A |
| `IN2` | Uno **`D7`** | Left direction B |
| `IN3` | Uno **`D8`** | Right direction A |
| `IN4` | Uno **`D12`** | Right direction B |

## Electrical schematic

![Electrical schematic — Lesson 02 — TT Motors & L298N Dual H-Bridge Motor Driver](../images/schematics/02-l298n-schematic.png)

## Bench test sketch (wheels OFF the ground!)

Prop the car on a small box or roll of tape so **all four tires spin freely in the air**. Upload via USB, open **Serial Monitor at 9600 baud**, and then turn on the 4×AA battery pack.

```cpp
// Lesson 02 - L298N motor channel & direction bench test
// Conflict-free pin map (ENA/ENB jumpers stay installed for this lesson)
const int IN1 = 4;   // Left channel A
const int IN2 = 7;
const int IN3 = 8;   // Right channel B
const int IN4 = 12;

void stopAll() {
  digitalWrite(IN1, LOW);
  digitalWrite(IN2, LOW);
  digitalWrite(IN3, LOW);
  digitalWrite(IN4, LOW);
}

void leftForward()  { digitalWrite(IN1, HIGH); digitalWrite(IN2, LOW);  }
void leftReverse()  { digitalWrite(IN1, LOW);  digitalWrite(IN2, HIGH); }
void rightForward() { digitalWrite(IN3, HIGH); digitalWrite(IN4, LOW);  }
void rightReverse() { digitalWrite(IN3, LOW);  digitalWrite(IN4, HIGH); }

void setup() {
  Serial.begin(9600);
  pinMode(IN1, OUTPUT);
  pinMode(IN2, OUTPUT);
  pinMode(IN3, OUTPUT);
  pinMode(IN4, OUTPUT);
  stopAll();
  Serial.println("L298N bench test starting in 2 s (keep wheels off desk)...");
  delay(2000);
}

void loop() {
  Serial.println("1. LEFT FORWARD");
  leftForward();
  delay(1500);
  stopAll();
  delay(800);

  Serial.println("2. LEFT REVERSE");
  leftReverse();
  delay(1500);
  stopAll();
  delay(800);

  Serial.println("3. RIGHT FORWARD");
  rightForward();
  delay(1500);
  stopAll();
  delay(800);

  Serial.println("4. RIGHT REVERSE");
  rightReverse();
  delay(1500);
  stopAll();
  delay(2000);
}
```

## Fixing spin direction right now (do not skip!)

Watch the Serial Monitor while observing the wheels from above (nose pointing away from you):
- **If Front-Left and Rear-Left spin in OPPOSITE directions:** one motor's two wires are swapped! Power off and swap the red/black wires of ONLY the motor spinning the wrong way.
- **If BOTH Left wheels spin backward during `"1. LEFT FORWARD"`:** power off and swap the whole `OUT1` and `OUT2` bundles at the L298N screw terminal.
- Repeat the exact same check for the Right side (`OUT3`/`OUT4`).
- Once fixed here, **every sketch in Lessons 04–09 will automatically drive in the right direction!**

## What to watch out for (common mistakes)

- **Red LED on L298N is OFF:** batteries inserted backwards, dead AA cells, switch OFF, or loose wire in `VMS`/`GND`.
- **Red LED on L298N is ON, Serial prints messages, but motors never spin:**
  1. Missing common `GND` wire between L298N and Arduino Uno!
  2. `ENA` / `ENB` jumpers accidentally removed (floating enable pins disable outputs!).
- **Heatsink gets burning hot within seconds:** stop immediately! Check for a bare copper strand shorting `OUT1` to `OUT2` or `VMS` to `GND`. Warm after a minute of driving is normal; scorching hot is a short circuit.
- **Car runs off the desk and rips out the USB cable:** always prop the chassis up on a stand during bench tests!

## Verify

- [ ] `"1. LEFT FORWARD"` spins **both** left wheels forward (top of tire moves toward the nose).
- [ ] `"2. LEFT REVERSE"` spins **both** left wheels backward.
- [ ] `"3. RIGHT FORWARD"` spins **both** right wheels forward.
- [ ] `"4. RIGHT REVERSE"` spins **both** right wheels backward.
- [ ] During pauses, all four wheels stop briskly and the L298N heatsink stays cool/mildly warm.

## Next

[Lesson 03 — Arduino Sensor Shield V5.0](03-sensor-shield-v5.md)
