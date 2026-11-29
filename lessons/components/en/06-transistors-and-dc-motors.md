# Lesson 06 — NPN/PNP Transistors (S8050/S8550), DC Motor 130 & Small Fan

| Field | Value |
|-------|-------|
| **Stage** | Outputs |
| **Status** | Ready |
| **Parts focus** | `transistor-s8050`, `transistor-s8550`, `resistor-1k`, `dc-motor-130`, `fan-dc-small` |

## Component visual preview

| <img src="../../../inventory/images/transistor-s8050.jpg" width="110" alt="transistor-s8050" /> | <img src="../../../inventory/images/transistor-s8550.jpg" width="110" alt="transistor-s8550" /> | <img src="../../../inventory/images/resistor-1k.jpg" width="110" alt="resistor-1k" /> | <img src="../../../inventory/images/dc-motor-130.jpg" width="110" alt="dc-motor-130" /> | <img src="../../../inventory/images/fan-dc-small.jpg" width="110" alt="fan-dc-small" /> |
|:---:|:---:|:---:|:---:|:---:|
| `transistor-s8050` | `transistor-s8550` | `resistor-1k` | `dc-motor-130` | `fan-dc-small` |

## Goal

Understand how a bipolar junction transistor (BJT) amplifies a tiny ~4 mA Arduino GPIO signal to switch a 200–600 mA brushed DC motor or fan safely, compare NPN (`transistor-s8050`) vs PNP (`transistor-s8550`), and build a PWM fan speed controller with Arduino Uno.

## Success criteria

- [ ] You can explain why an Uno pin (20 mA safe) needs a transistor stage to drive `dc-motor-130` or `fan-dc-small`.
- [ ] You can identify Emitter (`E`), Base (`B`), and Collector (`C`) on a TO-92 package and calculate why `resistor-1k` protects the Base.
- [ ] You can ramp `fan-dc-small` or `dc-motor-130` smoothly via PWM on `D5` using `transistor-s8050` as a low-side switch.

## Parts

| Preview | Qty | Name | `parts.yaml` id |
|---------|-------|--------|-------------------|
| <img src="../../../inventory/images/arduino-uno-r3.jpg" width="48" alt="arduino-uno-r3" /> | 1 | Arduino Uno R3 | `arduino-uno-r3` |
| <img src="../../../inventory/images/breadboard.jpg" width="48" alt="breadboard" /> <img src="../../../inventory/images/breadboard-power.jpg" width="48" alt="breadboard-power" /> | 1 | Breadboard + external 5 V supply | `breadboard`, `breadboard-power` |
| <img src="../../../inventory/images/transistor-s8050.jpg" width="48" alt="transistor-s8050" /> | 1 | NPN transistor (S8050) | `transistor-s8050` |
| <img src="../../../inventory/images/resistor-1k.jpg" width="48" alt="resistor-1k" /> | 1 | 1 kΩ base resistor | `resistor-1k` |
| <img src="../../../inventory/images/dc-motor-130.jpg" width="48" alt="dc-motor-130" /> <img src="../../../inventory/images/fan-dc-small.jpg" width="48" alt="fan-dc-small" /> | 1 | DC motor 130 or small DC fan | `dc-motor-130` or `fan-dc-small` |
| <img src="../../../inventory/images/transistor-s8550.jpg" width="48" alt="transistor-s8550" /> | 1 | (Reference) PNP transistor (S8550) | `transistor-s8550` |
| <img src="../../../inventory/images/potentiometer.jpg" width="48" alt="potentiometer" /> | 1 | (Optional) Potentiometer for speed | `potentiometer` |
| <img src="../../../inventory/images/jumper-wires.jpg" width="48" alt="jumper-wires" /> | several | Jumper wires | `jumper-wires` |

## Prerequisites

- [04 — Power boards & MP1584 buck](04-power-boards-and-buck.md)
- [05 — Potentiometer analog input](05-potentiometer-analog-input.md)

## Concepts

### 1. NPN (`transistor-s8050`) vs PNP (`transistor-s8550`)
Both are TO-92 bipolar transistors rated up to ~500–700 mA collector current (perfect for small 5 V fans and 130 motors under light load):
- **S8050 (NPN — low-side switch, easiest with Arduino):**
  - Emitter (`E`) → `GND`; Load goes between **`+5V`** and Collector (`C`).
  - Applying **`HIGH` (5 V)** through `1 kΩ` to Base (`B`) pushes ~4.3 mA into the base (`(5.0 − 0.7) / 1000`), turning the Collector–Emitter path **ON** so up to ~500 mA flows through the motor!
  - Applying **`LOW` (0 V)** turns the motor **OFF**.
