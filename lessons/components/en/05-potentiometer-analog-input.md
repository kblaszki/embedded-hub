# Lesson 05 — Potentiometer Analog Input (ADC & PWM Dimmer)

| Field | Value |
|-------|-------|
| **Stage** | Inputs |
| **Status** | Ready |
| **Parts focus** | `potentiometer`, `analogRead()`, `analogWrite()` |

## Component visual preview

| <img src="../../../inventory/images/potentiometer.jpg" width="110" alt="potentiometer" /> |
|:---:|
| `potentiometer` |

## Goal

Wire a 3-pin trimmer potentiometer as a variable voltage divider, read continuous analog values (`0`–`1023`) on Arduino Uno `A0`, and map them smoothly to LED brightness using hardware PWM on `D9`.

## Success criteria

- [ ] You can identify the two outer resistance pins vs the center wiper pin on `potentiometer`.
- [ ] You can explain how the Uno's 10-bit ADC turns `0–5 V` into `0–1023` (~4.88 mV per step).
- [ ] Turning the knob smoothly fades an LED from completely off (`0`) to full brightness (`255`) while Serial prints both raw ADC and voltage.

## Parts

| Preview | Qty | Name | `parts.yaml` id |
|---------|-------|--------|-------------------|
| <img src="../../../inventory/images/arduino-uno-r3.jpg" width="48" alt="arduino-uno-r3" /> | 1 | Arduino Uno R3 | `arduino-uno-r3` |
| <img src="../../../inventory/images/breadboard.jpg" width="48" alt="breadboard" /> | 1 | Breadboard | `breadboard` |
| <img src="../../../inventory/images/potentiometer.jpg" width="48" alt="potentiometer" /> | 1 | Potentiometer (10 kΩ trimmer) | `potentiometer` |
| <img src="../../../inventory/images/led-5mm.jpg" width="48" alt="led-5mm" /> | 1 | 5 mm LED | `led-5mm` |
| <img src="../../../inventory/images/resistor-220.jpg" width="48" alt="resistor-220" /> | 1 | 220 Ω resistor | `resistor-220` |
| <img src="../../../inventory/images/jumper-wires.jpg" width="48" alt="jumper-wires" /> | several | Jumper wires | `jumper-wires` |

## Prerequisites

- [02 — Digital output blink](02-digital-output-blink.md)

## Concepts

### How a potentiometer works
Inside a `potentiometer` is a curved resistive track (typically **10 kΩ**) between the two outer pins and a sliding contact (**wiper**) connected to the **center pin**.
- Connecting the outer pins to `5V` and `GND` creates a continuous **voltage divider** (`0.0 V` to `5.0 V` at the wiper).
- Total current draw across a 10 kΩ pot at 5 V is tiny: \( I = 5\text{ V} / 10\,000\ \Omega = 0.5\text{ mA} \).
- Swapping the two outer pins simply reverses which rotation direction increases the reading.

### Reading analog voltage (`analogRead`) & controlling PWM (`analogWrite`)
- **`analogRead(A0)`** returns an integer `0..1023` (`0` = 0 V, `512` ≈ 2.5 V, `1023` = 5.0 V).
- **`analogWrite(9, val)`** outputs an 8-bit PWM wave (`0..255`) on hardware PWM pins (`~`: `D3, D5, D6, D9, D10, D11`).
- Convert 10-bit to 8-bit simply with `raw / 4` or `map(raw, 0, 1023, 0, 255)`.

## Wiring

![Potentiometer Analog Input & PWM LED Dimmer Schematic](../images/wiring/05-potentiometer-analog-input.svg)

| Arduino Uno | Component pin | Notes |
|-------------|---------------|-------|
| `5V` | Potentiometer outer pin 1 | Top of divider |
| `A0` | Potentiometer **center pin (wiper)** | Analog voltage `0–5 V` |
| `GND` | Potentiometer outer pin 3 | Bottom of divider |
| `D9` (`~PWM`) | `220 Ω` → LED anode (`+`) | Hardware PWM dimmer |
| `GND` | LED cathode (`−`) | Common ground |

## Electrical schematic

![Electrical schematic — Lesson 05 — Potentiometer Analog Input (ADC & PWM Dimmer)](../images/schematics/05-potentiometer-analog-input.png)

## Minimal sketch

```cpp
// Lesson 05 - Read 10k potentiometer on A0 and dim LED on D9 via PWM
constexpr uint8_t POT_PIN = A0;
constexpr uint8_t LED_PIN = 9; // Must be a PWM (~) pin

void setup() {
  Serial.begin(9600);
  pinMode(LED_PIN, OUTPUT);
}

void loop() {
  int raw = analogRead(POT_PIN);         // 0 .. 1023
  int pwm = map(raw, 0, 1023, 0, 255);   // 0 .. 255
  float volts = raw * (5.0f / 1023.0f);

  analogWrite(LED_PIN, pwm);

  Serial.print("ADC="); Serial.print(raw);
  Serial.print("  V="); Serial.print(volts, 2);
  Serial.print("  PWM="); Serial.println(pwm);
  delay(80);
}
```

## Common mistakes

- **Connecting the center wiper to `5V` or `GND`:** at one end of rotation this shorts `5V` directly to `GND` and overheats the potentiometer! Center pin ALWAYS goes to `A0`.
- **Using a non-PWM pin (e.g. `D8`):** `analogWrite()` on a non-PWM pin snaps straight from OFF (`<128`) to ON (`>=128`) with no fading.
- **Forgetting `map()` / `/ 4`:** passing `0..1023` straight into `analogWrite()` wraps around 4 times!

## Verify

1. Open Serial Monitor at `9600 baud`.
2. Turn the knob fully counter-clockwise → `ADC ≈ 0`, `V ≈ 0.00`, LED off.
3. Turn smoothly clockwise → `ADC` climbs to `1023`, `V ≈ 5.00`, LED brightens continuously.

## Next

1. [07 — XY Joystick & PS2 pad](07-joystick-xy-and-ps2-pad.md) — two potentiometers in one thumbstick.
2. [13 — RGB & dual-color LEDs](13-rgb-and-dual-color-leds.md) — mix 3 PWM channels.

---

### Board variants

On **`esp32-devkit`**, power the potentiometer strictly from **`3V3`** (never 5 V!) and note ESP32 has a **12-bit ADC (`0..4095`)** on ADC1 pins (`GPIO32–39`).

---

**Also available in:** [Polski](../pl/05-potentiometer-analog-input.md)
