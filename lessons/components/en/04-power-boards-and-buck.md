# Lesson 04 — Power Boards, Battery Packs & MP1584 Buck Converter

| Field | Value |
|-------|-------|
| **Stage** | Fundamentals |
| **Status** | Ready |
| **Parts focus** | `arduino-uno-r3`, `breadboard-power`, `buck-mp1584`, `battery-holder`, `battery-holder-4aa`, `battery-snap-9v` |

## Component visual preview

| <img src="../../../inventory/images/arduino-uno-r3.jpg" width="110" alt="arduino-uno-r3" /> | <img src="../../../inventory/images/breadboard-power.jpg" width="110" alt="breadboard-power" /> | <img src="../../../inventory/images/buck-mp1584.jpg" width="110" alt="buck-mp1584" /> | <img src="../../../inventory/images/battery-holder.jpg" width="110" alt="battery-holder" /> | <img src="../../../inventory/images/battery-holder-4aa.jpg" width="110" alt="battery-holder-4aa" /> | <img src="../../../inventory/images/battery-snap-9v.jpg" width="110" alt="battery-snap-9v" /> |
|:---:|:---:|:---:|:---:|:---:|:---:|
| `arduino-uno-r3` | `breadboard-power` | `buck-mp1584` | `battery-holder` | `battery-holder-4aa` | `battery-snap-9v` |

## Goal

Understand every power source and voltage regulator in your inventory — Arduino Uno power inputs (`USB`, `VIN`, `5V`, `3.3V`), the breadboard power module, and the adjustable MP1584EN buck converter — so you can supply clean, safe power to any circuit without frying components.

## Success criteria

- [ ] You can compare `USB` (5 V / 500 mA), `VIN`/barrel jack (7–12 V), `5V` pin, and `3.3V` pin (~50 mA max) on `arduino-uno-r3`.
- [ ] You know how to set the 3.3 V / OFF / 5 V jumpers on `breadboard-power` and check rail polarity before inserting parts.
- [ ] You can adjust `buck-mp1584` to **5.00 V** with a multimeter **before** connecting any load.
- [ ] You can explain why all power domains in one circuit must share a common `GND`.

## Parts

| Preview | Qty | Name | `parts.yaml` id |
|---------|-------|--------|-------------------|
| <img src="../../../inventory/images/arduino-uno-r3.jpg" width="48" alt="arduino-uno-r3" /> | 1 | Arduino Uno R3 | `arduino-uno-r3` |
| <img src="../../../inventory/images/breadboard-power.jpg" width="48" alt="breadboard-power" /> | 1 | Breadboard power supply module | `breadboard-power` |
| <img src="../../../inventory/images/buck-mp1584.jpg" width="48" alt="buck-mp1584" /> | 1 | MP1584EN buck converter module | `buck-mp1584` |
| <img src="../../../inventory/images/battery-holder-4aa.jpg" width="48" alt="battery-holder-4aa" /> <img src="../../../inventory/images/battery-snap-9v.jpg" width="48" alt="battery-snap-9v" /> | 1 | Battery holder 4×AA or 9 V battery snap | `battery-holder-4aa`, `battery-snap-9v`, `battery-holder` |
| <img src="../../../inventory/images/breadboard.jpg" width="48" alt="breadboard" /> | 1 | Solderless breadboard | `breadboard` |
| <img src="../../../inventory/images/led-5mm.jpg" width="48" alt="led-5mm" /> <img src="../../../inventory/images/resistor-220.jpg" width="48" alt="resistor-220" /> | 1 | 5 mm LED + 220 Ω resistor | `led-5mm`, `resistor-220` |
| <img src="../../../inventory/images/jumper-wires.jpg" width="48" alt="jumper-wires" /> | several | Jumper wires | `jumper-wires` |

## Prerequisites

- [01 — Breadboard, LED, resistor](01-breadboard-led-resistor.md)

## Concepts

### 1. Arduino Uno R3 power pins (`arduino-uno-r3`)
- **USB port:** supplies regulated **5.0 V** (up to ~500 mA protected by a resettable polyfuse). Best for bench testing.
- **Barrel jack / `VIN`:** feeds the onboard linear 5 V regulator (AMS1117). Requires **7–12 V** (`battery-snap-9v` works here; a 4×AA pack at ~6 V is too low for clean regulation!).
- **`5V` pin:** regulated 5.0 V output (max ~400 mA on USB). Never feed >5.5 V into `5V`.
- **`3.3V` pin:** low-current **3.3 V** output (~50–150 mA max). Fine for tiny sensors (`rfid-rc522`, `gyro-module`), never for motors or Wi-Fi transmitters.

