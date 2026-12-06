# Lesson 28 — Micro Servo (SG90) & Stepper Motor (28BYJ-48 + ULN2003)

| Field | Value |
|-------|-------|
| **Stage** | Motion |
| **Status** | Ready |
| **Parts focus** | `servo-sg90`, `stepper-28byj-48`, `uln2003-stepper-driver` |

## Component visual preview

| <img src="../../../inventory/images/servo-sg90.jpg" width="110" alt="servo-sg90" /> | <img src="../../../inventory/images/stepper-28byj-48.jpg" width="110" alt="stepper-28byj-48" /> | <img src="../../../inventory/images/uln2003-stepper-driver.jpg" width="110" alt="uln2003-stepper-driver" /> |
|:---:|:---:|:---:|
| `servo-sg90` | `stepper-28byj-48` | `uln2003-stepper-driver` |

## Goal

Understand the fundamental difference between a **closed-loop position servo** (`servo-sg90`, 0–180° via 50 Hz pulses) and an **open-loop geared stepper motor** (`stepper-28byj-48` + `uln2003-stepper-driver`, continuous 360° in exact `2048` steps/rev), avoid the two classic Uno traps (`Servo.h` disabling Timer1 PWM on `D9`/`D10` and the `4, 6, 5, 7` stepper pin order!), and run both actuators safely with external 5 V power on Arduino Uno.

## Success criteria

- [ ] You wire `servo-sg90` correctly (**Brown = GND, Red = +5 V, Orange = `D9`**) and never force the horn by hand or drive past mechanical hard stops (`20–160°` safe sweep).
- [ ] You know why `Stepper(2048, 4, 6, 5, 7)` swaps middle pins `IN2`/`IN3` so `28BYJ-48` spins smoothly instead of vibrating in place!
- [ ] You power motors from an **external 5 V supply with common `GND`** (e.g. `breadboard-power` or `buck-mp1584`) whenever loaded, preventing Uno USB brownouts.

## Parts

| Preview | Qty | Name | `parts.yaml` id |
|---------|-------|--------|-------------------|
| <img src="../../../inventory/images/arduino-uno-r3.jpg" width="48" alt="arduino-uno-r3" /> | 1 | Arduino Uno R3 | `arduino-uno-r3` |
| <img src="../../../inventory/images/servo-sg90.jpg" width="48" alt="servo-sg90" /> | 1 | Micro servo 9 g (`0–180°`) | `servo-sg90` |
| <img src="../../../inventory/images/stepper-28byj-48.jpg" width="48" alt="stepper-28byj-48" /> <img src="../../../inventory/images/uln2003-stepper-driver.jpg" width="48" alt="uln2003-stepper-driver" /> | 1 | 5 V geared stepper motor + ULN2003 driver board | `stepper-28byj-48`, `uln2003-stepper-driver` |
| <img src="../../../inventory/images/breadboard-power.jpg" width="48" alt="breadboard-power" /> <img src="../../../inventory/images/buck-mp1584.jpg" width="48" alt="buck-mp1584" /> | 1 | External 5 V supply *(recommended for motor torque & clean Uno power)* | `breadboard-power` or `buck-mp1584` + `battery-holder-4aa` |
| <img src="../../../inventory/images/breadboard.jpg" width="48" alt="breadboard" /> <img src="../../../inventory/images/jumper-wires.jpg" width="48" alt="jumper-wires" /> | 1 | Breadboard + jumper wires | `breadboard`, `jumper-wires` |

## Prerequisites

- [04 — Power boards & buck converters](04-power-boards-and-buck.md)
- [06 — Transistors & DC motors](06-transistors-and-dc-motors.md)

## Concepts

### 1. `servo-sg90` — Closed-Loop Angular Positioning (`0–180°`)
Inside the tiny blue box is a DC motor, plastic gearbox, position potentiometer, and feedback controller:
- **3 wires:** **Brown = `GND`**, **Red = `+5 V`** (peaks 400–600 mA when stalling!), **Orange = Signal (`D9`)**.
- **Control signal:** 50 Hz pulse (`20 ms` period) where pulse width `1.0 ms` ≈ `0°`, `1.5 ms` ≈ `90°`, `2.0 ms` ≈ `180°`. Handled cleanly by built-in `<Servo.h>` (`servo.write(angle)`).
- **Timer1 side-effect:** including `<Servo.h>` hijacks **Timer1** on Uno, disabling `analogWrite()` PWM on pins **`D9` and `D10`**!

