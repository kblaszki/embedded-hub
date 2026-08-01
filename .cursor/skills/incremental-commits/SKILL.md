---
name: incremental-commits
description: >-
  Documents the fragment-commit procedure used by default in this repo via the
  alwaysApply incremental-commits rule. Use when refreshing the workflow during
  long multi-step tasks, or when the user mentions incremental/fragment commits.
---

# Incremental commits

**Default in this repo:** the always-applied rule `.cursor/rules/incremental-commits.mdc` grants standing permission to commit after each major coherent fragment. That overrides “commit only when asked” for embedded-hub only.

This skill is the detailed procedure reference for long sessions; follow the same hard rules as the rule file.

## Fragment = one logical topic

Good fragments:

- One new skill + its template mentions
- Docs for one project (or a small contiguous group such as 00–04)
- One bilingual lesson pair (`en/` + `pl/` same `NN-kebab`)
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
- Do not commit WIP the agent did not introduce
- If the user says “don’t commit,” respect that for the rest of the session

## Wokwi previews

When regenerating `schematics/preview.png` is the task, commit those PNGs as their own fragment. Do not mix them with unrelated code or docs.

## End of session

If several fragments remain uncommitted, finish with one last fragment commit (or ask the user how to split)—do not leave a large mixed WIP.
