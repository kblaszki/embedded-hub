# Overview — 05-four-digit-7seg

## Summary

Extends [04-shift-register](../04-shift-register/) by driving a **4-digit** common-cathode 7-segment display. Segment patterns still come from the 74HC595; each digit’s common cathode is selected in turn on D2–D5 so all four digits appear lit at once (persistence of vision).

## Signal flow

```mermaid
flowchart LR
  unoPins["Uno D8 D9 D10"] --> sr595[74HC595]
  sr595 --> segs["Segments A-G DP"]
  digPins["Uno D2-D5"] --> digs[DIG1-DIG4]
  segs --> display[4digitDisplay]
  digs --> display
```

Firmware blanks digits, latches one segment pattern, then enables one DIG briefly (common cathode: DIG LOW = on).

**Where the glyph comes from:** bit masks in the sketch (same LSBFIRST `0bABCDEFGX` order as project 04).  
**Where “which digit” comes from:** which of `DIGIT_PINS[]` is driven LOW.

## Behavior

1. Build messages **HALO**, **0000**, **EEEE**.
2. For each message, hold for `MESSAGE_HOLD_MS` while scrolling left every `SCROLL_STEP_MS`.
3. Continuously multiplex digits so the human eye sees a stable 4-character window.

## Configuration

| Constant | Default | Purpose |
|----------|---------|---------|
| `DATA_PIN` | 8 | 74HC595 DS |
| `LATCH_PIN` | 9 | 74HC595 STCP |
| `CLOCK_PIN` | 10 | 74HC595 SHCP |
| `DIGIT_PINS` | 2–5 | DIG1–DIG4 (left → right) |
| `MESSAGE_HOLD_MS` | 3000 | Time per message |
| `SCROLL_STEP_MS` | 600 | Left-scroll interval |

## Related lesson

[Lesson 9 — 74HC595 + 4-digit](../../lessons/kit-01-uno/09-74hc595-4digit-7seg.md)
