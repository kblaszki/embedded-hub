# Lesson 07 — 2-Axis XY Joystick & PS2 Controller Module

| Field | Value |
|-------|-------|
| **Stage** | Inputs |
| **Status** | Ready |
| **Parts focus** | `joystick-xy`, `ps2-joystick` |

## Component visual preview

| <img src="../../../inventory/images/joystick-xy.jpg" width="110" alt="joystick-xy" /> | <img src="../../../inventory/images/ps2-joystick.jpg" width="110" alt="ps2-joystick" /> |
|:---:|:---:|
| `joystick-xy` | `ps2-joystick` |

## Goal

Understand how a 2-axis thumbstick (`joystick-xy`) combines two 10 kΩ potentiometers and a tactile click switch, read `VRx`, `VRy`, and `SW` on Arduino Uno with a clean center deadzone, and know the 3.3 V difference of `ps2-joystick`.

## Success criteria

- [ ] You can explain all 5 pins of `joystick-xy` (`GND`, `+5V`, `VRx`, `VRy`, `SW`).
- [ ] You enabled `INPUT_PULLUP` on `SW` (`D2`) and applied a ±40 center deadzone around `~512`.
- [ ] Moving the stick prints clean `-100..+100` X/Y values in Serial Monitor while pressing the stick lights an LED on `D8`.

## Parts

| Preview | Qty | Name | `parts.yaml` id |
|---------|-------|--------|-------------------|
| <img src="../../../inventory/images/arduino-uno-r3.jpg" width="48" alt="arduino-uno-r3" /> | 1 | Arduino Uno R3 | `arduino-uno-r3` |
| <img src="../../../inventory/images/joystick-xy.jpg" width="48" alt="joystick-xy" /> | 1 | XY joystick module (2-axis + push) | `joystick-xy` |
| <img src="../../../inventory/images/ps2-joystick.jpg" width="48" alt="ps2-joystick" /> | 1 | (Reference) PS2 joystick pad module | `ps2-joystick` |
| <img src="../../../inventory/images/led-5mm.jpg" width="48" alt="led-5mm" /> <img src="../../../inventory/images/resistor-220.jpg" width="48" alt="resistor-220" /> | 1 | 5 mm LED + 220 Ω resistor | `led-5mm`, `resistor-220` |
| <img src="../../../inventory/images/breadboard.jpg" width="48" alt="breadboard" /> <img src="../../../inventory/images/jumper-wires.jpg" width="48" alt="jumper-wires" /> | 1 | Breadboard + jumper wires | `breadboard`, `jumper-wires` |

## Prerequisites

- [03 — Button + INPUT_PULLUP](03-button-input-pullup.md)
- [05 — Potentiometer analog input](05-potentiometer-analog-input.md)

## Concepts

### 1. XY Joystick (`joystick-xy`, KY-023 class)
- Inside the gimbal sit **two perpendicular 10 kΩ potentiometers** (`VRx` and `VRy`) plus a **momentary push switch (`SW`)** under the stick.
- **Supply:** 5 V (`+5V`, `GND`). Current draw ~1 mA total.
- **Outputs:**
  - `VRx` & `VRy`: analog voltages `0–5 V` → `analogRead()` returns `0..1023`, resting around `~512` at center.
  - `SW`: connects to `GND` when clicked (active-LOW — requires `pinMode(SW, INPUT_PULLUP)`!).
- **Why add a deadzone?** Spring return never lands on exact `512` (often `495–530`). Treating `|raw - 512| < 45` as `0` keeps robots and servos perfectly still when you let go!

### 2. PS2 game pad module (`ps2-joystick`, Kit 02)
- Looks like a PlayStation controller breakout or receiver header (`DATA`, `CMD`, `ATT/CS`, `CLK`, `3.3V`, `GND`).
- **Critical voltage note:** genuine PS2 controller pads run on **3.3 V logic** — do **not** feed 5 V into `3.3V`! Check whether your Kit 02 piece is simply a thumbstick clone (`joystick-xy` style) or a 3.3 V PlayStation-protocol pad (`PS2X_lib` library) before wiring.

## Wiring

![2-Axis XY Joystick & Indicator LED Schematic](../images/wiring/07-joystick-xy-and-ps2-pad.svg)

| Arduino Uno | Module / Part | Notes |
|-------------|---------------|-------|
| `5V` | `joystick-xy` `+5V` | 5 V supply |
| `GND` | `joystick-xy` `GND` | Shared ground |
| `A0` | `joystick-xy` `VRx` | Horizontal axis (`0..1023`) |
| `A1` | `joystick-xy` `VRy` | Vertical axis (`0..1023`) |
| `D2` | `joystick-xy` `SW` | Use `INPUT_PULLUP` (active-LOW) |
| `D8` | `220 Ω` → LED anode (`+`) → `GND` | Lights when stick is clicked |

## Electrical schematic

![Electrical schematic — Lesson 07 — 2-Axis XY Joystick & PS2 Controller Module](../images/schematics/07-joystick-xy-and-ps2-pad.png)

## Minimal sketch

```cpp
// Lesson 07 - Read XY joystick with deadzone + click LED on D8
constexpr uint8_t PIN_VRX = A0;
constexpr uint8_t PIN_VRY = A1;
constexpr uint8_t PIN_SW  = 2;
constexpr uint8_t PIN_LED = 8;
constexpr int DEADZONE = 45;

int readAxisPercent(uint8_t pin) {
  int delta = analogRead(pin) - 512;
  if (abs(delta) < DEADZONE) return 0;
  return constrain(map(delta, -512, 511, -100, 100), -100, 100);
}

void setup() {
  Serial.begin(9600);
  pinMode(PIN_SW, INPUT_PULLUP);
  pinMode(PIN_LED, OUTPUT);
}

void loop() {
  int x = readAxisPercent(PIN_VRX);
  int y = readAxisPercent(PIN_VRY);
  bool clicked = (digitalRead(PIN_SW) == LOW);

  digitalWrite(PIN_LED, clicked ? HIGH : LOW);

  Serial.print("X="); Serial.print(x);
  Serial.print("%  Y="); Serial.print(y);
  Serial.print("%  SW="); Serial.println(clicked ? "PRESSED" : "open");
  delay(100);
}
```

## Common mistakes

- Forgetting `INPUT_PULLUP` on `SW` → click output flickers randomly.
- No deadzone → centered stick outputs `+3%` or `-4%`, causing motors/servos to jitter.
- Wiring `ps2-joystick` 3.3 V pad straight to 5 V without verifying board voltage.

## Verify

1. Hands off the stick → Serial reads `X=0% Y=0% SW=open`, LED off.
2. Push all 4 directions → values smoothly reach `±100%`.
3. Press straight down on the thumbstick → `SW=PRESSED` and `D8` LED lights up.

## Next

1. [08 — Rotary encoder](08-rotary-encoder.md) — endless 360° digital rotation.
2. [28 — SG90 servo & stepper](28-servo-sg90-and-stepper-28byj48.md) — aim a servo with the joystick!

---

**Also available in:** [Polski](../pl/07-joystick-xy-and-ps2-pad.md)
