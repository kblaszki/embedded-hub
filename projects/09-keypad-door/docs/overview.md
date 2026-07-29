# Overview — 09-keypad-door

## Summary

A 4×4 membrane keypad collects a passcode. After four digits (or `#` to submit early), the sketch compares the entry to `SECRET_PIN` and shows green (granted) or red (denied) on a common-cathode RGB LED. Lesson 17.

## Signal flow

```mermaid
flowchart LR
  press[Key press] --> matrix[Keypad scan]
  matrix --> ch["char 0-9 A-D star hash"]
  ch --> buf["entered buffer"]
  buf --> cmp["strcmp SECRET_PIN"]
  cmp --> rgb["PWM D9 D10 D11"]
```

**Matrix idea:** the library drives one row at a time and reads columns (or the reverse). You do not wire one GPIO per key — 8 wires cover 16 keys.

## Behavior

1. `setup`: configure RGB pins; clear LED.
2. `loop`: `keypad.getKey()`; ignore idle.
3. Digits append to `entered` (max 4). `*` clears. `#` or 4th digit runs `checkPin()`.
4. Match → green flash; mismatch → red flash; then clear entry.

Default secret: `"1234"` (change in the sketch).

## Configuration

| Symbol | Default | Purpose |
|--------|---------|---------|
| `SECRET_PIN` | `"1234"` | Passcode string |
| `rowPins` | 4, 5, 6, 7 | Keypad R1–R4 |
| `colPins` | 2, 3, 8, 12 | Keypad C1–C4 |
| `RGB_R/G/B_PIN` | 9, 10, 11 | PWM color channels |

## Related lesson

[Lesson 17 — Keypad + RGB](../../lessons/kit-01-uno/17-keypad-rgb.md)
