# Lesson NN — Title

| Field | Value |
|-------|-------|
| **Stage** | Fundamentals \| Inputs \| Outputs \| Displays \| Sensors \| Buses \| Motion \| Wireless \| Integration |
| **Status** | Planned \| Draft \| Ready |
| **Parts focus** | `parts.yaml` id(s) this lesson teaches |

## Goal

One clear outcome in 1–2 sentences (what you can do when finished).

## Success criteria

- [ ] You can … (observable, checkable)
- [ ] You can …
- [ ] You can …

## Parts

| Qty | Name | `parts.yaml` id |
|-----|------|-----------------|
| 1 | — | `id` |

Use only `status: owned` ids from [inventory/parts.yaml](../../../inventory/parts.yaml) unless the lesson explicitly notes a wishlist item.

## Prerequisites

- None, or link to earlier lessons in this track (e.g. [01-…](01-….md)).
- Do **not** require [kit-01-uno](../../kit-01-uno/) lessons.

## Concepts

Theory at the depth needed for this component: what the part does, electrical role, MCU API if any.

## Wiring

| MCU / rail | Part pin | Notes |
|------------|----------|-------|
| — | — | — |

Voltage, polarity, common anode/cathode, and pull-up/pull-down notes belong here.

## Minimal sketch

Short, complete-enough Arduino sketch (or “no firmware — physical only”). Prefer Uno 5 V unless the lesson is ESP32-specific.

```cpp
void setup() {
  // …
}

void loop() {
  // …
}
```

## Common mistakes

- Trap 1 and how to spot it
- Trap 2

## Verify

How to confirm it works: expected LED/Serial behavior, multimeter check, or “feel” for motors.

## Next

1. Natural follow-on lesson (title + why)
2. Optional second follow-on
3. Optional third

---

## Optional expansions

Add only when useful. Author/expand skills may insert these sections.

### Safety

Motors, coils, 3.3 V vs 5 V, current limits, heatsinking.

### Measurements

Ohm’s law, expected currents/voltages, how to measure with a multimeter.

### Library notes

Library name, install source (Library Manager / URL), key APIs used in this lesson.

### Board variants

Uno vs ESP32 pin / voltage differences for the same wiring idea.

### Soldering

When a soldered joint or header helps; keep optional for early lessons.

### 3D print

Mount / enclosure ideas that help this component in a robot or station.

### Combo ideas

Other owned parts this pairs with well (ids + one-line idea).

### Capstone hooks

How this skill shows up in a weather station, RC car, or robot.

### See also

Optional link to an existing [projects/NN-name](../../../projects/) for extra practice. Never required; never point at kit-01 as a prerequisite.

---

**Also available in:** [Polish](../pl/NN-title.md) (replace with real sibling path when authoring).
