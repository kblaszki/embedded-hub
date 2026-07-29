# Overview — 11-ir-stepper

## Summary

An IR remote sends button codes to an IR receiver. The sketch decodes each code and steps a 28BYJ-48 motor forward, backward, or a short nudge. Use this to learn IR receive + stepper driving on separate pins.

## Signal flow

```mermaid
flowchart LR
  remote[IR remote] --> recv["IR receiver OUT D3"]
  recv --> lib[IRremote decode]
  lib --> cmd[command byte]
  cmd --> step["Stepper.step"]
  step --> pins["D4-D7 ULN2003"]
  pins --> motor[Motor shaft]
```

- **Where the command comes from:** `IrReceiver.decodedIRData.command` after `decode()`.
- **Where motion comes from:** `stepper.step(+N)` / `step(-N)` using `STEPPER_PINS`.

## Behavior

1. `setup`: start Serial, set stepper RPM, begin IR receiver on `IR_PIN` with LED feedback.
2. `loop`: if no IR frame, return.
3. Print the command byte in hex (Serial Monitor @ 9600).
4. Switch on the command:
   - `0x45` → step forward `STEPS_PER_COMMAND`
   - `0x46` → step backward
   - any other code → half that many steps forward (easy way to probe unknown buttons)
5. `IrReceiver.resume()` so the next press can be received.

Wokwi: click the on-screen remote (or use the IR remote part) aimed at the receiver.

## Configuration

| Constant | Default | Purpose |
|----------|---------|---------|
| `IR_PIN` | 3 | Digital input from IR receiver OUT |
| `STEPPER_PINS[4]` | 4, 5, 6, 7 | Coil drive lines to ULN2003 IN1–IN4 |
| `STEPS_PER_REV` | 2048 | Full revolution for 28BYJ-48 (typical gearbox) |
| `STEPS_PER_COMMAND` | 128 | Steps per mapped button press |
| `STEPPER_SPEED_RPM` | 10 | Library speed setting |

Change constants at the top of `11-ir-stepper.ino`. If your remote sends different codes, open Serial Monitor, press buttons, and update the `case 0x..` values.

## Related lesson

[Lesson 19 — IR + stepper](../../lessons/kit-01-uno/19-ir-stepper.md)
