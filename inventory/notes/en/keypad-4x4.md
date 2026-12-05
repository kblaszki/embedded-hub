# 4×4 keypad

## Basic information

- Name: 4×4 membrane keypad.
- Model: 16 contacts in a matrix, eight wires in the ribbon.
- Type: input.
- Use: a PIN, a menu, a simple console.
- How it works: there is no supply pin. A press shorts one row to one column. To learn which, you drive one row LOW and read the columns.
- Manufacturer: a kit part, with no single brand.

## Technical specification

| Parameter | Value |
| --- | --- |
| Supply | none. The contacts are passive |
| Interface | 8 GPIO pins, 4 rows and 4 columns |
| Ribbon order | with the ribbon at the bottom, pins 1–4 are R1–R4 and pins 5–8 are C1–C4 |

## Construction and pinout

![4×4 ribbon: R1–R4, then C1–C4](../images/keypad-4x4-pinout.svg)

The ribbon has eight conductors. They are not lettered. You count from the left, looking at the front, ribbon down.

| Pin | Where to find it | Function |
| --- | --- | --- |
| 1 R1 | the first conductor from the left | row 1 |
| 2 R2 | second | row 2 |
| 3 R3 | third | row 3 |
| 4 R4 | fourth | row 4 |
| 5 C1 | fifth | column 1 |
| 6 C2 | sixth | column 2 |
| 7 C3 | seventh | column 3 |
| 8 C4 | eighth | column 4 |

## How it works, step by step

1. The columns sit on `INPUT_PULLUP`.
2. You drive one row LOW. The other rows are HIGH or inputs.
3. The column that fell LOW is pressed at the crossing with that row.
4. You repeat that for four rows.

## Wiring

![Uno: one wire per ribbon conductor](../images/keypad-4x4-wiring.svg)

D2–D5 are the rows, D6–D9 are the columns. You do not connect a supply.

| Arduino Uno | 4×4 keypad | Notes |
| --- | --- | --- |
| D2 | R1 | row 1 |
| D3 | R2 | row 2 |
| D4 | R3 | row 3 |
| D5 | R4 | row 4 |
| D6 | C1 | column 1 |
| D7 | C2 | column 2 |
| D8 | C3 | column 3 |
| D9 | C4 | column 4 |

Wiring and schematic: [lesson 09](/en/components/09-keypad-4x4/).

## Sample code

The Keypad library by Mark Stanley and Alexander Brevig scans the matrix for you.

```cpp
#include <Keypad.h>

const byte ROWS = 4;
const byte COLS = 4;
char keys[ROWS][COLS] = {
  {'1','2','3','A'},
  {'4','5','6','B'},
  {'7','8','9','C'},
  {'*','0','#','D'}
};
byte rowPins[ROWS] = {2, 3, 4, 5};
byte colPins[COLS] = {6, 7, 8, 9};
Keypad pad(keys, rowPins, colPins, ROWS, COLS);

void setup() { Serial.begin(9600); }

void loop() {
  char key = pad.getKey();
  if (key) Serial.println(key);
}
```

A character on Serial is a key. Silence while you press means the ribbon order is wrong: swap rows and columns in `rowPins` and `colPins` and try again. The letters A–D are on the right side, not on the top.

## Limitations and problems

- Two keys at once produce a ghost crossing, because the matrix has no diodes.
- A reversed ribbon maps completely different characters.
- Eight pins take a lot of GPIO. A small board has few lines left.

## Applications

- A PIN lock.
- Choosing a menu option.

## Sources

- Lesson in this repository: [lesson 09](/en/components/09-keypad-4x4/).
