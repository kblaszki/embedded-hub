# Wiring — 11-ir-stepper

## Pin map (matches `11-ir-stepper.ino` and Wokwi)

### IR receiver

| Arduino | Receiver | Function |
|---------|----------|----------|
| 5V | VCC | Power |
| GND | GND | Ground |
| D3 | OUT | Decoded IR data into `IR_PIN` |

### Stepper via ULN2003 (kit)

| Arduino | ULN2003 | Motor |
|---------|---------|-------|
| D4 | IN1 | Coil phase 1 |
| D5 | IN2 | Coil phase 2 |
| D6 | IN3 | Coil phase 3 |
| D7 | IN4 | Coil phase 4 |
| — | Motor connector | 28BYJ-48 plug (keyed) |
| 5V / Vin per kit | VCC / Vm | Driver logic / motor supply |
| GND | GND | Common ground with Uno |

### Wokwi note

The simulation uses `wokwi-stepper-motor` with coils `A+`, `A-`, `B+`, `B-` on D4–D7. That stands in for “ULN2003 + 28BYJ-48” electrically for learning; follow the ULN2003 table on hardware.

## IR command map (sketch)

| Remote intent | Command byte | Motor action |
|---------------|--------------|--------------|
| Forward button | `0x45` | `+STEPS_PER_COMMAND` |
| Backward button | `0x46` | `-STEPS_PER_COMMAND` |
| Any other | (printed on Serial) | `+STEPS_PER_COMMAND / 2` |

Codes depend on the remote protocol/layout. Use Serial Monitor to discover your kit remote’s values, then edit the `switch` in the sketch.

## Diagram

See [schematics/preview.png](../schematics/preview.png). Simulation: [WOKWI.md](../../../WOKWI.md).

## Notes

- Share **GND** between Uno, IR module, and ULN2003.
- Keep IR receiver facing the remote; ambient IR (sunlight) can cause noise.
- If the motor jitters or hums, check IN1–IN4 order against the `Stepper` constructor argument order.
