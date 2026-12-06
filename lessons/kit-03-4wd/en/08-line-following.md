# Lesson 08 — The line

**Source:** [4WD Kit (AliExpress)](https://pl.aliexpress.com/item/1005006682320516.html) · **Also in:** [Polski](../pl/08-line-following.md)

## Goal

Add three line sensors and follow black tape. First the bits alone, holder off. Only `g` in the monitor starts the wheels. This is the full wiring of the kit robot.

## Success criteria

- [ ] On the pale floor and on the tape the three bits differ. The potentiometer was set on that floor, not on a different desk.
- [ ] `g` holds the middle of the tape on a straight run.
- [ ] A bend where the tape leaves to the left pulls the car left, not the other way.
- [ ] Leaving the tape ends in a search, not full power into a wall.

## Parts

| Qty | Part | id |
| --- | --- | --- |
| 3 | Line sensor | `line-tracker-module` |
| 1 | Front plate | `sensor-board-mount-4wd` |
| 1 | Robot from lesson 07 | `sensor-shield-v5`, `l298n-motor-driver` |

Note: [line sensor](../../../inventory/notes/en/line-tracker-module.md). The lesson 06 head stays. This sketch does not move it, and the leads stay.

## Basic information

The LED shines at the floor from a few millimetres. A pale board reflects more than black tape. A comparator makes one bit. Three bits side by side say whether the tape is under the left, middle, or right sensor. It is not a camera.

The potentiometer on the board sets the threshold. Turn it over the floor you will actually use, until the module LED changes with the tape.

## Technical specification

| Sensor | Header | `S` pin |
| --- | --- | --- |
| left | `A0` `G` `V` `S` | `A0` |
| center | `A1` | `A1` |
| right | `A2` | `A2` |

Height: a few millimetres off the floor. Higher and the reflection goes, and the three bits freeze. Lower and the board scrapes and rips a pin.

This sketch treats `LOW` as “on the tape”. If your board is the other way up, change `LOW` to `HIGH` in `onLine`. Do not swap the left and right leads to compensate.

## Construction and pinout

![VCC, OUT, GND](../../../inventory/notes/images/line-tracker-module-pinout.svg)

Three identical boards in a row on the front edge. The center sits on the tape when the car is straight on it. Left and right fall off to the sides.

## How it works, step by step

1. USB and holder off. Screw the three boards on. Leave a gap you can see the floor through, not a zero gap.
2. `A0` `A1` `A2`: `G` ground, `V` 5 V, `S` to OUT. Read `G V S` once more, with a finger.
3. Upload. Holder still OFF. Put the sensors on the tape and beside it. Serial should print three bits that change.
4. The potentiometer, a little at a time. The tape must read differently from the floor on each of the three.
5. Holder ON, car on the floor, not on the desk. `g` starts. `s` releases the wheels. Hand on the switch.

## Wiring

![Complete: wheels, head, and three line sensors](../images/08-line-robot-wiring.svg)

| Sensor | Shield |
| --- | --- |
| left VCC, OUT, GND | `A0` `V`, `S`, `G` |
| center | `A1` |
| right | `A2` |

The other pins stay as in lesson 06.

## Sample code

```cpp
const int ENA = 5, IN1 = 4, IN2 = 7;
const int ENB = 6, IN3 = 8, IN4 = 12;
const int LEFT_PIN = A0, MID_PIN = A1, RIGHT_PIN = A2;
const int CRUISE = 150;
float LEFT_TRIM = 1.00f;
float RIGHT_TRIM = 1.00f;
bool run = false;
int search = 1;

bool onLine(int pin) { return digitalRead(pin) == LOW; }

void drive(int left, int right) {
  left = constrain((int)(left * LEFT_TRIM), -255, 255);
  right = constrain((int)(right * RIGHT_TRIM), -255, 255);
  digitalWrite(IN1, left >= 0 ? HIGH : LOW);
  digitalWrite(IN2, left >= 0 ? LOW : HIGH);
  digitalWrite(IN3, right >= 0 ? HIGH : LOW);
  digitalWrite(IN4, right >= 0 ? LOW : HIGH);
  analogWrite(ENA, abs(left));
  analogWrite(ENB, abs(right));
}

void setup() {
  Serial.begin(9600);
  pinMode(ENA, OUTPUT);
  pinMode(ENB, OUTPUT);
  pinMode(IN1, OUTPUT);
  pinMode(IN2, OUTPUT);
  pinMode(IN3, OUTPUT);
  pinMode(IN4, OUTPUT);
  pinMode(LEFT_PIN, INPUT);
  pinMode(MID_PIN, INPUT);
  pinMode(RIGHT_PIN, INPUT);
  drive(0, 0);
  Serial.println("holder OFF until bits look right, then g");
}

void loop() {
  bool left = onLine(LEFT_PIN);
  bool mid = onLine(MID_PIN);
  bool right = onLine(RIGHT_PIN);
  if (Serial.available()) {
    char key = Serial.read();
    if (key == 'g') run = true;
    if (key == 's') { run = false; drive(0, 0); }
  }
  Serial.print(left); Serial.print(mid); Serial.println(right);
  if (!run) { delay(150); return; }
  if (mid && !left && !right) { search = 1; drive(CRUISE, CRUISE); }
  else if (left && !right) { search = -1; drive(CRUISE / 3, CRUISE); }
  else if (right && !left) { search = 1; drive(CRUISE, CRUISE / 3); }
  else if (!left && !mid && !right) drive(search < 0 ? 0 : CRUISE, search < 0 ? CRUISE : 0);
  else drive(CRUISE, CRUISE);
  delay(20);
}
```

When the three bits freeze and the car drives straight into whatever is ahead, that is the potentiometer, not the bridge. `s`, holder OFF, turn it.

## What can damage the hardware

- A sensor screwed down onto the floor. The first bend rips the board or a pin.
- `g` on the desk. The tape ends at the edge, and on a lost line the sketch turns.
- Three bits stuck at 0 or stuck at 1, and `g` anyway. The car cannot see the tape and drives until the wheels stall on a wall. A stall heats the bridge.
- Swapping left and right “because it turns the wrong way” before you have checked `onLine`. Bit first, lead second.

## Verify

- [ ] On the tape and beside it, Serial changes the bits while the holder is still off.
- [ ] A straight metre of tape stays under the center sensor.
- [ ] `s` releases the wheels before you pick the car up.

## Next

[Lesson 09 — The finished robot](09-upgrades-and-expansions.md)
