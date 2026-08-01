---
name: propose-component-lessons
description: >-
  Analyzes lessons/components/en and pl plus inventory/parts.yaml, then proposes
  the next bilingual component-mastery lessons. Use when the user runs
  /propose-component-lessons, asks what component lesson to write next, or wants
  a plan for the components track.
---

# Propose component lessons

Hardcoded catalogs: **`lessons/components/en/`** and **`lessons/components/pl/`**. Hub: [lessons/components/README.md](../../../lessons/components/README.md). Do not use `lessons/kit-01-uno/` as source of truth. Proposals are bilingual (EN + PL titles); one `NN-kebab` covers both files.

## When invoked

1. Read hub README and both locale READMEs (`en/`, `pl/`).
2. List `NN-*.md` in **both** trees (skip `LESSON_TEMPLATE.md` / `README.md`).
3. **Flag gaps:** any filename present in only one locale.
4. Collect covered **`parts.yaml` ids** primarily from `en/` Parts tables (PL should match).
5. Read [inventory/parts.yaml](../../../inventory/parts.yaml) — prefer `status: owned`.
6. Diff uncovered owned parts / skills vs curriculum stages.

## Proposal rules

- Suggest **3–7** next lessons, ordered by stage (Fundamentals → … → Integration).
- Prefer gaps that unlock Motion, Wireless, Integration.
- Each item is **one** ordinal + kebab name that will be authored in **both** locales.
- Include **Title (EN)** and **Title (PL)**.
- Do not scaffold `projects/` here.
- Next ordinal: max existing `NN` across either tree + 1.

## Output format

```markdown
## Coverage snapshot

- Ready lessons (shared filenames): …
- Locale sync issues: … (or none)
- Stages with content: …
- Example uncovered owned parts: `id`, …

## Proposed next lessons

### NN-kebab-name

- **Title (EN):** …
- **Title (PL):** …
- **Stage:** … (English key; PL label optional)
- **Parts:** `id`, …
- **Prerequisites:** NN-… (or none)
- **Why now:** one sentence
- **Unlocks:** …

(repeat)
```

End with: “Approve any item and run `/author-component-lesson` (writes en + pl).”

## Related skills

- [author-component-lesson](../author-component-lesson/SKILL.md)
- [expand-component-lesson](../expand-component-lesson/SKILL.md)
- [suggest-embedded-projects](../suggest-embedded-projects/SKILL.md)