- **S8550 (PNP — complementary high-side switch):**
  - Emitter (`E`) → **`+5V`**; Load goes between Collector (`C`) and `GND`.
  - Turns **ON** when Base is pulled **`LOW`** (0 V through `1 kΩ`) and **OFF** when Base is at `+5V`. (Note: only use PNP high-side when supply voltage matches MCU logic voltage, i.e. 5 V on Uno!).
- **Pinout check (facing flat face of TO-92, legs pointing down):** standard S8050 / S8550 is **`E – B – C`** from left to right (always verify your exact batch if it gets hot immediately!).

### 2. Brushed DC motor (`dc-motor-130`) & fan (`fan-dc-small`)
- **Inputs:** 2 wires (`3–6 V DC`). One-direction speed control needs just 1 transistor; reversing direction requires an H-bridge (see [Lesson 29](29-l298n-tt-motors-and-shield.md)).
- **Inductive kickback:** spinning motor coils generate reverse voltage spikes when switched off — if you have a small rectifier diode (e.g. 1N4007, not in `parts.yaml`), place it in reverse across the motor terminals (cathode band to `+5V`) to protect the transistor!

## Wiring

![S8050 NPN Low-Side Switch Driving DC Motor 130 / Small Fan](../images/wiring/06-transistors-and-dc-motors.jpg)

| Node | Connect to | Notes |
|------|------------|-------|
| Uno `D5` (`~PWM`) | `1 kΩ` (`resistor-1k`) → `S8050` **Base (B)** | Limits base current to ~4.3 mA |
| `S8050` **Emitter (E)** | Breadboard `GND` **and** Uno `GND` | Common ground mandatory |
| `S8050` **Collector (C)** | Motor / Fan `−` wire | Switched ground path |
| External `5V` (`breadboard-power`) | Motor / Fan `+` wire | Avoids USB reset on motor startup |
| (Optional) `potentiometer` wiper | Uno `A0` (`5V` and `GND` on outer pins) | Manual fan speed knob |

## Electrical schematic

![Electrical schematic — Lesson 06 — NPN/PNP Transistors (S8050/S8550), DC Motor 130 & Small Fan](../images/schematics/06-transistors-and-dc-motors.png)

## Minimal sketch (PWM ramp or potentiometer fan speed)

```cpp
// Lesson 06 - Control dc-motor-130 or fan-dc-small speed via S8050 NPN on D5
constexpr uint8_t MOTOR_PIN = 5; // Hardware PWM pin

void setup() {
  Serial.begin(9600);
  pinMode(MOTOR_PIN, OUTPUT);
  analogWrite(MOTOR_PIN, 0);
}

void loop() {
  // Ramp up smoothly from 100 (startup threshold) to 255
  Serial.println("Spinning up...");
  for (int pwm = 100; pwm <= 255; pwm += 5) {
    analogWrite(MOTOR_PIN, pwm);
    delay(60);
  }
  delay(1500);

  // Stop for 2 seconds
  Serial.println("Stopped.");
  analogWrite(MOTOR_PIN, 0);
  delay(2000);
}
```

## Common mistakes

- **Omitting `resistor-1k` on the Base:** shorts the Uno `D5` pin directly through the Base–Emitter diode (~0.7 V) to GND → can burn out both `D5` and the S8050!
- **Swapping Emitter and Collector (`E` ↔ `C`):** motor barely spins and transistor gets very hot. Flip the TO-92 180° and re-test.
- **Powering the motor from Uno `5V` on weak USB:** Uno resets every time the motor starts. Use `breadboard-power` (with common `GND`) for motors.

## Verify

1. Keep fingers clear of the `fan-dc-small` blades!
2. Motor ramps smoothly up to full speed, holds 1.5 s, and stops cleanly for 2 s.
3. Touch-check `transistor-s8050`: slightly warm is fine; scorching hot means wrong pinout or stalled motor.

## Next

1. [15 — 1-Channel relay switching](15-relay-1ch-switching.md) — switching isolated loads.
2. [29 — L298N H-bridge & TT motors](29-l298n-tt-motors-and-shield.md) — bidirectional motor control.

---

### Safety

Never stall `dc-motor-130` by hand while powered (stall current exceeds the S8050's ~700 mA rating!). Keep loose wires and hair away from spinning fan blades.

---

**Also available in:** [Polski](../pl/06-transistors-and-dc-motors.md)
