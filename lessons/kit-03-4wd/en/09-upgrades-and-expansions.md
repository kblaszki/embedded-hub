# Lesson 09 — Upgrades & Expansions (Using Your Owned Inventory)

**Source:** [4WD Kit (AliExpress)](https://pl.aliexpress.com/item/1005006682320516.html) · **Also available in:** [Polski](../pl/09-upgrades-and-expansions.md)

## Goal

Take your working 4WD robot beyond the stock AliExpress kit by combining it with real components **already in your [inventory/parts.yaml](../../../inventory/parts.yaml)** (from Kit 01, Kit 02, and Kit 04) — plugging cleanly into the conflict-free pins we reserved from Lesson 00!

## Success criteria

- [ ] You understand the exact hardware bottlenecks of the stock 4WD kit (4×AA voltage sag, L298N ~2 V loss, open-loop motor drift, single ultrasonic beam) and how each upgrade solves one.
- [ ] You know how to safely tune `buck-mp1584` with a multimeter to **5.00 V** before ever connecting Arduino or servos.
- [ ] You can plug IR remote, wheel encoders, MPU6050 IMU, I2C LCD, buzzer/LEDs, or an `esp32-devkit` Wi-Fi controller into the reserved pins without breaking existing features.

## Upgrade roadmap (all parts owned in `inventory/parts.yaml`)

![4WD Robot Upgrade Roadmap & Reserved Pin Architecture](../images/09-upgrade-architecture.svg)

| Priority | Upgrade | Owned `parts.yaml` IDs | Pins used | Problem it solves |
|----------|---------|------------------------|-----------|-------------------|
| **1 (Best)** | **Rock-Solid Dual-Rail Power** | `buck-mp1584` (Kit 02) *(+ optional 2S Li-ion / 6×AA pack)* or `battery-snap-9v` (Kit 01) | L298N `VMS` + Shield Blue PWR (`SEL` OFF) | Eliminates SG90/motor brown-outs and restores full 5–6 V motor torque |
| **2 (Fun!)** | **IR Remote Control + Mode Switcher** | `ir-receiver`, `ir-remote` (Kit 01 / 04) | **`D2`** (`INT0`) | Drive manually with handset + switch between Manual / Obstacle / Line modes |
| **3 (Pro)** | **Wheel Speed Encoders & Odometry** | `encoder-disc-tt` (Kit 03) + `optical-break` (Kit 02) | **`D2`** / **`D3`** (`INT0` / `INT1`) | Measure real distance traveled (cm) and equalize Left/Right RPM |
| **4 (Pro)** | **Straight-Line Gyro & Exact 90° Turns** | `gyro-module` (MPU6050, Kit 02) | **`A4`/`A5`** (`IIC` block) | Cancels floor slip & battery sag so turns are exact 90°/180° |
| **5 (Useful)** | **On-Board Telemetry Screen** | `lcd1602-i2c` (Kit 01) *(or `lcd128x32-i2c` with 3.3 V care)* | **`A4`/`A5`** (`IIC` block, shared!) | Read mode, sonar cm, IR bits, and PWM speed without a laptop |
| **6 (Easy)** | **Horn, Headlights & Brake LEDs** | `buzzer-active` / `buzzer-passive-small`, `led-5mm-red` / `yellow` / `green` / `blue`, `resistor-220` | **`A3`** (buzzer), **`D13`** (LED) | Audible reverse/obstacle beep + visual mode/brake feedback |
| **7 (Safety)** | **Cliff / Table-Edge & Flip Protection** | `obstacle-ir` (Kit 02), `tilt-switch` (Kit 01/02/04) | **`A3`** or **`D2`** | Stops before stairs/table edges; cuts motors if picked up or flipped |
| **8 (Next-Gen)** | **Wi-Fi Smartphone Web Controller** | `esp32-devkit` (Kit 04) | Shield **`COM`** (`D0`/`D1`) or full MCU swap | Drive from your phone browser with live telemetry (note 3.3 V safety!) |

---

## Upgrade 1 — Rock-Solid Power Architecture (Highest Impact!)

If you make **only one** upgrade, make it power! Remember Lesson 00: 4×AA (~6.0 V) minus the L298N's ~2.0 V drop leaves TT motors starving at ~4 V, while fresh 4×AA still cannot feed the Uno `VIN` (needs ≥7 V).

### Option A (Zero extra purchases — right now!)
- Keep `battery-holder-4aa` exclusively on L298N `VMS`/`GND` (for motors).
- Power `arduino-uno-r3` via its DC barrel jack using `battery-snap-9v` (Kit 01) + a 9 V battery.
- Keep **Common GND** tied between L298N and Shield `G`, and keep Sensor Shield **`SEL` ON** with the blue terminal empty.

### Option B (Single-battery pro setup with `buck-mp1584` from Kit 02)
When you later add a higher-voltage battery pack (such as a **2S 7.4 V Li-ion pack** or **6×AA = 9 V** — not in `parts.yaml` yet, add to wishlist if you plan to buy one):
1. Feed the 7.4–9 V pack directly into **L298N `VMS`/`GND`** → after the ~2 V L298N drop, your TT motors receive a crisp **5.5–6.5 V** (huge torque boost!).
2. Feed the same 7.4–9 V pack into `buck-mp1584` (`IN+`/`IN−`).
3. **CRITICAL — Tune with a multimeter BEFORE connecting anything:** turn the tiny trim screw on `buck-mp1584` until `OUT+` reads exactly **`5.00 V`**. (Factory units often ship outputting 9 V+!)
4. **Remove the `SEL` jumper** on `sensor-shield-v5` and wire `buck-mp1584` `5.00 V` into the **blue screw terminal (`VCC`/`GND`)**. Now `servo-sg90`, `ultrasonic-hcsr04`, and `line-tracker-module` get up to **1.5–2 A of clean 5.00 V** completely isolated from Uno's regulator!
5. Feed the 7.4–9 V pack into Uno `VIN`/barrel jack (safe regulated input), sharing common `GND`.

---

## Upgrade 2 — IR Remote Control & Mode Switcher (`ir-receiver` + `ir-remote`)

Plug `ir-receiver` (from Kit 01/02/04) directly into column **`D2`** (`G–V–S`) on Sensor Shield V5!
- **Library:** install **`IRremote`** (by Armin Joachimsmeyer) via Arduino IDE Library Manager.
- **How to use it:**
  1. First run `IRremote`'s `SimpleReceiver` example on `D2` and press `UP`, `DOWN`, `LEFT`, `RIGHT`, `OK`, `1`, `2`, `3` on your `ir-remote` handset to record the hex `command` codes for your specific remote.
  2. Use a simple `enum Mode { MODE_MANUAL, MODE_OBSTACLE, MODE_LINE };`:
     - Button **`1`**: Manual RC drive (`UP`/`DOWN`/`LEFT`/`RIGHT`/`OK` = stop)
     - Button **`2`**: Autonomous Obstacle Avoidance (Lesson 07)
     - Button **`3`**: Autonomous Line Following (Lesson 08)
- **Watch out for Timer conflict!** `IRremote` on Uno uses **Timer2** by default (`D3`/`D11` PWM disabled) — which STILL leaves our **`D5`/`D6` (Timer0)** motor PWM and **`D9` (Timer1)** `Servo.h` 100% conflict-free!

---

## Upgrade 3 — Wheel Speed Encoders & Odometry (`encoder-disc-tt` + `optical-break`)

Your Kit 03 already shipped 4× `encoder-disc-tt` slotted wheels! To read them, pair one disc on the inner shaft of a rear TT motor with `optical-break` (from Kit 02) mounted so the black disc spins cleanly inside the U-shaped slot.
- **Wiring:** `optical-break` `VCC` → `V` (5 V), `GND` → `G`, `DO` → **`D2` (`INT0`)** (and a second interrupter later on **`D3` (`INT1`)**).
- **Math for a 20-slot disc & 65 mm tire:**
  - Wheel circumference \( C = \pi \times 6.5\text{ cm} \approx 20.4\text{ cm} \).
  - Each pulse = \( 20.4 / 20 \approx 1.02\text{ cm} \) of travel!
- **Minimal interrupt counter snippet:**

```cpp
// Upgrade 03 snippet - Hardware interrupt encoder pulse counter on D2 (INT0)
volatile unsigned long leftTicks = 0;

void onLeftPulse() {
  leftTicks++;
}

void setupEncoder() {
  pinMode(2, INPUT_PULLUP);
  attachInterrupt(digitalPinToInterrupt(2), onLeftPulse, RISING);
}
```

- **What to watch out for:** keep ISR functions (`onLeftPulse`) ultra-short (never call `Serial.print()` or `delay()` inside an interrupt!) and read `leftTicks` safely with `noInterrupts()` / `interrupts()` in `loop()`.

---

## Upgrade 4 & 5 — I2C Bus Expansion: MPU6050 Gyro + LCD1602 Dashboard

Because we kept **`A4` (`SDA`)** and **`A5` (`SCL`)** completely free, you can plug **multiple I2C devices in parallel** onto the Sensor Shield V5 **`IIC`** header! Every I2C module has its own unique address:
- **`gyro-module` (MPU6050, Kit 02):** address **`0x68`** (or `0x69`). Integrates Z-axis angular velocity (`deg/s`) so you can:
  - Keep the car driving laser-straight (`error = targetYaw - currentYaw`, adjust Left/Right PWM!).
  - Perform **exact 90° and 180° turns** instead of guessing `TURN_MS`!
  - *Voltage check:* most GY-521 MPU6050 breakouts have an onboard 3.3 V LDO regulator so `VCC` accepts 5 V, while `SDA`/`SCL` use gentle pull-ups — verify your module has the 5-pin regulator chip near `VCC` before feeding 5 V!
- **`lcd1602-i2c` (Kit 01):** address **`0x27`** (or `0x3F`). Mount on top of the upper deck to display live state (`OBS 34cm`, `LINE 010`, `PWM 165`) without dragging a USB cable behind the car!

---

## Upgrade 6 & 7 — Buzzer Horn, Brake Lights, Cliff & Flip Safety

- **Horn / Reverse Beep (`buzzer-active` on `A3`):** `digitalWrite(A3, HIGH)` beeps whenever an obstacle triggers or while reversing! (Use `tone(A3, 1000, 120)` if using `buzzer-passive-small` — note `tone()` uses Timer2, still zero conflict with `D5`/`D6` and `D9`!).
- **Brake / Headlight LEDs (`led-5mm-red` / `led-5mm-blue` + `resistor-220`):** always put a **220 Ω series resistor** on every discrete LED (`D13` or spare pin → `220 Ω` → LED anode → `G`).
- **Table-edge cliff sensor (`obstacle-ir` from Kit 02):** mount facing straight down ahead of the front wheels; if the floor disappears, `stopBrake()` + reverse immediately!
- **Flip safety switch (`tilt-switch`):** stops motors automatically if someone picks up or flips the car.

---

## Upgrade 8 — Wi-Fi / Smartphone Control with `esp32-devkit` (Kit 04)

Ready to drive your 4WD car from a web page on your phone? You have two clean paths using `esp32-devkit`:

1. **Path A — Easiest & 100% 5 V safe (UART Co-Processor):**
   - Leave the entire Arduino Uno + Sensor Shield V5 + L298N + sensors wired exactly as in Lessons 00–08!
   - Host a Wi-Fi Access Point + web joystick page on `esp32-devkit` and send simple 1-byte commands (`'F'`, `'B'`, `'L'`, `'R'`, `'S'`) over Serial UART to the Uno (`COM` block on Sensor Shield V5).
   - **CRITICAL 3.3 V RULE:** `esp32-devkit` GPIO pins are **strictly 3.3 V — NOT 5 V tolerant!**
     - `ESP32 TX` (3.3 V) → `Uno RX` (5 V): safe directly (3.3 V reads as `HIGH` on Uno).
     - `Uno TX` (5 V) → `ESP32 RX` (3.3 V): **MUST pass through a voltage divider** (e.g. `resistor-1k` series + `2 × resistor-1k` in series = 2 kΩ to GND → drops 5 V safely to 3.33 V)! Or omit the Uno→ESP32 wire if you only send commands one-way.
2. **Path B — Direct ESP32 Brain Replacement:**
   - Replace the Uno with `esp32-devkit` directly driving L298N `ENA/ENB/IN1–IN4` (L298N accepts 3.3 V logic `HIGH` cleanly!).
   - **CRITICAL 3.3 V RULE:** HC-SR04 `ECHO` outputs **5.0 V**! You **MUST** put a voltage divider (`1 kΩ` + `2 kΩ` to GND using your owned `resistor-1k` pack) on `ECHO` before connecting it to an ESP32 GPIO, and verify `line-tracker-module` runs cleanly on `3.3 V` `VCC`!

## Electrical schematic

![Electrical schematic — Lesson 09 — Upgrades & Expansions (Using Your Owned Inventory)](../images/schematics/09-esp32-upgrade-schematic.png)

## Where to go next in this repository

- Want to master individual modules in depth (debounce, interrupts, buses, displays)? Continue in [lessons/components/en/](../../components/en/).
- Ready to turn your favorite 4WD mode (Obstacle Avoidance, Line Follower, or IR RC Car) into a permanent firmware project with `diagram.json` and `docs/`? Scaffold a new numbered folder under `projects/` (see [projects/README](../../../README.md)).
