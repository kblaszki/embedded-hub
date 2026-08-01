---
name: expand-component-lesson
description: >-
  Expands an existing bilingual lessons/components lesson (en and pl by default)
  with missing sections or content the user requests. Use when the user runs
  /expand-component-lesson, points at a component lesson, and describes gaps.
---

# Expand component lesson

Catalogs: **`lessons/components/en/`** and **`lessons/components/pl/`**. Templates: locale `LESSON_TEMPLATE.md` files. Do not edit `lessons/kit-01-uno/`.

## Inputs

- Lesson path or `NN-kebab` (either locale is fine)
- What is missing / which optional sections to add

## Default behavior

Apply the **same** expansion to **both** `en/NN-….md` and `pl/NN-….md`.

Only skip a locale if the user explicitly says **EN only** or **PL only**.

## Steps

1. Resolve sibling path (`en/` ↔ `pl/` same filename).
2. Read both files + the matching locale templates.
3. Patch requested gaps in both; keep Success criteria / Kryteria sukcesu aligned.
4. Keep ids, APIs, pins, and code sketches in English; translate new prose for PL.
5. If Status becomes complete, set `Ready` in both and sync both README progress tables if needed.
6. Preserve cross-locale footers.

## Do not

- Leave one locale stale after expanding the other (unless EN/PL only was requested)
- Rewrite the whole lesson when a section tweak suffices
- Create new lesson files (use [author-component-lesson](../author-component-lesson/SKILL.md))
- Scaffold `projects/` unless asked

## Related skills

- [author-component-lesson](../author-component-lesson/SKILL.md)
- [propose-component-lessons](../propose-component-lessons/SKILL.md)
