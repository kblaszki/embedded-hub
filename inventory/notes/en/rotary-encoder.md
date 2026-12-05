# Rotary encoder

## Basic information

- Name: rotary encoder with a push button.
- Model: a module with CLK, DT, SW, VCC, and GND.
- Type: input.
- Use: a menu knob, a counter, a volume. The rotation has no end stop.
- How it works: two contacts, CLK and DT, close with an offset. Which one fell first tells you the direction. This is not a potentiometer. There is no voltage proportional to angle.
- Manufacturer: a kit module, with no single brand.

## Technical specification

| Parameter | Value |
| --- | --- |
| Voltage | 5 V, which powers the pull-ups on the board when they are fitted |
| Interface | two quadrature signals and the SW contact |
| Detent | usually 20 positions per turn. Each one produces a few edges |
| SW | active-LOW |

## Construction and pinout

![Encoder: CLK, DT, SW, VCC, GND](../images/rotary-encoder-pinout.svg)

The pins are labeled. CLK is sometimes marked A or C1, DT as B or C2. SW is under the shaft.

| Pin | Where to find it | Function |
| --- | --- | --- |
| VCC | labeled + or VCC | 5 V |
| GND | labeled GND | ground |
| CLK | labeled CLK or A | signal A, on D2 |
| DT | labeled DT or B | signal B, on D3 |
| SW | labeled SW | shaft button, on D4 |

## How it works, step by step

1. At rest CLK and DT sit HIGH, when a pull-up is present.
2. A turn by one detent drops CLK, while DT is still HIGH or already LOW.
3. The state of DT at the CLK edge chooses plus or minus.
4. Pressing the shaft shorts SW to ground.

## Wiring

![Uno: D2 CLK, D3 DT, D4 SW](../images/rotary-encoder-wiring.svg)

CLK on D2, because that is interrupt INT0. DT on D3. SW on D4 with a pull-up.

| Arduino Uno | Rotary encoder | Notes |
| --- | --- | --- |
| 5V | VCC | supply |
| GND | GND | ground |
| D2 | CLK | interrupt |
| D3 | DT | direction |
| D4 | SW | button |

Wiring and schematic: [lesson 08](/en/components/08-rotary-encoder/).

## Sample code

No library. One detent is often four edges. This sketch counts a CLK edge and looks at DT.

```cpp
constexpr uint8_t PIN_CLK = 2;
constexpr uint8_t PIN_DT = 3;
constexpr uint8_t PIN_SW = 4;
volatile int count = 0;

void onClk() {
  count += digitalRead(PIN_DT) == HIGH ? 1 : -1;
}

void setup() {
  Serial.begin(9600);
  pinMode(PIN_CLK, INPUT_PULLUP);
  pinMode(PIN_DT, INPUT_PULLUP);
  pinMode(PIN_SW, INPUT_PULLUP);
  attachInterrupt(digitalPinToInterrupt(PIN_CLK), onClk, FALLING);
}

void loop() {
  Serial.print(count);
  Serial.print(" ");
  Serial.println(digitalRead(PIN_SW) == LOW ? "push" : "-");
  delay(100);
}
```

The counter rises one way and falls the other. If one detent adds 4, you divide by 4 or you catch only every fourth edge. `push` is the shaft pressed. A counter that jumps both ways on one detent has CLK and DT swapped, or no pull-up.

## Limitations and problems

- The contacts bounce. A fast turn drops steps when the interrupt does `Serial`.
- It does not remember position after reset. Zero is wherever you were at start.
- On an ESP32 the interrupt pins differ. The Uno's D2 does not exist.

## Applications

- A menu: rotation changes the item, a press confirms.
- Setting a threshold without a potentiometer.

## Sources

- Lesson in this repository: [lesson 08](/en/components/08-rotary-encoder/).
