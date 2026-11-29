# Lesson 00 — Kit Overview, Component Anatomy & Power Architecture

**Source:** [4WD Kit (AliExpress)](https://pl.aliexpress.com/item/1005006682320516.html) · **Also available in:** [Polski](../pl/00-kit-overview-and-power.md)

## Goal

Identify every physical and electronic part in Kit 03, understand its inputs, outputs, voltage/current limits, and master the power architecture **before** connecting a single wire so you never damage your Arduino or fight mystery resets.

## Success criteria

- [ ] You can group every item in the box into **Controller**, **Power**, **Actuators**, **Sensors**, and **Mechanics**.
- [ ] You know why Arduino Uno GPIO pins cannot drive motors directly (20 mA safe limit vs 1–6 A motor surge).
- [ ] You can explain the ~2 V L298N voltage drop, why 4×AA (~6 V) is marginal for the L298N onboard 5 V regulator, and how to power the car safely on the bench (USB) vs on the floor.
- [ ] You know the Sensor Shield V5 `SEL` jumper rule and the **Common Ground (GND)** rule.

## Parts in Kit 03

| Qty | Part | `parts.yaml` id | Category | Operating voltage | Typical current |
|-----|------|-----------------|----------|-------------------|-----------------|
| 1 | Arduino Uno R3 | `arduino-uno-r3` | Controller | 5 V logic (`7–12 V` on `VIN`/barrel) | ~45 mA idle |
| 1 | Arduino Sensor Shield V5.0 | `sensor-shield-v5` | Interconnect | 5 V rail (`G–V–S` headers) | Passive (<5 mA LED) |
| 1 | L298N dual H-bridge driver | `l298n-motor-driver` | Power driver | `VMS` 5–35 V (best 7–12 V), 5 V logic | Up to 2 A/ch peak |
| 4 | TT gear motor (3–6 V) | `gear-motor-tt` | Actuator | 3–6 V DC | ~180 mA free / ~1.0–1.5 A stall **each** |
| 1 | Micro servo 9 g (SG90) | `servo-sg90` | Actuator | 4.8–6.0 V DC (5 V nominal) | ~100 mA move / **500–750 mA spike** |
| 1 | Ultrasonic sensor HC-SR04 | `ultrasonic-hcsr04` | Sensor | 5.0 V DC strictly | ~15 mA |
| 3 | IR line tracking module | `line-tracker-module` | Sensor | 3.3–5.0 V DC (5 V on Uno) | ~20 mA each (~60 mA total) |
| 1 | Battery holder 4×AA | `battery-holder-4aa` | Power | ~6.0 V (alkaline) / ~4.8 V (NiMH) | Depends on cells (1–3 A) |
| 1 | USB cable | `usb-cable-uno` | Power / Data | 5.0 V USB | 500 mA PC port limit |
| 4 | Plastic tires (~65 mm) | `tire-tt` | Mechanics | — | — |
| 4 | Slotted speed encoder discs | `encoder-disc-tt` | Mechanics | Passive (needs optical sensor later) | — |
| 4 | TT motor mounting brackets | `motor-mount-tt` | Mechanics | — | — |
| 2 | Acrylic chassis plates | `chassis-acrylic-4wd` | Mechanics | — | — |
| 1 | Uno + sensor plates & brackets | `uno-mount-plate`, `sensor-board-mount-4wd`, `mounting-bracket-set-4wd` | Mechanics | — | — |
| 1 | Standoffs, screws, jumpers, drawing | `standoff-screw-kit`, `jumper-wires`, `assembly-drawings-4wd` | Hardware | — | — |

## Prerequisites

None — start here before touching a screwdriver or jumper wire.

## How every subsystem fits together

![Assembled 4WD Smart Robot Car](../images/kit-03-4wd-assembled.jpg)

A robot car is a closed loop of **Sense → Think → Act**, powered by two distinct electrical domains (low-current 5 V **Logic** and high-current **Motor Power**):

```mermaid
flowchart LR
  subgraph Power["Power Domains (Shared GND!)"]
    BAT["4xAA Pack (~6 V)<br/>battery-holder-4aa"]
    USB["USB 5 V or 9 V VIN<br/>Logic Supply"]
  end

  subgraph Sense["Inputs (Sensors)"]
    US["HC-SR04<br/>ECHO (D11)"]
    IR["3x IR Line<br/>DO (A0, A1, A2)"]
  end

  subgraph Think["Controller"]
    UNO["Arduino Uno R3 +<br/>Sensor Shield V5"]
  end

  subgraph Act["Outputs (Actuators)"]
    L298["L298N H-Bridge<br/>ENA/ENB + IN1..IN4"]
    MOT["4x TT Motors<br/>Left // Right"]
    SRV["SG90 Servo<br/>Pan Head (D9)"]
  end

  US --> UNO
  IR --> UNO
  UNO -->|"TRIG (D10)"| US
  UNO -->|"D4,D5,D6,D7,D8,D12"| L298
  UNO -->|"50 Hz PWM (D9)"| SRV
  BAT -->|"VMS / GND"| L298
  L298 -->|"OUT1-4"| MOT
  USB -->|"5 V Logic"| UNO
```

## Component I/O & electrical cheat sheet

### 1. Arduino Uno R3 (`arduino-uno-r3`) — The Brain
- **MCU:** ATmega328P running at 16 MHz, **5 V logic** (`LOW` ≈ 0 V, `HIGH` ≈ 5 V).
- **Digital I/O (`D0`–`D13`):** Each pin can be `INPUT`, `INPUT_PULLUP`, or `OUTPUT`.
  - **Safe current limit:** **20 mA per pin** (40 mA absolute maximum before permanent silicon damage!), **200 mA total** across all pins combined.
  - **Hardware PWM (`analogWrite`):** Pins `D3, D5, D6, D9, D10, D11`. Note that `Servo.h` uses Timer1, which **disables PWM on `D9` and `D10`**.
  - **Hardware Interrupts:** `D2` (`INT0`) and `D3` (`INT1`) — kept free in this course for encoders or IR remote!
- **Analog Inputs (`A0`–`A5`):** 10-bit ADC (`0`–`1023` for `0`–`5 V`). They also work as normal digital pins! `A4` (`SDA`) and `A5` (`SCL`) are the **I2C bus** — kept free for LCD/IMU upgrades.
- **Power pins:**
  - **USB port:** Regulated 5 V (up to ~500 mA protected by a polyfuse).
  - **Barrel jack / `VIN`:** Feeds an onboard linear 5 V regulator (AMS1117). Requires **7–12 V** input (below 7 V, the 5 V rail drops out!).
  - **`5V` pin:** Regulated 5 V output (or dangerous direct input — bypasses reverse-polarity protection!). Never feed >5.5 V here.

### 2. Why you NEVER connect motors directly to Arduino pins
A single `gear-motor-tt` draws ~180 mA spinning freely in the air and **800–1500 mA when stalled** (starting from standstill or pushing against a wall). Four motors starting together briefly pull **3–5 A** — over **100×** what an Uno pin can supply! Plus, spinning motor coils generate high-voltage **inductive flyback spikes** when switched off. The **L298N** acts as a heavy-duty power amplifier with built-in flyback protection diodes.

### 3. Inputs vs Outputs across the whole kit

| Component | Inputs to component | Outputs from component | Direction wrt Uno |
|-----------|---------------------|------------------------|-------------------|
| `l298n-motor-driver` | Power (`VMS`, `GND`), Logic (`ENA`, `ENB`, `IN1–IN4`) | High-current switched DC (`OUT1–OUT4`), optional `+5V` | **Uno → L298N** (Output) |
| `gear-motor-tt` | 2-wire DC voltage (polarity = spin direction) | Rotational torque on dual flat shaft | **L298N → Motor** |
| `servo-sg90` | 5 V power + 50 Hz PWM signal (1.0–2.0 ms pulse) | Controlled shaft angle (~0°–180°) | **Uno → Servo** (Output) |
| `ultrasonic-hcsr04` | 5 V power + 10 µs `TRIG` pulse | `ECHO` pulse HIGH proportional to distance | **Bidirectional** (Out + In) |
| `line-tracker-module` | 5 V power + reflected IR light from floor | Digital `DO` (HIGH/LOW vs trim-pot threshold) | **Sensor → Uno** (Input) |
| `sensor-shield-v5` | Uno headers + optional 5 V screw terminal | Organized 3-pin `G–V–S` headers + bus blocks | **Passive bridge** |

## Power architecture — the #1 source of beginner headaches

Study this diagram carefully — understanding it solves 90% of all robot car failures:

![Kit 03 Power Architecture & Voltage-Drop Map](../images/00-power-architecture.svg)

### Trap #1: The L298N ~2 V voltage drop + 4×AA reality
- The L298N uses older bipolar Darlington transistors, which waste **~1.8–2.5 V as heat** inside the chip.
- With **4× fresh AA alkaline cells (~6.0 V)** on `VMS`, the TT motors receive `6.0 V − 2.0 V ≈ 4.0 V`. That works fine for indoor testing with fresh alkaline batteries, **but**:
  - **4× rechargeable NiMH AA cells** are only `4 × 1.2 V = 4.8 V` nominal → motors only see `~2.8 V` and may barely move on carpet!
  - As alkaline cells drain toward 5.0 V, the car gets noticeably sluggish.

### Trap #2: Why L298N's onboard `+5V` output is unreliable on 4×AA
- The L298N board has a linear 78M05 5 V regulator (enabled when the `5V_EN` jumper is installed).
- A 78M05 needs **at least 7.0 V on `VMS`** to output a clean 5.0 V (`~2 V` dropout).
- When `VMS` is only 6.0 V (from 4×AA), the L298N `+5V` pin drops to **~4.2–4.6 V**, and the moment all 4 motors start, battery voltage sags further → **Arduino Uno resets mid-drive (brown-out)!**

### Trap #3: How to power the Uno safely (Bench vs Floor)

| Scenario | Motor power (`L298N VMS`) | Arduino Uno + Sensors power | Safety verdict |
|----------|---------------------------|-----------------------------|----------------|
| **Bench testing (Lessons 02–06)** | `battery-holder-4aa` (~6 V fresh alkaline) | **USB cable** (`usb-cable-uno`) from PC | **Best for development!** Serial Monitor works, Uno never resets when motors stall. |
| **Floor testing (Kit-01 + Kit-03 parts)** | `battery-holder-4aa` (~6 V) | **9 V battery** via `battery-snap-9v` into Uno DC barrel jack / `VIN` | **Clean & safe!** Completely isolates Uno logic from motor voltage sag. |
| **Single-pack upgrade (Lesson 09)** | **2S Li-ion (7.4–8.4 V)** or **6×AA (9 V)** | `buck-mp1584` (from Kit 02) tuned to **5.00 V** → Sensor Shield blue terminal (`SEL` OFF for servos, or Uno `5V`) | **Pro-grade!** Higher motor torque, rock-solid 5.0 V, zero brown-outs. |
| **Trying to run Uno off L298N `+5V` on 4×AA** | `battery-holder-4aa` (~6 V) | L298N `+5V` → Uno `5V` | **Unreliable** — expect random resets whenever motors or SG90 surge. |

> **NEVER feed >5.5 V into the Sensor Shield V5 blue screw terminal while the `SEL` jumper is installed!** That terminal connects directly to the Uno `5V` rail when `SEL` is ON, bypassing the Uno voltage regulator and risking instant damage to the ATmega328P and HC-SR04.

### Trap #4: Mandatory Common Ground (GND)
Electricity only flows in a closed loop. A `HIGH` signal on `D4` means "+5 V **relative to Uno GND**." If the L298N does not share a direct wire between its `GND` terminal and the Uno/Shield `G` pin, the L298N cannot tell whether `IN1` is `HIGH` or `LOW`. Always connect **Battery `−` ↔ L298N `GND` ↔ Uno/Shield `GND`**.

## Electrical schematic

![Electrical schematic — Lesson 00 — Kit Overview, Component Anatomy & Power Architecture](../images/schematics/00-power-schematic.png)

## Pre-build safety checklist

- [ ] **Check every jumper before powering on:** L298N `5V_EN` ON (only while `VMS ≤ 12 V`), Sensor Shield `SEL` ON (and blue terminal empty!).
- [ ] **Never hot-wire with power connected:** unplug USB and remove one AA battery (or flip the battery switch OFF) before changing wires.
- [ ] **Protect against short circuits on the desk:** acrylic is an insulator, but loose M3 screws or metal desk surfaces underneath the Uno or L298N can short power pins instantly.
- [ ] **Use a multimeter if you have one:** measure battery pack voltage (~6.0 V fresh alkaline) and double-check red (`+`) vs black (`−`) polarity before tightening screw terminals.

## Next

[Lesson 01 — Chassis mechanical assembly](01-chassis-assembly.md)