### 2. `stepper-28byj-48` + `uln2003-stepper-driver` — Continuous Precision Rotation
A 5 V unipolar 4-coil stepper with a ~1:64 internal gearbox (~**2048 full steps per 360° revolution**):
- **Never plug `28BYJ-48` directly into Arduino!** The white 5-pin JST plug snaps directly into `uln2003-stepper-driver` (7-channel Darlington transistor array + 4 diagnostic LEDs `A–D`!).
- **Power:** `5–12 V` (strictly **5 V** for the 5 V 28BYJ-48!) on the 2-pin `+`/`−` header (with jumper installed next to it), sharing `GND` with Uno!
- **THE `4, 6, 5, 7` PIN-ORDER RULE:** Arduino's built-in `Stepper` library expects coil sequence `IN1, IN3, IN2, IN4`! Even though you wire `D4→IN1, D5→IN2, D6→IN3, D7→IN4`, you MUST construct **`Stepper(2048, 4, 6, 5, 7)`** — otherwise the shaft just buzzes and refuses to reverse!
- **Speed limit:** keep `setSpeed()` between **`5` and `12` RPM** (at 15+ RPM the motor skips steps and stalls!).

## Wiring

![SG90 Servo & 28BYJ-48 ULN2003 Stepper Wiring Schematic](../images/wiring/28-servo-sg90-and-stepper-28byj48.svg)

| Arduino Uno | `servo-sg90` | `uln2003-stepper-driver` | External 5 V Rail |
|-------------|--------------|--------------------------|-------------------|
| `D9` | **Orange** (`SIG`) | — | — |
| `D4`, `D5`, `D6`, `D7` | — | `IN1`, `IN2`, `IN3`, `IN4` | — |
| `GND` | **Brown** (`GND`) | `−` (`GND`) | **External 5 V `GND`** *(ALL tied together!)* |
| *(Do NOT overload Uno `5V`!)* | **Red** (`+5V`) | `+` (`5V`) | **External `+5V`** |

## Electrical schematic

![Electrical schematic — Lesson 28 — Micro Servo (SG90) & Stepper Motor (28BYJ-48 + ULN2003)](../images/schematics/28-servo-sg90-and-stepper-28byj48.png)

## Minimal sketch (sweeps `servo-sg90` + spins `28BYJ-48` half-turn CW/CCW)

```cpp
// Lesson 28 - SG90 servo (D9) + 28BYJ-48 stepper on ULN2003 (D4..D7)
#include <Servo.h>
#include <Stepper.h>

constexpr uint8_t SERVO_PIN = 9;
constexpr int STEPS_PER_REV = 2048;

Servo myServo;
// CRITICAL: Middle pins swapped (4, 6, 5, 7 = IN1, IN3, IN2, IN4) for 28BYJ-48!
Stepper myStepper(STEPS_PER_REV, 4, 6, 5, 7);

void releaseStepperCoils() {
  // Turn coils off when idle so 28BYJ-48 stays cool and saves battery!
  for (uint8_t p = 4; p <= 7; p++) digitalWrite(p, LOW);
}

void setup() {
  Serial.begin(9600);
  myServo.attach(SERVO_PIN);
  myServo.write(90);       // Safe center position
  myStepper.setSpeed(10);  // 10 RPM (reliable torque, no skipped steps)
  delay(500);
}

void loop() {
  Serial.println("Servo: 30 -> 150 -> 90 deg");
  myServo.write(30);  delay(600);
  myServo.write(150); delay(600);
  myServo.write(90);  delay(500);

  Serial.println("Stepper: +180 deg CW, then -180 deg CCW");
  myStepper.step(STEPS_PER_REV / 2);
  delay(300);
  myStepper.step(-STEPS_PER_REV / 2);
  releaseStepperCoils();
  delay(1000);
}
```

## Common mistakes

- **Stepper vibrates or only turns in one direction:** you wrote `Stepper(2048, 4, 5, 6, 7)` instead of **`Stepper(2048, 4, 6, 5, 7)`**!
- **Stepper gets uncomfortably hot when idle:** coils stay energized after `.step()` finishes — call `releaseStepperCoils()` when holding torque isn't needed!
- **Arduino keeps resetting whenever the servo snaps to a new angle:** USB 5 V brownout — switch the servo `+5V` wire to an external 5 V supply with common `GND`.

## Verify

1. `servo-sg90` sweeps smoothly `30° → 150° → 90°` without buzzing at mechanical end-stops.
2. All 4 red LEDs (`A, B, C, D`) on `uln2003-stepper-driver` chase smoothly as the shaft rotates exactly half a turn clockwise and half a turn counter-clockwise!

## Next

1. [29 — L298N motor driver, TT gear motors & Sensor Shield V5](29-l298n-tt-motors-and-shield.md) — high-current dual H-bridge robot drive!

---

### See also

Optional: [projects/11-ir-stepper](../../../projects/11-ir-stepper/), [projects/12-rfid-servo](../../../projects/12-rfid-servo/), and [Kit 03 Lesson 06 — Servo & ultrasonic pan](../../kit-03-4wd/en/06-servo-ultrasonic-pan.md).

---

**Also available in:** [Polski](../pl/28-servo-sg90-and-stepper-28byj48.md)
