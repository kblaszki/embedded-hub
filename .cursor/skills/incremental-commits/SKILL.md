---
name: incremental-commits
description: >-
  Creates a git commit after each coherent work fragment during multi-step
  tasks. Use when the user asks for incremental commits, fragment commits, or
  to use this skill while implementing a multi-step plan.
---

# Incremental commits

When this skill is **active** for the session, treat it as explicit permission to commit after each major coherent fragment. That overrides the default “commit only when asked” rule for this session only.

## When to use

- User says “use incremental-commits”, “commit in fragments”, or similar
- A plan explicitly requires committing after each fragment
- Long multi-step work where readable history matters

## Fragment = one logical topic

Good fragments:

- One new skill + its template mentions
- Docs for one project (or a small contiguous group such as 00–04)
- One validator script + npm script
- One cleanup (e.g. remove dead scripts)

Do **not** mix unrelated themes in one commit (e.g. skill + project 12 wiring fix).

## After each fragment

1. Run in parallel: `git status`, `git diff` (staged + unstaged), `git log -5 --oneline`
2. Stage only files for this fragment
3. Commit with a short “why” message (repo style). On Windows PowerShell:

```powershell
git commit -m @"
Short subject explaining why.

"@
```

On bash / Git Bash:

```bash
git commit -m "$(cat <<'EOF'
Short subject explaining why.

EOF
)"
```

4. Confirm briefly to the user: short hash + subject (from `git log -1 --oneline`)

## Hard rules

- **Never** push unless the user separately asks
- **Never** amend unless the user’s commit rules for amend are fully met
- **Never** `--no-verify` / skip hooks
- **Never** update git config
- **Never** commit secrets (`.env`, credentials, `secrets.h`)
- Empty commits: skip if nothing changed

## End of session

If several fragments remain uncommitted, finish with one last fragment commit (or ask the user how to split)—do not leave a large mixed WIP if this skill was requested.
