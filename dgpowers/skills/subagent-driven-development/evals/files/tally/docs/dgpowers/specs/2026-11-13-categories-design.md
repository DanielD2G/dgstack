# Categories for expenses

Status: approved on 2026-11-13.

## Intent

A flat list of expenses stops being useful after a month: people want to
know how much went to food versus transport. We want each expense to
carry a category, and `list` to filter and total by it.

## Goals, non-goals, anti-goals

- Goal: every expense has a category; old files without one keep
  working.
- Goal: `tally list --category food` shows only that category;
  `tally list --by-category` shows a total per category.
- Non-goal: a fixed list of categories, renaming, budgets.
- Anti-goal: a migration step the person has to run. Old files are read
  as they are.

## Approaches

1. **A `category` field on `Expense`, defaulted when missing** (picked):
   one field, read with a default, written always.
2. A separate `categories.json` mapping descriptions to categories:
   keeps the model untouched but splits the truth across two files.
3. Tags (many per expense): more flexible than anyone asked for.

## Design

Requirements are numbered R1, R2, ... so the plan and the tests can name them.

**Model** (`tally/models.py`):

- **R1:** `Expense` gets a fourth field, `category: str = "uncategorized"`.
- **R2:** New `normalize_category(text) -> str`: strips, lowercases, and turns
  an empty string into `"uncategorized"`.

**Store** (`tally/store.py`):

- **R3:** `load` reads `category` from each row, using `"uncategorized"` when
  the key is missing (old files).
- **R4:** `save` always writes `category`.
- **R5:** The key order in the file is `date`, `amount_cents`, `description`,
  `category`.

**CLI** (`tally/cli.py`):

- **R6:** `add` gets an optional `--category`; the value goes through
  `normalize_category`. Its confirmation line becomes
  `added 12.50 Coffee beans [food]`.
- **R7:** `list` prints the category as a last column:
  `2026-11-02     12.50  Coffee beans  [food]`.
- **R8:** `list --category NAME` shows only expenses whose category equals
  `normalize_category(NAME)`.
- **R9:** `list --by-category` prints one line per category, sorted by name:
  `food        25.00`, the name left-aligned in 12 columns, then the
  amount right-aligned in 8.
- **R10:** `--category` and `--by-category` together: argparse error, exit 2.

- **R11:** the README shows `--category` and `--by-category`.

## UI map

No front-end changes.

## Left to the builder

Whether the per-category totals live in `cli.py` or a small helper.
