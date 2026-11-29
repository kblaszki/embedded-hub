# Lesson 08 — 3-Sensor IR Line Following

**Source:** [4WD Kit (AliExpress)](https://pl.aliexpress.com/item/1005006682320516.html) · **Also available in:** [Polski](../pl/08-line-following.md)

## Goal

Understand how infrared reflectance sensors (`line-tracker-module`, TCRT5000 + LM393 comparator class) detect dark tape on a light floor, mount and calibrate all three modules on the front sensor plate (`A0`, `A1`, `A2`), and drive the 4WD car smoothly along a curved black-tape track using differential PWM steering with lost-line recovery.

## Success criteria

- [ ] You can explain how the IR LED emitter, phototransistor receiver, blue trim potentiometer, and LM393 comparator convert reflected IR light into a clean digital `DO` signal.
- [ ] You calibrated each module's trim pot over your **actual** floor and matte black tape and verified `010` / `100` / `001` patterns in Serial Monitor.
- [ ] Your car smoothly tracks straight segments and curved turns using gentle PWM arcs (`Soft Left`/`Soft Right`) and sharp pivots (`Hard Left`/`Hard Right`) without immediately stopping on tight corners.

## Parts

| Qty | Part | `parts.yaml` id | Notes |
|-----|------|-----------------|-------|
| 1 | Drive-ready 4WD car (from Lesson 04+) | `arduino-uno-r3`, `sensor-shield-v5`, `l298n-motor-driver`, `gear-motor-tt`, `battery-holder-4aa` | HC-SR04 & SG90 can stay mounted (unused here) |
| 3 | IR line tracking sensor module | `line-tracker-module` | Left (`A0`), Center (`A1`), Right (`A2`) |
| 1 | Sensor board mounting plate | `sensor-board-mount-4wd` | Mounts under front lip ~5–12 mm above floor |
| 9 | Female-to-female jumper wires | `jumper-wires` | 3 wires (`VCC`, `GND`, `DO`/`OUT`) per module |
| — | Matte black electrical tape (~18–25 mm wide) | *(household item)* | Stick onto a light-colored floor or white poster board |

## Prerequisites

- [Lesson 04 — 4WD drive & PWM speed control](04-4wd-drive-and-pwm.md)

## How IR line tracking modules work

Each `line-tracker-module` PCB contains a **TCRT5000-class optical head** (one clear/blue **IR LED** emitting invisible 950 nm infrared light + one dark **phototransistor** sensitive to IR) paired with an **LM393 voltage comparator** and a **blue trimmer potentiometer**:

1. **Over a light floor:** IR light reflects strongly off the floor into the phototransistor → phototransistor conducts → analog voltage drops below the comparator threshold → comparator flips `DO` (and usually lights the **signal LED** on the PCB).
2. **Over matte black tape:** dark pigment absorbs most of the IR light → very little light returns → comparator flips `DO` to the opposite logic level!
3. **Blue trim potentiometer:** sets the exact reference voltage fed into the LM393 comparator. Turning it clockwise/counter-clockwise shifts how dark a surface must be to trigger!

![IR Reflectance Physics, Sensor Spacing & 8-State Steering Table](../images/08-ir-line-sensors-logic.svg)

### Electrical specs & inputs/outputs

| Pin | Direction | Voltage | Notes |
|-----|-----------|---------|-------|
| `VCC` | Power Input | `3.3 – 5.0 V` (use **5 V** on Uno) | ~20 mA per module (~60 mA for all 3). |
| `GND` | Ground | `0 V` | Shield `G` pin. |
| `DO` (or `OUT` / `S`) | Digital Output (to Uno) | `0 V` or `5 V` | Clean `HIGH`/`LOW` from LM393 comparator. **Polarity varies by clone — verify in Serial first!** |
| `AO` *(if present)* | Analog Output | `0 – 5 V` continuous | Optional raw reflectance voltage (`analogRead(A0)` = `0..1023`). |

## Mounting geometry & wiring

1. Mount the three `line-tracker-module` boards facing **straight down** on `sensor-board-mount-4wd` under the front edge of the lower deck.
2. **Height above floor:** aim for **5–12 mm** (too high >20 mm loses IR signal; too low <3 mm scrapes tape bumps).
3. **Horizontal spacing:** place the **Center** sensor directly over the middle of your black tape (~20 mm wide), with **Left** and **Right** just outside the edges of the tape (~22–28 mm center-to-center). When centered, only Center sees black (`0 1 0`)!

| IR Module | Module Pin | Sensor Shield V5 Column | Row |
|-----------|------------|-------------------------|-----|
| **Left** | `VCC` / `GND` / `DO` (`OUT`) | **`A0`** | `V` / `G` / `S` |
| **Center** | `VCC` / `GND` / `DO` (`OUT`) | **`A1`** | `V` / `G` / `S` |
| **Right** | `VCC` / `GND` / `DO` (`OUT`) | **`A2`** | `V` / `G` / `S` |

## Signal flow

```mermaid
flowchart LR
  L["IR Left (A0)"] --> UNO["Arduino Uno + Shield V5"]
  C["IR Center (A1)"] --> UNO
  R["IR Right (A2)"] --> UNO
  UNO -->|"ENA (D5) + IN1/IN2"| L298["L298N H-Bridge"]
  UNO -->|"ENB (D6) + IN3/IN4"| L298
  L298 --> MOT["4x TT Motors (Differential Arcs)"]
```

## Electrical schematic

![Electrical schematic — Lesson 08 — 3-Sensor IR Line Following](../images/schematics/08-line-following-schematic.png)

## Step 1: Calibration BEFORE turning on the motors!

Never put an uncalibrated line follower on the floor — it will just spin wildly!
1. Keep the 4×AA motor switch **OFF** and plug in USB.
2. Upload the sketch below with `const bool CALIBRATION_ONLY = true;` and open **Serial Monitor at 9600 baud**.
3. Hold the car at its real wheel height over your **light floor**, then slide **black electrical tape** under Left, Center, and Right one by one:
   - Turn each module's tiny **blue trim potentiometer** with a small screwdriver until the onboard trigger LED is reliably **ON** over one surface and cleanly **OFF** over the other!
   - Check the printed `RAW (L C R)` values: if black tape prints `1` (`HIGH`), set `LINE_IS_HIGH = true;`; if black tape prints `0` (`LOW`), set `LINE_IS_HIGH = false;`.
4. Confirm that `ON_LINE (L C R)` prints:
   - `0 0 0` on white floor
   - `0 1 0` centered on black tape
   - `1 0 0` when tape is under Left sensor
   - `0 0 1` when tape is under Right sensor
5. Now set `CALIBRATION_ONLY = false;`, re-upload, and test on your track!

## Complete PWM line-following sketch (with curve recovery)

```cpp
// Lesson 08 - 3-Sensor IR Line Following with Smooth PWM & Curve Recovery
// Conflict-free pin map: ENA=5, IN1=4, IN2=7, ENB=6, IN3=8, IN4=12, IR L/C/R = A0/A1/A2

// --- Step 1: Set true to calibrate pots safely via Serial, then false to drive! ---
const bool CALIBRATION_ONLY = false;

// --- Flip this if your clone module outputs LOW on black tape ---
const bool LINE_IS_HIGH = true;

// --- Motor pins ---
const int ENA = 5, IN1 = 4, IN2 = 7;
const int ENB = 6, IN3 = 8, IN4 = 12;

// --- IR sensor pins (used as digital inputs) ---
const int IR_L = A0;
const int IR_C = A1;
const int IR_R = A2;

// --- Speed tuning (keep moderate so the car never overshoots curves!) ---
const float LEFT_TRIM  = 1.00;
const float RIGHT_TRIM = 1.00;
const int   BASE_PWM   = 155;  // Straight speed on black line
const int   SOFT_OUTER = 165;  // Outer wheel during gentle curve
const int   SOFT_INNER = 85;   // Inner wheel during gentle curve
const int   HARD_FWD   = 175;  // Outer wheel during sharp curve
const int   HARD_REV   = -135; // Inner wheel counter-rotation on sharp curve

// Remembers which side last saw the line (-1 = Left, +1 = Right, 0 = none)
int lastSeenDir = 0;
unsigned long lostLineSince = 0;
const unsigned long MAX_SEARCH_MS = 700; // Stop safely if line stays lost > 700 ms

void setMotors(int leftSpeed, int rightSpeed) {
  leftSpeed  = constrain((int)(leftSpeed  * LEFT_TRIM),  -255, 255);
  rightSpeed = constrain((int)(rightSpeed * RIGHT_TRIM), -255, 255);

  if (leftSpeed > 0)       { digitalWrite(IN1, HIGH); digitalWrite(IN2, LOW);  analogWrite(ENA, leftSpeed);  }
  else if (leftSpeed < 0)  { digitalWrite(IN1, LOW);  digitalWrite(IN2, HIGH); analogWrite(ENA, -leftSpeed); }
  else                     { digitalWrite(IN1, LOW);  digitalWrite(IN2, LOW);  analogWrite(ENA, 255);        }

  if (rightSpeed > 0)      { digitalWrite(IN3, HIGH); digitalWrite(IN4, LOW);  analogWrite(ENB, rightSpeed); }
  else if (rightSpeed < 0) { digitalWrite(IN3, LOW);  digitalWrite(IN4, HIGH); analogWrite(ENB, -rightSpeed);}
  else                     { digitalWrite(IN3, LOW);  digitalWrite(IN4, LOW);  analogWrite(ENB, 255);        }
}

void stopBrake() { setMotors(0, 0); }

bool onLine(int pin) {
  int raw = digitalRead(pin);
  return LINE_IS_HIGH ? (raw == HIGH) : (raw == LOW);
}

void setup() {
  Serial.begin(9600);
  pinMode(ENA, OUTPUT); pinMode(IN1, OUTPUT); pinMode(IN2, OUTPUT);
  pinMode(ENB, OUTPUT); pinMode(IN3, OUTPUT); pinMode(IN4, OUTPUT);
  pinMode(IR_L, INPUT); pinMode(IR_C, INPUT); pinMode(IR_R, INPUT);
  stopBrake();

  if (!CALIBRATION_ONLY) {
    delay(2000); // Time to align car onto the line
  }
}

void loop() {
  bool L = onLine(IR_L);
  bool C = onLine(IR_C);
  bool R = onLine(IR_R);

  if (CALIBRATION_ONLY) {
    Serial.print("RAW: ");
    Serial.print(digitalRead(IR_L)); Serial.print(" ");
    Serial.print(digitalRead(IR_C)); Serial.print(" ");
    Serial.print(digitalRead(IR_R));
    Serial.print("  |  ON_LINE: ");
    Serial.print(L); Serial.print(C); Serial.println(R);
    delay(150);
    return;
  }

  // Update last known direction whenever an edge sensor triggers
  if (L && !R) lastSeenDir = -1;
  if (R && !L) lastSeenDir = +1;

  if (L || C || R) {
    lostLineSince = 0; // Reset lost-line watchdog
  }

  // 3-sensor steering truth table
  if (!L && C && !R) {
    // 0 1 0 -> Centered on line
    setMotors(BASE_PWM, BASE_PWM);
  } else if (L && C && !R) {
    // 1 1 0 -> Slight drift right -> soft arc left
    setMotors(SOFT_INNER, SOFT_OUTER);
  } else if (L && !C && !R) {
    // 1 0 0 -> Sharp left curve -> pivot left
    setMotors(HARD_REV, HARD_FWD);
  } else if (!L && C && R) {
    // 0 1 1 -> Slight drift left -> soft arc right
    setMotors(SOFT_OUTER, SOFT_INNER);
  } else if (!L && !C && R) {
    // 0 0 1 -> Sharp right curve -> pivot right
    setMotors(HARD_FWD, HARD_REV);
  } else if (L && C && R) {
    // 1 1 1 -> Crossroad or car lifted off floor -> creep slowly (or stopBrake)
    setMotors(BASE_PWM - 20, BASE_PWM - 20);
  } else {
    // 0 0 0 -> Line briefly lost on tight turn -> search in lastSeenDir up to MAX_SEARCH_MS
    if (lostLineSince == 0) {
      lostLineSince = millis();
    }
    if (millis() - lostLineSince < MAX_SEARCH_MS && lastSeenDir != 0) {
      if (lastSeenDir < 0) setMotors(HARD_REV, HARD_FWD);
      else                 setMotors(HARD_FWD, HARD_REV);
    } else {
      stopBrake(); // Truly off track -> stop safely!
    }
  }

  delay(10); // Fast 100 Hz control loop!
}
```

## What to watch out for (real-world IR traps)

1. **Direct sunlight ruins IR line sensors:** sunlight is packed with 950 nm infrared radiation and blinds the phototransistors. Always test indoors away from sunlit window patches!
2. **Glossy black tape vs matte black tape:** shiny vinyl tape reflects IR almost like a white mirror at shallow angles! If a sensor refuses to distinguish your tape, switch to **matte black electrical tape** or print a matte black track on white paper.
3. **Overshooting curves:** if the car shoots straight across gentle curves, lower `BASE_PWM` (e.g. `135–145`) and make curves wider (minimum ~25 cm turn radius for a 4WD skid-steer chassis).
4. **Why `delay(10)` instead of `delay(200)`?** At `200 ms`, the car travels ~6–10 cm blind between sensor reads — completely missing a 2 cm strip of tape! A fast 10 ms loop keeps reactions razor sharp.

## Verify

- [ ] In `CALIBRATION_ONLY = true`, Serial reliably reads `000` on floor, `010` centered, `100` left, `001` right.
- [ ] In driving mode, the car tracks an oval or figure-8 loop of ~20 mm matte black tape smoothly.
- [ ] Picking the car up or guiding it off the end of the tape stops the motors safely after `700 ms` instead of spinning endlessly.

## Next

[Lesson 09 — Upgrades & expansions](09-upgrades-and-expansions.md)
