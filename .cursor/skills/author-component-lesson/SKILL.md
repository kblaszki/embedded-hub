---
name: author-component-lesson
description: >-
  Creates a new bilingual component lesson under lessons/components/en and
  lessons/components/pl from a component or behavior description. Use when the
  user runs /author-component-lesson or asks to write a component mastery lesson.
---

# Author component lesson

Always write **both** locales:

- English: [lessons/components/en/](../../../lessons/components/en/) + [LESSON_TEMPLATE.md](../../../lessons/components/en/LESSON_TEMPLATE.md)
- Polish: [lessons/components/pl/](../../../lessons/components/pl/) + [LESSON_TEMPLATE.md](../../../lessons/components/pl/LESSON_TEMPLATE.md)

Same `NN-kebab-name.md` in both. Do not edit `lessons/kit-01-uno/`.

## Language rules

| Keep in English (both files) | Locale prose |
|------------------------------|--------------|
| Filename, `parts.yaml` ids | Goal / Cel, Concepts, mistakes, Verify, Next |
| Arduino APIs, pin labels | Section headings per locale template |
| Code (English comments) | PL: natural Polish explanations; keep **Stage** field as English key; add **Etap (PL)** in Polish file |

If the user describes the lesson in Polish, still produce full EN + PL.

## Inputs

- Component name / `parts.yaml` id / behavior
- Optional: stage, expansions to include

## Steps

1. Read both templates and both progress tables (`en/README.md`, `pl/README.md`).
2. Map Materials to owned ids in [parts.yaml](../../../inventory/parts.yaml).
3. Next ordinal: max `NN` in **either** tree + 1; one kebab name for both files.
4. Write full required sections in **en/** then matching depth in **pl/** (not a stub).
5. Cross-link footers: EN → `../pl/NN-….md`, PL → `../en/NN-….md`.
6. Fix relative paths (`../../../inventory`, `../../../projects`, `../../kit-01-uno` only as “do not require”).
7. Update **both** Progress / Postęp tables.
8. Match tone of existing Ready lessons 01–03 in each locale.

## Do not

- Create only one locale
- Create `projects/NN-*` unless the user asks in the same request
- Require kit-01 lessons
- Invent part ids

## Related skills

- [propose-component-lessons](../propose-component-lessons/SKILL.md)
- [expand-component-lesson](../expand-component-lesson/SKILL.md)
