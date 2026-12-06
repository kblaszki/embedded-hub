---
name: note-diagrams
description: >-
  Draws inventory note SVGs for part construction and pinout
  (inventory/notes/images/*-pinout.svg) and the wiring schematic
  (*-wiring.svg). Use when the user asks for a pinout, a wiring diagram,
  "budowa i pinout", "schemat podłączenia", overlapping pin labels, or to
  add or fix those figures on an inventory note.
---

# Note pinout and wiring diagrams

One drawing serves both locales. Captions, titles, and `<desc>` are English. Polish and English notes only change the `alt` text.

Files:

- `inventory/notes/images/{id}-pinout.svg` — construction and pinout
- `inventory/notes/images/{id}-wiring.svg` — wiring schematic

`{id}` is an existing id in `inventory/parts.yaml`. Do not invent one.

After editing a wiring SVG, run:

```bash
python3 .cursor/skills/note-diagrams/scripts/check-wire-lanes.py path/to.svg
```

The checker exits non-zero when two wires share a collinear run.

## Both figures

- Draw the real part: its color, its outline, and pins on the edges where they are on the physical part.
- Label every pin. The number of pins on the drawing matches the part. Never collapse a range (`D2–D9`, "pin 8 and pin 13").
- A small extra detail is welcome when it makes the part recognizable: grille, dome, digit segments, heatsink, key caps, notch, coin cell.
- Palette: background `#f4f6f8`, body text `#1c2430`, caption `#5c6770` (sans-serif, 13px, centered near the bottom), pin metal `#d5dbe3` with stroke `#7e8b99`.
- 5 V is `#c0392b`, GND is `#1c2430`, 3.3 V is `#e67e22`. Signal wires, in order, use `#1e7a46`, `#1d5c99`, `#b86e00`, `#6b3fa0`, `#0f766e`, `#9d174d`, `#b45309`, `#1e40af`.

## Pinout

Show the part alone, large enough to read every pin label. A DIP notch or dot sits at pin 1; left side counts down, right side counts up. A 7-segment display is the front view with the decimal point at the lower right.

## Close pins

Labels never overlap, and a label never sits on a pin or on a wire. When the pins are closer than the words, do not center the words on the pins.

On a pinout, fan the labels into free space and connect each with its own leader in that wire's color (about 1.6 px, round caps). The side labels sit on one line; the middle label sits lower so its straight leader clears them. The function name (`GND`, `+5V`, `SIG`) is 14 px bold in the wire color. The wire color name (`brown`, `red`, `orange`) is 11 px `#5c6770` directly under it. See [servo-sg90-pinout.svg](../../../inventory/notes/images/servo-sg90-pinout.svg).

On a wiring diagram, the lanes already fill the space under the connector. Put a column beside the part instead of another set of leaders: a 16×8 chip in the wire color, then the function name. The chips are in the same order as the physical wires. See [servo-sg90-wiring.svg](../../../inventory/notes/images/servo-sg90-wiring.svg).

## Wiring schematic

Uno, when present, is a top view with USB on the left. Board fill `#1d4f91`, stroke `#0f2f5c`. Digital header along the top, left to right: D0–D13, GND, AREF. Power header along the bottom, left to right: IOREF, RESET, 3.3V, 5V, GND, GND, VIN, A0–A5. Used-pin names sit inside the board in `#dbeafe`, 9px.

### Wires

Each net is one `<path>`. Two wires never share a line segment. A few pixels on a shared header pin, where two nets really do meet, is the only exception.

- Give every wire its own lane, at least 28 px from the next lane.
- The last segment enters one pin only, along that pin's axis.
- A wire may cross another only at a right angle. Draw the lower wire first. Draw the crossing wire after it, twice: a `#f4f6f8` halo about 8 px wide, then the colored stroke at 3.4 px with round caps. The halo is what makes the lower wire look broken.
- Do not run a lane through the Uno or through the part. Keep the lane on the outside of the pin it enters.
- A series resistor is a 40×10 tan body (`#f3e6c8`, stroke `#a89070`) with three bands, sitting on that wire's own lane.

The wiring must name the same pins as the note's wiring table.

## Checklist

- [ ] Shape, color, and pin positions match the real part
- [ ] Every pin is labeled; nothing is merged into a range
- [ ] Labels do not overlap each other, a pin, or a wire
- [ ] Each wire has its own lane and enters only its own pin
- [ ] Crossings are perpendicular, with the halo on the upper wire
- [ ] `check-wire-lanes.py` prints `ok` for every wiring SVG you touched
- [ ] Caption is English and matches the note table
