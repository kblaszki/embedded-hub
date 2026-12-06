# Lesson 04 — First drive

**Source:** [4WD Kit (AliExpress)](https://pl.aliexpress.com/item/1005006682320516.html) · **Also in:** [Polski](../pl/04-4wd-drive-and-pwm.md)

## Goal

Remove the `ENA` and `ENB` jumpers, feed PWM from `D5` and `D6`, and drive one metre on the floor. The same test happens in the air first.

## Success criteria

- [ ] `w` in the Serial Monitor starts all four wheels forward and you can release them.
- [ ] `a` spins left, `d` spins right, `x` reverses, `s` stops at once.
- [ ] On the floor the car runs roughly straight. The fix is `LEFT_TRIM` / `RIGHT_TRIM`, not a pin swap.
- [ ] Below the start threshold the motors do not buzz in place for longer than a trial.

## Parts

What lesson 03 left: `l298n-motor-driver`, `sensor-shield-v5`, `arduino-uno-r3`, `gear-motor-tt`, `battery-holder-4aa`, `jumper-wires`.

## Basic information

`analogWrite` on `D5` and `D6` sets the average voltage of a channel. Direction is still `IN1`–`IN4`. A jumper on `ENA` ties enable high, so PWM never arrives. The jumper comes off before `D5` is connected.

Two cheap TT motors do not share a speed. A 0.92 factor on one side straightens the path better than bending a bracket.

## Technical specification

| Signal | Pin | Note |
| --- | --- | --- |
| `ENA` | `D5` | the pin in line with `IN1`–`IN4`, not the rear jumper pin |
| `ENB` | `D6` | the same |
| start threshold | often 130–160 on 4×AA | below that the motor buzzes and heats without moving |
| cruise | about 170 | smooth floor, directions already fixed in lesson 02 |

## Construction and pinout

The `ENA` jumper has two pins. Take it off and keep it. The wire from `D5` `S` goes to the pin that sat in line with `IN1`. The pin set back from that row stays empty. It is 5 V.

## How it works, step by step

1. USB out, holder off.
2. Remove the `ENA` and `ENB` jumpers.
3. `D5` `S` to `ENA`, `D6` `S` to `ENB`. Everything from lesson 03 stays.
4. Upload. Wheels in the air. Monitor at 9600, newline ending.
5. `w`, then `s`. Only when both sides roll forward do you take the car off the box.
6. One metre on the floor, a hand on the holder switch. If it pulls right, drop `RIGHT_TRIM` by 0.05 and upload again.

## Wiring

![ENA on D5, ENB on D6, jumpers off](../images/04-pwm-drive-wiring.svg)

| L298N | Shield |
| --- | --- |
| `ENA` | `D5` `S` |
| `IN1` / `IN2` | `D4` `S` / `D7` `S` |
| `ENB` | `D6` `S` |
| `IN3` / `IN4` | `D8` `S` / `D12` `S` |
| `GND` | `G`, and holder black |
| `+12V` | holder red |

## Sample code

```cpp
const int ENA = 5, IN1 = 4, IN2 = 7;
const int ENB = 6, IN3 = 8, IN4 = 12;
const int CRUISE = 170;
float LEFT_TRIM = 1.00f;
float RIGHT_TRIM = 1.00f;

void drive(int left, int right) {
  left = constrain(left, -255, 255);
  right = constrain(right, -255, 255);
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
  drive(0, 0);
  Serial.println("w a s d x, wheels up first");
}

void loop() {
  if (!Serial.available()) return;
  char key = Serial.read();
  int left = CRUISE * LEFT_TRIM;
  int right = CRUISE * RIGHT_TRIM;
  if (key == 'w') drive(left, right);
  else if (key == 'x') drive(-left, -right);
  else if (key == 'a') drive(-left, right);
  else if (key == 'd') drive(left, -right);
  else if (key == 's') drive(0, 0);
}
```

`s` only drops the enable to zero. The wheels coast for a moment. That is the gentle stop. Do not hold `w` with the car at the edge of a table.

## What can damage the hardware

- `D5` in the rear jumper pin. `analogWrite` holds the pin LOW for much of the cycle and shorts the bridge 5 V rail to ground. Power off, move the pin, then power on.
- A jumper left in place beside the new wire. PWM does nothing and the wheels run at full speed. Remove the jumper. Do not add a second wire.
- Buzzing in place for a minute. The gearbox and the bridge heat with no motion. Raise `CRUISE` or switch off.
- A first run with no hand on the switch. One metre, not the hallway.
- Holding a wheel to “see the current”. A stall under power finishes the heatsink.

## Verify

- [ ] In the air, `w` rolls all four wheels forward and `s` releases them.
- [ ] On the floor, one metre forward ends near the starting line.
- [ ] After a minute of driving you can touch the heatsink.

## Next

[Lesson 05 — Distance](05-ultrasonic-distance.md)