### 2. Breadboard power supply (`breadboard-power`, MB102 class)
- Clips onto the end of a `breadboard` and feeds both side rails independently.
- **Inputs:** 6.5–12 V DC barrel jack (or USB).
- **Outputs:** each side rail has a yellow 3-position jumper selecting **`5V`**, **`OFF`**, or **`3.3V`** (max ~500–700 mA total across its linear regulators).
- **Watch out:** align `+` on the module with the red `+` rail on your breadboard!

### 3. MP1584EN buck converter (`buck-mp1584`)
- A **switching step-down (buck)** DC–DC regulator: converts a higher DC voltage (`4.5–28 V`) efficiently (~85–92%) into a lower adjustable voltage (`0.8–20 V`) at up to ~1.5–2 A continuous (far cooler and more efficient than linear regulators!).
- **Inputs:** `IN+`, `IN−`. **Outputs:** `OUT+`, `OUT−`.
- **Golden rule:** `buck-mp1584` ships at an arbitrary factory voltage! **Always power `IN+`/`IN−` alone first, measure `OUT+`/`OUT−` with a multimeter, and turn the tiny trim pot until it reads `5.00 V` (or `3.30 V`) before wiring your load.**

### 4. Battery holders (`battery-snap-9v`, `battery-holder-4aa`, `battery-holder`)
- **9 V rectangular battery (`battery-snap-9v`):** high internal resistance (good for Uno `VIN` + small sensors, terrible for motors!).
- **4×AA pack (`battery-holder-4aa`):** ~6.0 V fresh alkaline (~4.8 V NiMH), high current — ideal for L298N motor drivers, NOT for Uno `VIN`.

## Wiring

![Power Rails, Breadboard PSU & MP1584 Buck Converter Schematic](../images/wiring/04-power-boards-and-buck.svg)

Example safe test circuit: power a breadboard LED from `breadboard-power` (or tuned `buck-mp1584`) while Arduino Uno monitors the rail voltage via a simple 10 kΩ + 10 kΩ divider on `A0` (sharing common `GND`!).

| Source / MCU | Connection | Notes |
|--------------|------------|-------|
| 9 V battery (`battery-snap-9v`) | `buck-mp1584` `IN+` / `IN−` (or `breadboard-power` DC jack) | Observe red `+` / black `−` |
| `buck-mp1584` `OUT+` (**tuned to 5.00 V!**) | Breadboard `+` rail → `220 Ω` → LED anode | Confirm 5.00 V with meter first |
| `buck-mp1584` `OUT−` | Breadboard `−` rail **and** Uno `GND` | Mandatory common GND |
| Breadboard `+` rail | `10 kΩ` → Uno `A0` → `10 kΩ` → `GND` | Safe 2:1 voltage monitor (reads up to 10 V safely!) |

## Electrical schematic

![Electrical schematic — Lesson 04 — Power Boards, Battery Packs & MP1584 Buck Converter](../images/schematics/04-power-boards-and-buck.png)

## Minimal sketch (Arduino Uno rail voltage monitor)

```cpp
// Lesson 04 - Monitor an external power rail safely using a 10k/10k 2:1 divider on A0
constexpr uint8_t SENSE_PIN = A0;

void setup() {
  Serial.begin(9600);
  Serial.println("External rail voltage monitor (2:1 divider on A0)...");
}

void loop() {
  int raw = analogRead(SENSE_PIN);
  // Divider halves the rail voltage, so multiply measured pin voltage by 2.0
  float railVolts = (raw * (5.0f / 1023.0f)) * 2.0f;

  Serial.print("Measured rail: ");
  Serial.print(railVolts, 2);
  Serial.println(" V");
  delay(500);
}
```

## Common mistakes

- Connecting `buck-mp1584` to Arduino/sensors before tuning its trim pot → instant overvoltage damage.
- Shorting `breadboard-power` `+5V` directly into Uno `5V` while USB is also plugged in → two competing 5 V regulators fight each other (share **`GND`**, not competing `5V` rails!).
- Leaving `breadboard-power` jumper on `5V` when wiring a 3.3 V chip (`rfid-rc522`, `esp32-devkit`).

## Verify

1. With multimeter (or the 2:1 divider sketch on `A0`), confirm the regulated rail reads **`4.9–5.1 V`**.
2. Confirm the test LED lights cleanly from the external rail while Uno prints ~`5.00 V` in Serial Monitor.
3. Touch-check the regulator: cool or barely warm under light LED load.

## Next

1. [05 — Potentiometer analog input](05-potentiometer-analog-input.md) — read smooth analog voltages with `analogRead()`.
2. [06 — Transistors & DC motors](06-transistors-and-dc-motors.md) — use external 5 V power to switch motors safely.

---

### Safety

Never reverse battery polarity (`+` ↔ `−`) on `buck-mp1584` or `arduino-uno-r3` `5V`. Always disconnect power before moving jumpers.

---

**Also available in:** [Polski](../pl/04-power-boards-and-buck.md)
