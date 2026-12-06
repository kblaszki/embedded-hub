# Lesson 01 — Breadboard, LED, and series resistor

| Field | Value |
|-------|-------|
| **Stage** | Fundamentals |
| **Status** | Ready |
| **Parts focus** | `breadboard`, `led-5mm` (or color LEDs), `resistor-220`, `jumper-wires` |

## Component visual preview

| <img src="../../../inventory/images/breadboard.jpg" width="110" alt="breadboard" /> | <img src="../../../inventory/images/led-5mm.jpg" width="110" alt="led-5mm" /> | <img src="../../../inventory/images/resistor-220.jpg" width="110" alt="resistor-220" /> | <img src="../../../inventory/images/jumper-wires.jpg" width="110" alt="jumper-wires" /> |
|:---:|:---:|:---:|:---:|
| `breadboard` | `led-5mm` | `resistor-220` | `jumper-wires` |

## Goal

Build a working LED circuit on a breadboard with a series resistor so you understand rows, power rails, LED polarity, and why the resistor is required — before writing any firmware.

## Success criteria

- [ ] You can explain which breadboard holes are connected (same row vs power rail).
- [ ] You can identify LED anode vs cathode and wire the LED so it lights (not reverse-biased).
- [ ] You can choose a ~220 Ω series resistor for a 5 V LED demo and say roughly why (limit current to ~10–20 mA).
- [ ] The LED lights steadily from a 5 V source (Uno `5V`/`GND` or equivalent) without the MCU running a sketch.

## Parts

| Preview | Qty | Name | `parts.yaml` id |
|---------|-------|--------|-------------------|
| <img src="../../../inventory/images/breadboard.jpg" width="48" alt="breadboard" /> | 1 | Solderless breadboard | `breadboard` |
| <img src="../../../inventory/images/led-5mm.jpg" width="48" alt="led-5mm" /> <img src="../../../inventory/images/led-5mm-red.jpg" width="48" alt="led-5mm-red" /> | 1 | 5 mm LED (any color) | `led-5mm` or `led-5mm-red` / `led-5mm-green` / … |
| <img src="../../../inventory/images/resistor-220.jpg" width="48" alt="resistor-220" /> | 1 | 220 Ω resistor | `resistor-220` |
| <img src="../../../inventory/images/jumper-wires.jpg" width="48" alt="jumper-wires" /> | several | Jumper wires | `jumper-wires` |
| <img src="../../../inventory/images/arduino-uno-r3.jpg" width="48" alt="arduino-uno-r3" /> | 1 | Arduino Uno R3 (as 5 V supply) | `arduino-uno-r3` |
| <img src="../../../inventory/images/usb-cable-uno.jpg" width="48" alt="usb-cable-uno" /> | 1 | USB cable | `usb-cable-uno` |

Power the rails from the Uno’s **5V** and **GND** pins with USB plugged in. You do not need to upload a sketch for this lesson.

## Prerequisites

None — first lesson in this track.

## Concepts

### Breadboard

- **Terminal strips** (main area): usually five holes in a lettered row (`a`–`e` or `f`–`j`) share one metal clip. Different rows are isolated.
- **Power rails** (long `+` / `-` strips): holes along one colored line are connected. Use one rail for 5 V and one for GND.
- Never short 5 V directly to GND.

### LED

- **Anode** (longer lead, or flat side opposite on many LEDs) → toward the more positive side of the circuit.
- **Cathode** (shorter lead / flat edge) → toward GND.
- An LED is a diode: reverse polarity → little or no light (usually harmless at low current; still use a resistor).

### Series resistor (Ohm’s law, rough)

On 5 V with a typical red/green LED (~2 V forward drop) and ~15 mA target:

`R ≈ (5 V − Vf) / I ≈ 3 V / 0.015 A ≈ 200 Ω`

A **220 Ω** resistor (`resistor-220`) is a safe kit default. Without a resistor, current can spike and damage the LED or the supply pin.

## Wiring

![Breadboard, 5 mm LED & 220 Ohm Series Resistor Schematic](../images/wiring/01-breadboard-led-resistor.svg)

| Source | Part | Notes |
|--------|------|-------|
| Uno `5V` | Breadboard `+` rail | Red jumper |
| Uno `GND` | Breadboard `-` rail | Black jumper |
| `+` rail | One end of 220 Ω | Series current limit |
| Other end of 220 Ω | LED anode | Same breadboard row as resistor end |
| LED cathode | `-` rail (GND) | Completes the circuit |

Order can also be `5V → LED anode → resistor → GND`; either series order is fine. Keep the resistor in series with the LED.

## Electrical schematic

![Electrical schematic — Lesson 01 — Breadboard, LED, and series resistor](../images/schematics/01-breadboard-led-resistor.png)

## Minimal sketch

No firmware. Leave the Uno unprogrammed (or ignore whatever sketch is already on it). Only USB power + `5V`/`GND` wiring matters.

## Common mistakes

- Bridging adjacent rows accidentally with a bent lead or wrong hole — LED never lights.
- LED backwards — swap anode/cathode.
- Forgetting the resistor — don’t; always series-limit.
- Using the wrong rail half (some boards split rails in the middle) — jumper across the split or plug into the powered half.

## Verify

1. Plug USB into the Uno.
2. LED lights continuously (steady, not blinking unless you used a blinky board).
3. Touch-check: resistor may be slightly warm; it should not be hot. If it is hot or the LED is extremely bright, disconnect and re-check the resistor value.

## Next

1. [02 — Digital output blink](02-digital-output-blink.md) — drive the same LED from a GPIO pin with code.
2. Later: PWM dimming and RGB (Outputs stage).
3. Later: status LEDs on robots and weather stations (Integration).

---

### Measurements

| Quantity | Typical value |
|----------|----------------|
| Supply | 5 V |
| LED forward voltage Vf | ~1.8–3.2 V (color-dependent) |
| Target current | ~10–20 mA |
| Series R | 220 Ω kit default |

If you have a multimeter: measure voltage across the resistor (about `I × R`) and confirm current is in the tens of mA, not hundreds.

### Capstone hooks

Indicator LEDs appear on almost every build: power OK, Wi-Fi connected, obstacle detected, mode selected on a robot or weather station.

### See also

Optional extra practice later: [projects/00-blink](../../../projects/00-blink/) (firmware blink — covered in lesson 02).

---

**Also available in:** [Polski](../pl/01-breadboard-led-resistor.md)
