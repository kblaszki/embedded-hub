---
name: suggest-embedded-projects
description: Suggests next embedded learning projects from inventory/parts.yaml and existing projects in this repo. Use when the user asks what to build next, project ideas, learning path, or which parts to use.
---

# Suggest Embedded Projects

## Before proposing anything

1. Read [inventory/parts.yaml](../../inventory/parts.yaml). Suggest projects buildable with `status: owned` parts. If an idea needs `planned` or `wishlist` parts, name them.
2. List existing [projects/](../../projects/). Do not duplicate topics already covered (see [inventory/README.md](../../inventory/README.md#projects-already-in-this-repo)).
3. Match board voltage and interfaces the user actually has (Uno is 5 V).

## Output format

Propose **3–5 ideas**, easier first. The next ordinal is the highest `NN` under `projects/` plus one, zero-padded.

```markdown
### NN-short-name — Title

- **Parts used:** inventory ids
- **New skills:** one new technique this project teaches
- **Why now:** one sentence after the latest existing project
- **Wokwi:** yes/no
```

## If inventory is incomplete

Tell the user which `parts.yaml` fields to fill (`qty` and `status`) and mark generic ideas with **requires:** part name.

## Creating a chosen project

When the user picks an idea, use the `new-embedded-project` skill to scaffold `projects/NN-name/`.
