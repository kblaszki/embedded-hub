# Overview — 05-four-digit-7seg

## Summary

Extends [04-shift-register](../04-shift-register/) with a 4-digit multiplexed 7-segment display driven by the 74HC595.

## Behavior

Cycles **HALO**, **0000**, and **EEEE** on the 4-digit display. Each message is shown for three seconds while characters scroll left every 600 ms. Digits are multiplexed with segment data on the 74HC595 and digit select on pins D2–D5.

## Configuration

| Constant | Default | Purpose |
|----------|---------|---------|
| `DATA_PIN` | 8 | 74HC595 DS |
| `LATCH_PIN` | 9 | 74HC595 STCP |
| `CLOCK_PIN` | 10 | 74HC595 SHCP |
| `DIGIT_PINS` | 2–5 | DIG1–DIG4 (left to right) |
| `MESSAGE_HOLD_MS` | 3000 | Time per message |
| `SCROLL_STEP_MS` | 600 | Left-scroll interval |
