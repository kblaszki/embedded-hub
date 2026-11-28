---
name: new-embedded-project
description: Scaffolds a new numbered embedded project under projects/ with sketch, README, and docs. Use when the user asks to create a new Arduino, ESP32, or robotics project in this repo.
---

# New Embedded Project

## Workflow

### 1. Determine next ordinal

List `projects/` and find the highest `NN` prefix. Increment by one, zero-padded to two digits.

Example: if `00-blink` and `01-sensor` exist, next is `02`.

### 2. Create directory structure

```
projects/NN-name/
├── NN-name.ino
├── README.md
└── docs/
    ├── overview.md
    ├── hardware.md
    └── wiring.md
```

Folder name and `.ino` filename must both be `NN-name`. Add `diagram.json`, `wokwi.toml`, and `schematics/` only when the user wants a Wokwi simulation.

### 3. Fill files from templates

Use [project-template.md](project-template.md) for README and docs. Replace `NN`, `name`, `Title`, `Board`, and `Description`.

Docs must answer what signal, which part, which pin, and which constant or library. Follow the docs checklist in `project-template.md` and the `project-docs-beginner` skill (Signal flow Mermaid, component roles, Why these pins, full pin map). Do not leave stub tables.

Minimal `.ino` stub:

```cpp
// See docs/overview.md for signal flow and configuration.
void setup() {
  // TODO: initialize hardware
}

void loop() {
  // TODO: main loop
}
```

Add `lib/`, `photos/`, or `docs/troubleshooting.md` only when the user asks for them.

### 4. Update root README

Add a row to the project table in the root [README.md](../../README.md), sorted by ordinal:

```markdown
| NN | [NN-name](projects/NN-name/) | Board | Description |
```

## Additional resources

- Full copy-paste templates: [project-template.md](project-template.md)
- Repo conventions: [.cursor/rules/repo-conventions.mdc](../rules/repo-conventions.mdc)
