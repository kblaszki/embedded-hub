# Lesson 8 — Line following

**Source:** [4WD Kit (AliExpress)](https://pl.aliexpress.com/item/1005006682320516.html)

## Goal

Mount the three IR line modules on the front sensor plate, calibrate on black tape over a light floor, and steer so the car tracks the line.

## Materials

| Qty | name | `parts.yaml` id |
|-----|------|-----------------|
| 1 | Drive-ready car (lessons 1–4) | — |
| 3 | IR line tracking modules | `line-tracker-module` |
| 1 | Sensor board mounting plate | `sensor-board-mount-4wd` |
| — | Jumpers | `jumper-wires` |

Ultrasonic/servo may stay mounted but unused.

## Previous knowledge

- [Lesson 4 — 4WD drive basics](04-4wd-drive-basics.md)

## Key concepts

- IR reflectance: dark line usually reads differently from light floor (module LED + comparator)
- Trim pot on each board sets the digital threshold — adjust over your actual tape
- Three sensors: left / center / right → simple truth table for steering
- Prefer `digitalRead` first; switch to `analogRead` if your boards expose AO

## Wiring

| Sensor | Shield |
|--------|--------|
| GND | G |
| VCC | V |
| OUT (left) | S on **A0** (use as digital) |
| OUT (center) | S on **A1** |
| OUT (right) | S on **A2** |

Confirm silk: some clones label OUT as DO. Mount sensors ~2–10 mm above the floor.

## Minimal sketch

```cpp
const int IN1 = 5, IN2 = 6, IN3 = 9, IN4 = 10;
const int Lpin = A0, Cpin = A1, Rpin = A2;
// Set true if DO goes LOW on black tape (common); flip after Serial check
const bool BLACK_IS_LOW = true;

void stopAll() {
  digitalWrite(IN1, LOW); digitalWrite(IN2, LOW);
  digitalWrite(IN3, LOW); digitalWrite(IN4, LOW);
}
void forward() {
  digitalWrite(IN1, HIGH); digitalWrite(IN2, LOW);
  digitalWrite(IN3, HIGH); digitalWrite(IN4, LOW);
}
void turnLeft() {
  digitalWrite(IN1, LOW); digitalWrite(IN2, HIGH);
  digitalWrite(IN3, HIGH); digitalWrite(IN4, LOW);
}
void turnRight() {
  digitalWrite(IN1, HIGH); digitalWrite(IN2, LOW);
  digitalWrite(IN3, LOW); digitalWrite(IN4, HIGH);
}

bool onLine(int pin) {
  int v = digitalRead(pin);
  return BLACK_IS_LOW ? (v == LOW) : (v == HIGH);
}

void setup() {
  Serial.begin(9600);
  pinMode(IN1, OUTPUT); pinMode(IN2, OUTPUT);
  pinMode(IN3, OUTPUT); pinMode(IN4, OUTPUT);
  pinMode(Lpin, INPUT); pinMode(Cpin, INPUT); pinMode(Rpin, INPUT);
  stopAll();
}

void loop() {
  bool L = onLine(Lpin), C = onLine(Cpin), R = onLine(Rpin);
  Serial.print(L); Serial.print(C); Serial.println(R);

  if (C) {
    forward();
  } else if (L && !R) {
    turnLeft();
  } else if (R && !L) {
    turnRight();
  } else {
    stopAll(); // lost line — stop and retune pots / polarity
  }
  delay(20);
}
```

## Calibration

1. Upload with motors stopped (`stopAll` only) and print LCR bits while sliding tape under each sensor.
2. Adjust each trim pot until black vs floor is stable.
3. Re-enable drive helpers; start at low duty / short bursts if the car overshoots.

## Verify

- [ ] Serial shows `010` on center of the line, `100`/`001` when offset
- [ ] Car follows a gentle curve of black tape
- [ ] Losing the line stops the car instead of spinning forever

## Next

- Add PWM on ENA/ENB for slower tracking
- Optional: closed-loop speed with `encoder-disc-tt` + an `optical-break` from kit 02
- Scaffold a `projects/NN-4wd-…` sketch when you want Wokwi/docs in-repo
