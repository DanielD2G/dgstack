# Totals, search and sorting Implementation Plan

> **For agentic workers:** implement this plan with subagent-driven-development or executing-plans.

**Goal:** Add `tally total`, `tally search` and `tally list --sort` so expenses can be summed, found and ranked without opening the file.
**Spec:** docs/dgpowers/specs/2026-12-11-reports-design.md

## Task Graph

| Wave | Tasks | Needs |
|------|-------|-------|
| 1 | Task 1 | nothing |

One task on purpose: the three commands are a few lines each, all in the
same parser and dispatcher, and splitting them would only add merges.

## Commands

| Command | Run when | Tasks |
|---------|----------|-------|

None.

## Review Focus

- `--month 2026-1`, `2026-13`, `2026-00`, `26-11`, `2026-11-05` or an empty value → `error: not a month: '<value>'`, exit 2, with the value echoed as typed.
- `search` TEXT with surrounding spaces, like `" coffee "` → matches as typed, spaces included; only the empty/all-spaces check trims.
- `search` TEXT that starts with a dash, like `-x` → reaches the command as text rather than failing as an unknown option when passed after `--`.
- `search` with accented or non-ASCII letters (`CAFÉ` vs `café`) → case-insensitive for those too.
- `list --sort amount` with ties and with the largest amount first → ties keep stored order (not reversed).
- `total` over a large sum, or a file with expenses outside the month → only the month's expenses count; the sum is printed in the same format as `list`.
- Any of the three commands with a missing `--file` → treated as no expenses, exit 0, nothing created.

## Open Questions

None.

---

### Task 1: total, search and list --sort, with README examples

**Depends on:** none

**Spec:** R1, R2, R3, R4, R5, R6, R7, R8, R9, R10, R11, R12

**Outcome:** `tally total [--month YYYY-MM]`, `tally search TEXT` and `tally list --sort {date,amount}` behave as the spec says, plain `list` and the expenses file are unchanged, and the README shows one example of each.

**Decisions:**
- B1: spec doesn't say whether TEXT is trimmed before matching → it is used exactly as typed; only an empty or all-spaces TEXT is rejected.
- B2: spec doesn't say what the month error echoes → the value exactly as typed, inside single quotes (`'2026-13'`), like the amount error does.
- B3: spec doesn't say how `--sort` is shown in help → choices `date` and `amount`, so any other value is the argparse error of R11.
- B4: spec doesn't say what `search` matches against → the description only, never the date or amount.
- B5: spec doesn't say if `total` and `search` need existing files → a missing file is an empty list, as `store.load` already does; no file is created.
- B6: `--month` values like `2026-1`, `2026-13`, `2026-00`, `26-11`, `2026-11-05` or empty → all take the R4 error; only exactly four digits, a dash and `01` to `12` pass.
- B7: `search` matching of non-ASCII letters → case-insensitive for them too (`CAFÉ` finds `café`).
- B8: `list --sort amount` ties → keep stored order, not reversed.
- B9: `search` TEXT starting with a dash → works when given after `--`.
