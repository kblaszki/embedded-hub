# Button cap

## Basic information

- Name: a yellow cap for a push button.
- Model: a plastic cap from the ESP32 kit, for `pushbutton-tactile`.
- Type: mechanical part.
- Use: a larger pressing surface, and a color that tells the buttons apart.
- How it works: it has no contacts. It sits on the tactile button's plunger. The circuit does not change.
- Manufacturer: a kit part.

## Technical specification

| Parameter | Value |
| --- | --- |
| Interface | none |
| Mount | a press fit on the `pushbutton-tactile` plunger |
| Electrical | none |

## Construction and pinout

No pins. The hole underneath fits the square plunger.

## How it works, step by step

1. You press the cap onto the button.
2. Pressing the cap presses the plunger.

## Wiring

The wiring stays with `pushbutton-tactile`.

Wiring and schematic: [lesson 03](/en/components/03-button-input-pullup/).

## Sample code

No code.

The click under your finger is deeper. If the cap falls off, the plunger is too small or the cap belongs to another button.

## Limitations and problems

- It does not turn the button into a different signal.
- A crooked cap jams the plunger.

## Applications

- Color-coding several buttons on a board.

## Sources

- Lesson in this repository: [lesson 03](/en/components/03-button-input-pullup/).
