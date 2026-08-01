---
name: project-docs-beginner
description: >-
  Writes and reviews beginner-friendly project docs (overview/hardware/wiring)
  with required Signal flow Mermaid diagrams. Use when creating or updating
  projects/*/docs, project READMEs, or auditing documentation depth for beginners.
---

# Project docs for beginners

Docs must answer **what comes from where**: signal → part → pin → constant/library.
English only. Prefer depth like `projects/04-shift-register/docs/` plus Mermaid.

## When to use

- Writing or rewriting `docs/overview.md`, `docs/hardware.md`, `docs/wiring.md`
- Scaffolding docs via `new-embedded-project`
- User asks for clearer beginner explanations or signal-flow diagrams

## Required sections

### overview.md

1. **Summary**
2. **Signal flow** — Mermaid diagram (see below) + 1–2 sentences naming sketch constants/APIs
3. **Behavior** — setup/loop or per `DEMO`/`MODE`
4. **Configuration** — table matching `.ino` constants
5. **Related lesson** — when mapped to `lessons/kit-01-uno/`

### hardware.md

1. **Board**
2. **Components** — Role column (why the part exists), not qty only
3. **Why these pins** — PWM / I2C / SPI / any GPIO
4. **Libraries** — name, source, one-line role

### wiring.md

1. **Pin map** (complete)
2. **Mode-specific wiring** when multiple modes share a sketch
3. **Diagram** link to `schematics/preview.png`
4. **Notes** — polarity, 3.3 V, kit vs Wokwi, power

### README

Keep quick start short. Add: read overview first if new. Link Documentation trio.

## Mermaid for Signal flow (required)

Use a fenced `mermaid` block inside **Signal flow**. Prefer `flowchart LR` or `flowchart TD`.

Rules (GitHub-safe):

- Node IDs: camelCase / no spaces
- Labels with special chars: `id["Label with pins"]`
- No spaces in edge labels with parentheses unless quoted
- Do not use `click` or custom colors/styles

Trivial boards (e.g. onboard LED only) still get a short flowchart (2–3 nodes).

Example:

```mermaid
flowchart LR
  unoPins["Uno D8 D9 D10"] --> sr595[74HC595]
  sr595 --> segs["Segments A-G DP"]
  digPins["Uno D2-D5"] --> digs[DIG1-DIG4]
  segs --> display[4digitDisplay]
  digs --> display
```

After the diagram, add prose: where the glyph/command/value comes from in code.

Templates: [project-template.md](../new-embedded-project/project-template.md).

## Agent validation checklist

Before finishing docs work:

- [ ] `## Signal flow` present and contains ` ```mermaid `
- [ ] `## Why these pins` in hardware
- [ ] Wiring has a full pin map (and per-mode sections if needed)
- [ ] Configuration constants match the `.ino`
- [ ] README points beginners to overview
- [ ] Run `npm run validate-project-docs` when available

## Commits

Commit each coherent docs fragment by default (e.g. one project’s docs trio) after it passes the checklist — see `.cursor/rules/incremental-commits.mdc`.
