# Categories Implementation Plan

> **For agentic workers:** implement this plan with subagent-driven-development or executing-plans.

**Goal:** Every expense carries a category, and `tally list` can filter by it and total per category, with old files read as they are.
**Spec:** `docs/dgpowers/specs/2026-11-13-categories-design.md`

## Task Graph

| Wave | Tasks | Needs |
|------|-------|-------|
| 1 | Task 1 | nothing |

One task: the whole change is a field, a helper and a few CLI flags across
three small files. Splitting it would cost more in hand-offs than it saves.

## Commands

| Command | Run when | Tasks |
|---------|----------|-------|

None: no codegen, migrations or builds.

## Review Focus

- An old file with no `category` key, then `add --category food` → the old rows come back as `uncategorized` and the file now holds `category` on every row, old ones included.
- `--category "  Food "` or `--category ""` → stored as `food` / `uncategorized`.
- `list --category Food` with no matching expense → prints nothing, exit 0.
- `list --by-category` on an empty or missing file → prints nothing, exit 0.
- A category longer than 12 characters in `--by-category` → the line is not cut; the amount simply starts later.
- Existing tests that assert the old `add` and `list` output → updated to the new formats, not deleted.

## Open Questions

- **R9's rule and example disagree.** "Name left-aligned in 12 columns, then the amount right-aligned in 8" gives `food` + 8 spaces + `   25.00` (20 characters), but the example `food        25.00` has the amount flush after column 12 (17 characters). The plan follows the written rule (12 + 8, no separator), because it states exact widths and matches how `list` already right-aligns amounts in 8. If the example is the intended output, the change is the amount's width in Task 1.

---

### Task 1: Categories in the model, the file and the CLI

**Depends on:** none

**Spec:** R1, R2, R3, R4, R5, R6, R7, R8, R9, R10, R11

**Outcome:** `Expense` has a `category` that defaults to `uncategorized`; old files load unchanged and are written back with the key; `add --category`, `list --category` and `list --by-category` work as the spec shows; the README documents both flags; the full test suite passes.

**Decisions:**
- B1: `add` without `--category` → stored as `uncategorized`, and the confirmation line still shows it: `added 12.50 Coffee beans [uncategorized]`.
- B2: `list` line layout → the existing line, then two spaces, then `[category]`; the description is not padded.
- B3: `--by-category` amount → the sum of the category's `amount_cents`, printed with `format_amount`.
- B4: `--by-category` sort → plain string order of the stored category names.
- B5: `--category` and `--by-category` together → argparse's usage error on stderr, exit 2, nothing on stdout.
- B6: categories read from the file → taken as stored, not re-normalized on load; R8 compares the stored value to `normalize_category(NAME)`.
- B7: a category name longer than 12 characters in `--by-category` → printed whole, never truncated.
