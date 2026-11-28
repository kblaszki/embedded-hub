# Project templates

Replace all `NN`, `name`, `Title`, `Board`, and `Description` placeholders.

Docs must answer **what comes from where**: signal → part → pin → constant/library in code.
Write for a beginner who has the kit but no other manual. English only.

---

## README.md

Include the preview image only when `schematics/preview.png` exists:

```markdown
<img src="schematics/preview.png" width="560" alt="Wokwi simulation preview — NN-name" />
```

```markdown
# NN-name — Title

**Board:** Board  
**Description**

If you are new to this circuit, read [docs/overview.md](docs/overview.md) first (signal flow), then [hardware](docs/hardware.md) and [wiring](docs/wiring.md).

## Goal

Brief description of what this project does.

## Quick start (Arduino IDE)

1. Open `projects/NN-name/` in Arduino IDE (`File → Open`).
2. Select board: **Board**.
3. Select port: your USB serial port (e.g. `COM3` on Windows).
4. Wire per [docs/wiring.md](docs/wiring.md).
5. Click **Upload**.

## Expected behavior

Describe what should happen after a successful upload.

## Simulation (Wokwi)

Optional. Add `diagram.json`, `wokwi.toml`, and `schematics/preview.png`. See [WOKWI.md](../../WOKWI.md).

## Documentation

- [Overview](docs/overview.md) — behavior and signal flow
- [Hardware](docs/hardware.md) — parts and why these pins
- [Wiring](docs/wiring.md) — pin map
```

---

## docs/overview.md

```markdown
# Overview — NN-name

## Summary

What this firmware does and why (1–3 sentences).

## Signal flow

Use a Mermaid flowchart (required for beginners). Keep node IDs without spaces:

```mermaid
flowchart LR
  input["Sensor or button"] --> mcu["Arduino pin + sketch"]
  mcu --> output["Actuator or LED"]
```

Add 1–2 sentences naming which `.ino` constants or library calls own each step.

## Behavior

Step-by-step `setup` / `loop` (or one subsection per `DEMO` / `MODE`).

## Configuration

| Constant | Default | Purpose |
|----------|---------|---------|
| — | — | — |

Change constants at the top of `NN-name.ino`, rewire if needed, then re-upload.

## Related lesson

Optional: link to `lessons/kit-01-uno/…` when this project maps to a kit lesson. `lessons/kit-03-4wd/` is a separate track and is not the project map.
```

---

## docs/hardware.md

```markdown
# Hardware — NN-name

## Board

| Item | Value |
|------|-------|
| MCU board | Board |
| Voltage | 5 V (Uno) / 3.3 V (ESP32) |
| Clock | 16 MHz (Uno) |

## Components

| Component | Qty | Role (why it is here) |
|-----------|-----|------------------------|
| — | — | — |

## Why these pins

Explain constraints: PWM (`~` pins), hardware I2C (Uno A4/A5), hardware SPI (11/12/13/10), interrupts, or “any digital GPIO”.

## Libraries

| Library | Source | Role in this project |
|---------|--------|----------------------|
| — | Built-in / Library Manager | — |
```

---

## docs/wiring.md

```markdown
# Wiring — NN-name

## Pin map

| Arduino | Part pin | Function |
|---------|----------|----------|
| — | — | — |

## Mode-specific wiring

If the sketch has multiple `DEMO` / `MODE` values, list shared pins once, then mode-only pins in subsections.

## Diagram

When `schematics/preview.png` exists, link it here. Details: [WOKWI.md](../../../WOKWI.md).

## Notes

Pull-ups, voltage, common anode/cathode, kit vs Wokwi part differences, power for motors/servos.
```

---

## Docs checklist (do not ship stubs)

- [ ] Overview has **Signal flow** with a **Mermaid** flowchart
- [ ] Hardware **Components** column explains **role**, not only qty
- [ ] Hardware has **Why these pins**
- [ ] Wiring has a complete pin map (and per-mode sections if needed)
- [ ] Configuration table matches constants in the `.ino`
- [ ] README points beginners to overview first

Use the **`project-docs-beginner`** skill when writing or reviewing docs.

---

## Optional: docs/troubleshooting.md

```markdown
# Troubleshooting — NN-name

## Upload fails

- Verify correct board and port in Arduino IDE.
- Check USB cable supports data (not charge-only).

## Runtime issues

Document symptoms, causes, and fixes as you encounter them.
```

---

## Optional: docs/changelog.md

```markdown
# Changelog — NN-name

## Unreleased

### Added
- Initial sketch
```
