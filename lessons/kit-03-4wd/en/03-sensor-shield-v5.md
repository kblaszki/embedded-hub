# Lesson 03 — Arduino Sensor Shield V5.0

**Source:** [4WD Kit (AliExpress)](https://pl.aliexpress.com/item/1005006682320516.html) · **Also available in:** [Polski](../pl/03-sensor-shield-v5.md)

## Goal

Understand every header block and power jumper on the Arduino Sensor Shield V5.0, seat it safely onto the Arduino Uno R3, and move your L298N control wires onto the shield's `G–V–S` pins without changing a single line of Lesson 02 code.

## Success criteria

- [ ] You can locate **`G`** (GND), **`V`** (5 V), and **`S`** (Signal) on any digital (`D0`–`D13`) or analog (`A0`–`A5`) column.
- [ ] You can explain what the **`SEL` jumper** and **blue power terminal** do — and why feeding 4×AA (~6 V) or 9 V into the blue terminal with `SEL` installed can destroy the Uno!
- [ ] The shield sits flush on the Uno with zero bent pins, and the Lesson 02 motor bench test passes cleanly through the shield.

## Parts

| Qty | Part | `parts.yaml` id | Role in this lesson |
|-----|------|-----------------|---------------------|
| 1 | Arduino Uno R3 | `arduino-uno-r3` | Base controller from Lesson 02 |
| 1 | Arduino Sensor Shield V5.0 | `sensor-shield-v5` | Expands every Uno pin into a 3-pin `G–V–S` column |
| 1 | Assembled chassis + L298N + 4×AA pack | `l298n-motor-driver`, `battery-holder-4aa` | Already tested in Lesson 02 |
| 5+ | Female-to-female jumper wires | `jumper-wires` | Connect L298N male pins to Sensor Shield male `S` / `G` pins |

## Prerequisites

- [Lesson 02 — TT motors & L298N H-bridge](02-l298n-motor-driver.md)

## How Sensor Shield V5.0 works

The Arduino Uno R3 only gives you **one** `5V` pin and **three** `GND` pins — awkward when you need to plug in a servo, an ultrasonic sensor, and three IR line trackers at once (that's 5 devices needing 5 V and GND!).

The **Sensor Shield V5.0** solves this with **zero active electronics** (it is purely a passive PCB breakout): every Uno pin (`D0`–`D13` and `A0`–`A5`) gets its own dedicated 3-pin column:
- **`S` (Signal — usually yellow or top row):** connects 1:1 to the exact Uno pin number.
- **`V` (VCC / +5 V — usually red or middle row):** shared power bus for sensors and servos.
- **`G` (Ground — usually black or bottom row):** shared common ground bus connected to Uno `GND`.

![Arduino Sensor Shield V5.0 Pinout & Course Pin Map](../images/03-sensor-shield-v5-map.svg)

### Complete Guide to Every Block on the Board

| Block label | Connected Uno pins | Purpose | Used in this course? |
|-------------|-------------------|---------|----------------------|
| **`0`–`13` (`G–V–S`)** | `D0`–`D13` | Main digital I/O, PWM, Servo, Ultrasonic | **Yes** (`D4–D12` in Lessons 03–08; `D2/D3` free for upgrades!) |
| **`A0`–`A5` (`G–V–S`)** | `A0`–`A5` | Analog or digital sensor columns | **Yes** (`A0–A2` for 3× IR line sensors; `A3` spare) |
| **`IIC`** | `A4` (`SDA`), `A5` (`SCL`), `5V`, `GND` | I2C bus header | **Upgrade** (Lesson 09: `lcd1602-i2c`, `gyro-module` MPU6050) |
| **`COM` / `Bluetooth`** | `D0` (`RX`), `D1` (`TX`), `5V`, `GND` | Hardware UART serial | **Upgrade** (Lesson 09: Bluetooth or `esp32-devkit` bridge) |
| **`Blue Screw Terminal` (`VCC`/`GND`)** | Shield **`V`** rail + `GND` | External **regulated 5.0 V** supply for high-current servos | **Optional** (Lesson 09 with `buck-mp1584` set to 5.00 V!) |
| **`SEL` jumper** | Bridges Blue Terminal `VCC` ↔ Uno `5V` | Selects whether `V` pins draw from Uno `5V` or external 5 V | **Critical — read warning below!** |
| **`URF01` / `APC220` / `SD` / `LCD`** | Shared with digital/SPI pins | Legacy breakout sockets | Unused (leave empty so pins don't clash) |
| **`RESET` button** | Uno `RESET` | Restarts sketch without unplugging power | Convenient because shield covers Uno's own reset button |

### CRITICAL TRAP — The Blue Screw Terminal & `SEL` Jumper

Understand the exact internal wiring of the `SEL` jumper before ever touching the blue screw terminal:

```mermaid
flowchart LR
  UNO5["Uno 5V Rail<br/>(from USB or Uno regulator)"] --- SEL{"SEL Jumper"}
  BLUE["Blue Screw Terminal<br/>VCC Input"] --- VBUS["All Shield 'V' Pins<br/>(D0..D13, A0..A5)"]
  SEL --- VBUS
```

1. **Default Safe Mode (Lessons 03–08): `SEL` jumper INSTALLED, Blue Terminal EMPTY.**
   - All shield `V` pins receive regulated 5 V directly from the Uno.
   - Completely safe with USB or a 9 V battery on Uno's barrel jack.
2. **External Servo/Sensor 5 V Mode (Lesson 09 upgrade): `SEL` jumper REMOVED, regulated 5.00 V into Blue Terminal.**
   - Feeds high-current 5 V (e.g. from `buck-mp1584` tuned with a multimeter to **5.00 V**) to all `V` pins (especially `servo-sg90`) **without** back-feeding into the Uno `5V` rail or colliding with USB!
   - `GND` remains shared automatically through the PCB ground plane.
3. **DANGER MODE (NEVER DO THIS!):**
   - Connecting the 4×AA pack (~6.0 V fresh) or a 9 V battery into the blue terminal **with `SEL` installed** pushes >5.5 V straight into the ATmega328P, USB chip, and HC-SR04 → **instant component failure!**
   - Never feed L298N motor power through the Sensor Shield — motors ALWAYS draw directly from the battery into L298N `VMS`.

## Step-by-step installation & rewiring

1. **Power everything OFF:** unplug USB and switch OFF the 4×AA battery pack.
2. **Inspect the shield's underside pins:** verify all male pins are straight and none are bent sideways.
3. **Align & press evenly:** line up the 6-pin, 8-pin, and 10-pin male headers of `sensor-shield-v5` with the female headers of `arduino-uno-r3` (note that the newest Uno R3 has two extra pins near `AREF` / `IOREF` — align from the **rear / `A5` & `D0` side** first so pin numbers match `D0`→`D0`, `A5`→`A5`!). Press straight down gently until seated flush.
4. **Move the L298N control wires to the shield:**
   - Remember: L298N inputs only need **Signal (`S`)** and **Common Ground (`G`)** — **never** plug L298N logic inputs into `V`!

| L298N pin | Sensor Shield V5 pin | Row | Notes |
|-----------|----------------------|-----|-------|
| `IN1` | **`D4`** | **`S`** (yellow) | Left direction A |
| `IN2` | **`D7`** | **`S`** (yellow) | Left direction B |
| `IN3` | **`D8`** | **`S`** (yellow) | Right direction A |
| `IN4` | **`D12`** | **`S`** (yellow) | Right direction B |
| `GND` | Any **`G`** pin (e.g. `D4` `G`) | **`G`** (black) | Mandatory common ground with 4×AA `−` |
| `ENA` / `ENB` | Keep jumpers ON for now | — | We wire them to `D5`/`D6` in Lesson 04! |

5. **Close the chassis neatly (optional now):** since you verified all 4 motor spin directions in Lesson 02, you can now route the 5 jumper wires up through the middle deck slot and bolt the upper acrylic deck onto the brass standoffs!

## Electrical schematic

![Electrical schematic — Lesson 03 — Arduino Sensor Shield V5.0](../images/schematics/03-sensor-shield-schematic.png)

## Sketch to run

**No code changes required!** The shield passes every pin 1:1. Prop the wheels off the desk, plug in USB, turn on the 4×AA pack, and verify your Lesson 02 test sketch still spins Left Forward → Left Reverse → Right Forward → Right Reverse identically.

## Common mistakes

- **Shifting the shield by 1 pin when stacking on Uno R3:** double-check silkscreen labels (`D0` over `D0`, `A0` over `A0`, `GND` over `GND`) before applying power!
- **Plugging `IN1–IN4` into the `V` (5 V) row instead of `S` (Signal):** locks the motors constantly ON (or brake) and ignores Arduino commands! Always verify the row letter printed on the PCB (`S`, `V`, `G` — some clone silkscreens invert the order!).
- **Metal USB jack on the Uno touching soldered pins under the Sensor Shield:** place a small strip of electrical tape over the top of the Uno's silver metal USB shell as cheap insurance against shorts!

## Verify

- [ ] `sensor-shield-v5` sits flat on `arduino-uno-r3` with zero misaligned or overhanging pins.
- [ ] `SEL` jumper is ON and the blue screw terminal has **no wires** connected.
- [ ] `IN1–IN4` are on the **`S`** row of `D4, D7, D8, D12`, and L298N `GND` connects to a **`G`** pin.
- [ ] Lesson 02 bench motor test passes cleanly; pressing the shield's red `RESET` button restarts the sequence.

## Next

[Lesson 04 — 4WD drive & PWM speed control](04-4wd-drive-and-pwm.md)
