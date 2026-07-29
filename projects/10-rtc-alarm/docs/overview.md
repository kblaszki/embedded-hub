# Overview — 10-rtc-alarm

## Summary

The sketch reads wall-clock time from an RTC chip each half-second and turns on the pin-13 LED when hour/minute/second match alarm constants. Use it to learn “keep time off the MCU” and a simple scheduled output.

## Signal flow

```mermaid
flowchart LR
  crystal[RTC crystal and battery] --> chip[RTC chip]
  chip --> bus["I2C SDA SCL"]
  bus --> now["RTClib rtc.now"]
  now --> cmp["compare ALARM_H M S"]
  cmp --> led["D13 LED"]
```

**Simulation vs kit:** this repo’s sketch and Wokwi diagram use **DS1307 over I2C** (`RTC_DS1307`, pins A4/A5). Many TENSTAR kits ship **DS1302** (CLK/DAT/RST, different library). Same *idea* (read time → compare → LED); different wiring and API on real DS1302 hardware.

## Behavior

1. `setup`: configure LED pin; `rtc.begin()`; if the chip is not running, set time from compile `DateTime(F(__DATE__), F(__TIME__))`.
2. `loop`: read `now`; if it equals the alarm triple, LED on, else off; print `H:M:S` on Serial; `delay(500)`.

Alarm is active only during the matching second (LED blinks one second at the alarm instant unless you change the compare logic).

## Configuration

| Constant | Default | Purpose |
|----------|---------|---------|
| `ALARM_LED_PIN` | 13 | Alarm indicator (Uno built-in LED also on 13) |
| `ALARM_HOUR` | 12 | Alarm hour (24 h) |
| `ALARM_MINUTE` | 0 | Alarm minute |
| `ALARM_SECOND` | 0 | Alarm second |

Edit these at the top of `10-rtc-alarm.ino`, then re-upload. To test quickly, set the alarm a minute ahead of the RTC’s current Serial printout.

## Related lesson

[Lesson 18 — RTC alarm](../../lessons/kit-01-uno/18-rtc-alarm.md)
