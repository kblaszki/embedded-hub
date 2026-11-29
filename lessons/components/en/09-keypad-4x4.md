# Lesson 09 — 4×4 Matrix Membrane Keypad

| Field | Value |
|-------|-------|
| **Stage** | Displays |
| **Status** | Ready |
| **Parts focus** | `keypad-4x4` |

## Component visual preview

| <img src="../../../inventory/images/keypad-4x4.jpg" width="110" alt="keypad-4x4" /> |
|:---:|
| `keypad-4x4` |

## Goal

Understand how a passive 4×4 matrix keypad packs 16 buttons onto only 8 pins (4 rows + 4 columns), wire `keypad-4x4` directly to Arduino Uno, and build a 4-digit PIN lock demo with Green/Red status LEDs.

## Success criteria

- [ ] You can explain why a 4×4 matrix needs 8 pins (`4 + 4`) instead of 16, and why it needs **no** `VCC` or `GND` connection.
- [ ] You can install and configure the `Keypad` library (`rowPins` and `colPins`).
- [ ] Typing `1234` + `#` lights the Green LED (`D10`); any other PIN flashes the Red LED (`D11`).

## Parts

| Preview | Qty | Name | `parts.yaml` id |
|---------|-------|--------|-------------------|
| <img src="../../../inventory/images/arduino-uno-r3.jpg" width="48" alt="arduino-uno-r3" /> | 1 | Arduino Uno R3 | `arduino-uno-r3` |
| <img src="../../../inventory/images/keypad-4x4.jpg" width="48" alt="keypad-4x4" /> | 1 | 4×4 matrix membrane keypad | `keypad-4x4` |
| <img src="../../../inventory/images/led-5mm-green.jpg" width="48" alt="led-5mm-green" /> <img src="../../../inventory/images/led-5mm-red.jpg" width="48" alt="led-5mm-red" /> | 2 | 5 mm LEDs (green + red) | `led-5mm-green`, `led-5mm-red` |
| <img src="../../../inventory/images/resistor-220.jpg" width="48" alt="resistor-220" /> | 2 | 220 Ω resistors | `resistor-220` |
| <img src="../../../inventory/images/breadboard.jpg" width="48" alt="breadboard" /> <img src="../../../inventory/images/jumper-wires.jpg" width="48" alt="jumper-wires" /> | 1 | Breadboard + jumper wires | `breadboard`, `jumper-wires` |

## Prerequisites

- [03 — Button + INPUT_PULLUP](03-button-input-pullup.md)

## Concepts

### How matrix scanning works
- A `keypad-4x4` is a purely passive grid of 16 membrane switches arranged in **4 rows** (`R1–R4`) and **4 columns** (`C1–C4`). No power rail (`5V`/`GND`) is connected to it!
- Looking at the front printed face of the keypad with the ribbon pointing down: **pins 1–4 (left 4)** are `R1, R2, R3, R4`; **pins 5–8 (right 4)** are `C1, C2, C3, C4`.
- The **`Keypad`** library drives one row `LOW` at a time while reading all 4 columns with `INPUT_PULLUP`. When a button at `(Row r, Col c)` is pressed, column `c` reads `LOW`, identifying the exact key out of 16!

## Wiring

![4x4 Matrix Membrane Keypad & Access LEDs Schematic](../images/wiring/09-keypad-4x4.jpg)

| Arduino Uno | `keypad-4x4` / Part | Notes |
|-------------|---------------------|-------|
| `D2, D3, D4, D5` | Ribbon pins `1, 2, 3, 4` (`R1–R4`) | 4 Rows |
| `D6, D7, D8, D9` | Ribbon pins `5, 6, 7, 8` (`C1–C4`) | 4 Columns |
| `D10` | `220 Ω` → Green LED → `GND` | Access granted |
| `D11` | `220 Ω` → Red LED → `GND` | Access denied |

## Electrical schematic

![Electrical schematic — Lesson 09 — 4×4 Matrix Membrane Keypad](../images/schematics/09-keypad-4x4.png)

## Minimal sketch (4-digit PIN lock)

Install library **`Keypad`** (by Mark Stanley, Alexander Brevig) via Arduino IDE Library Manager.

```cpp
// Lesson 09 - 4x4 Matrix Keypad PIN lock (PIN = "1234", '#' = Enter, '*' = Clear)
#include <Keypad.h>

constexpr uint8_t GREEN_LED = 10;
constexpr uint8_t RED_LED   = 11;

const byte ROWS = 4, COLS = 4;
char keys[ROWS][COLS] = {
  {'1','2','3','A'},
  {'4','5','6','B'},
  {'7','8','9','C'},
  {'*','0','#','D'}
};
byte rowPins[ROWS] = {2, 3, 4, 5};
byte colPins[COLS] = {6, 7, 8, 9};

Keypad keypad = Keypad(makeKeymap(keys), rowPins, colPins, ROWS, COLS);
String entered = "";
const String SECRET_PIN = "1234";

void setup() {
  Serial.begin(9600);
  pinMode(GREEN_LED, OUTPUT);
  pinMode(RED_LED, OUTPUT);
  Serial.println("Enter 4-digit PIN then press # (* clears):");
}

void loop() {
  char k = keypad.getKey();
  if (!k) return;

  Serial.print("Key: "); Serial.println(k);
  if (k == '*') {
    entered = "";
    Serial.println("Cleared.");
  } else if (k == '#') {
    if (entered == SECRET_PIN) {
      Serial.println("ACCESS GRANTED");
      digitalWrite(GREEN_LED, HIGH); delay(1500); digitalWrite(GREEN_LED, LOW);
    } else {
      Serial.println("ACCESS DENIED");
      digitalWrite(RED_LED, HIGH); delay(1000); digitalWrite(RED_LED, LOW);
    }
    entered = "";
  } else if (entered.length() < 8) {
    entered += k;
  }
}
```

## Common mistakes

- Reversing the 8-pin ribbon connector (`1..8` flipped) → pressing `1` outputs `D` or `#`. Flip the connector order!
- Folding the thin flat plastic ribbon sharply → breaks the conductive silver traces permanently.
- Connecting any keypad pin to `5V` or `GND` → breaks scanning or shorts a row pin.

## Verify

1. Press every key `0–9`, `A–D`, `*`, `#` → Serial Monitor prints the exact matching character.
2. Type `1234#` → prints `ACCESS GRANTED` and lights Green LED (`D10`) for 1.5 s.
3. Type `9999#` → prints `ACCESS DENIED` and lights Red LED (`D11`) for 1 s.

## Next

1. [20 — LCD 1602 & OLED I2C](20-lcd1602-and-oled-i2c.md) — display `****` and unlock messages on screen.
2. [28 — SG90 servo & stepper](28-servo-sg90-and-stepper-28byj48.md) — unlock a servo latch with the PIN!

---

### See also

Optional: [projects/09-keypad-door](../../../projects/09-keypad-door/).

---

**Also available in:** [Polski](../pl/09-keypad-4x4.md)
