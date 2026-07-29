# Overview — 12-rfid-servo

## Summary

An MFRC522 RFID reader identifies a tag’s UID. The sketch maps the first UID byte to a servo angle so different tags “open” to different positions. Lesson 20 — SPI peripheral + actuator.

## Signal flow

```mermaid
flowchart LR
  tag[RFID tag] --> ant[RC522 antenna]
  ant --> spi["SPI MOSI MISO SCK SS RST"]
  spi --> lib[MFRC522]
  lib --> uid["uid.uidByte 0"]
  uid --> angle["map to 15-165 deg"]
  angle --> servo["Servo.write D9"]
```

**Where the angle comes from:** only the first UID byte (`uidByte[0]`), not a full whitelist. That keeps the demo short; real access control would compare the whole UID to an allow-list.

## Behavior

1. `setup`: Serial, attach servo, `SPI.begin()`, `mfrc522.PCD_Init()`.
2. `loop`: wait for a new card; read serial; compute angle; move servo; print UID and angle; halt card; short delay.

## Configuration

| Constant | Default | Purpose |
|----------|---------|---------|
| `SERVO_PIN` | 9 | Servo signal (PWM-capable) |
| `SS_PIN` | 10 | SPI chip select (SDA on many RC522 boards) |
| `RST_PIN` | 8 | RC522 reset |

Hardware SPI data pins on Uno are fixed: **11 MOSI, 12 MISO, 13 SCK**.

## Related lesson

[Lesson 20 — RFID + servo](../../lessons/kit-01-uno/20-rfid-servo.md)
