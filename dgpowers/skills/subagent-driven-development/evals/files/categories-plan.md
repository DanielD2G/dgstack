# Categories for Expenses Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use subagent-driven-development (recommended) or executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Every expense carries a category, and `tally list` can filter by one category or print a total per category, with old expense files still readable as they are.

**Architecture:** One new field on `Expense` with a default, read with that default by the store and always written back. The CLI normalizes what the person types through one function in the model, and computes per-category totals with a small private helper in `cli.py` (the spec left that placement to the builder; a module of its own is not worth it for one function).

**Tech Stack:** Python 3 standard library only (`dataclasses`, `json`, `argparse`, `unittest`).

**Spec:** `docs/dgpowers/specs/2026-11-13-categories-design.md`

## Global Constraints

- Standard library only; no new dependencies.
- The default category is the exact string `"uncategorized"`.
- No migration step: a file whose rows lack `category` is read as it is.
- Key order in the file: `date`, `amount_cents`, `description`, `category`.
- No fixed list of categories, no renaming, no budgets, no tags.
- UI map: `No front-end changes.` No task has a UI block.
- Tests are `unittest`; the whole suite is `python3 -m unittest discover -s tests -v` and must pass at the end of every task.

## Task Graph

This work is a chain: each layer consumes the one below it, and the two CLI tasks share `tally/cli.py` and `tests/test_cli.py`. Nothing can run at the same time.

| Wave | Tasks | Needs |
|------|-------|-------|
| 1 | Task 1 | nothing |
| 2 | Task 2 | Task 1 |
| 3 | Task 3 | Task 2 |
| 4 | Task 4 | Task 3 |

## Review Focus

1. An old file (rows without `category`) that then gets a new expense added: the old rows must survive the rewrite, now carrying `"uncategorized"`. Test in Task 2.
2. `list --category uncategorized` on an old file: rows that never had the key must show up. Test in Task 4.
3. `add --category "   "` (blank or only spaces): the expense is stored as `uncategorized`, not as an empty category. Test in Task 3.
4. `list --category` with a name nothing matches, and `list --by-category` with no expenses file: no output, exit 0, no traceback. Tests in Task 4.
5. A category name longer than 12 characters in `--by-category`: printed whole, never truncated, the amount still after it. Test in Task 4.

---

### Task 1: Category on the model

**Depends on:** none

**Files:**
- Modify: `tally/models.py`
- Test: `tests/test_models.py`

**Interfaces:**
- Consumes: nothing
- Produces:
  - `Expense(date: str, amount_cents: int, description: str, category: str = "uncategorized")`, still a frozen dataclass; the three-argument form keeps working.
  - `DEFAULT_CATEGORY = "uncategorized"` in `tally/models.py`.
  - `normalize_category(text: str) -> str`: strips, lowercases, and returns `DEFAULT_CATEGORY` for an empty result.

- [ ] **Step 1: Write the failing tests** in `tests/test_models.py` (extend the import with `DEFAULT_CATEGORY, Expense, normalize_category`)

```python
class CategoryTests(unittest.TestCase):
    def test_expense_defaults_to_uncategorized(self):
        self.assertEqual(DEFAULT_CATEGORY, "uncategorized")
        self.assertEqual(Expense("2026-11-02", 1250, "Coffee beans").category, "uncategorized")

    def test_expense_keeps_its_category(self):
        self.assertEqual(Expense("2026-11-02", 1250, "Coffee beans", "food").category, "food")

    def test_normalize_category(self):
        self.assertEqual(normalize_category("food"), "food")
        self.assertEqual(normalize_category("  Food "), "food")
        self.assertEqual(normalize_category("EATING OUT"), "eating out")
        self.assertEqual(normalize_category(""), "uncategorized")
        self.assertEqual(normalize_category("   "), "uncategorized")
```

- [ ] **Step 2: Run them to see them fail**

Run: `python3 -m unittest tests.test_models -v`
Expected: ERROR, `ImportError: cannot import name 'DEFAULT_CATEGORY'`

- [ ] **Step 3: Add `DEFAULT_CATEGORY`, the `category` field and `normalize_category` to `tally/models.py`** with the signatures in Produces. The field is the fourth and last one.

- [ ] **Step 4: Run the whole suite**

Run: `python3 -m unittest discover -s tests -v`
Expected: OK, 10 tests

- [ ] **Step 5: Commit**

```bash
git add tally/models.py tests/test_models.py
git commit -m "feat: add category to Expense"
```

### Task 2: Store reads and writes the category

**Depends on:** Task 1

**Files:**
- Modify: `tally/store.py`
- Test: `tests/test_store.py`

**Interfaces:**
- Consumes: `Expense(..., category: str = "uncategorized")` and `DEFAULT_CATEGORY` from Task 1.
- Produces: same signatures as today (`load(path) -> list[Expense]`, `save(expenses, path) -> None`, `add(expense, path) -> None`), now with this behavior:
  - `load` fills `category` from each row, `DEFAULT_CATEGORY` when the key is missing. It does not normalize what it reads.
  - `save` writes every row with the keys `date`, `amount_cents`, `description`, `category`, in that order.

- [ ] **Step 1: Write the failing tests** in `tests/test_store.py` (add `import json`)

```python
    OLD_ROWS = [{"date": "2026-10-30", "amount_cents": 480, "description": "Bus"}]

    def write_old_file(self):
        Path(self.path).write_text(json.dumps(self.OLD_ROWS), encoding="utf-8")

    def test_category_round_trips(self):
        store.add(Expense("2026-11-02", 1250, "Coffee beans", "food"), self.path)
        self.assertEqual(store.load(self.path), [Expense("2026-11-02", 1250, "Coffee beans", "food")])

    def test_old_file_without_category_loads_as_uncategorized(self):
        self.write_old_file()
        self.assertEqual(store.load(self.path), [Expense("2026-10-30", 480, "Bus", "uncategorized")])

    def test_save_writes_category_last(self):
        store.save([Expense("2026-11-02", 1250, "Coffee beans", "food")], self.path)
        rows = json.loads(Path(self.path).read_text(encoding="utf-8"))
        self.assertEqual(list(rows[0]), ["date", "amount_cents", "description", "category"])
        self.assertEqual(rows[0]["category"], "food")

    def test_add_to_old_file_keeps_old_rows(self):  # Review Focus 1
        self.write_old_file()
        store.add(Expense("2026-11-02", 1250, "Coffee beans", "food"), self.path)
        rows = json.loads(Path(self.path).read_text(encoding="utf-8"))
        self.assertEqual(
            rows,
            [
                {"date": "2026-10-30", "amount_cents": 480, "description": "Bus", "category": "uncategorized"},
                {"date": "2026-11-02", "amount_cents": 1250, "description": "Coffee beans", "category": "food"},
            ],
        )
```

- [ ] **Step 2: Run them to see them fail**

Run: `python3 -m unittest tests.test_store -v`
Expected: 3 failures (`test_category_round_trips` gets `'uncategorized'` back, `test_save_writes_category_last` finds three keys, `test_add_to_old_file_keeps_old_rows` finds rows without `category`). `test_old_file_without_category_loads_as_uncategorized` already passes, through Task 1's default; it stays to pin the behavior. The 2 existing tests pass.

- [ ] **Step 3: Change `load` and `save` in `tally/store.py`** as described in Produces. `add` needs no change.

- [ ] **Step 4: Run the whole suite**

Run: `python3 -m unittest discover -s tests -v`
Expected: OK, 14 tests

- [ ] **Step 5: Commit**

```bash
git add tally/store.py tests/test_store.py
git commit -m "feat: persist expense category"
```

### Task 3: `add --category` and the category column in `list`

**Depends on:** Task 2

**Files:**
- Modify: `tally/cli.py`
- Test: `tests/test_cli.py`

**Interfaces:**
- Consumes: `Expense(..., category)`, `DEFAULT_CATEGORY`, `normalize_category(text: str) -> str` from Task 1; a store that persists `category` from Task 2.
- Produces:
  - `tally add ... [--category NAME]`: optional, default `DEFAULT_CATEGORY`; the value is stored after `normalize_category`. Confirmation line: `added {amount} {description} [{category}]`.
  - `tally list` line: `{date}  {amount:>8}  {description}  [{category}]` (two spaces before the bracket). The bracket is always printed, `[uncategorized]` included.

- [ ] **Step 1: Update the existing test and write the new ones** in `tests/test_cli.py`

In `test_add_and_list`, the two expected strings become `"added 12.50 Coffee beans [uncategorized]\n"` and `"2026-11-02     12.50  Coffee beans  [uncategorized]\n"`. Add:

```python
    def add(self, date, amount, description, *extra):
        return self.run_cli("add", "--date", date, "--amount", amount, "--description", description, *extra)

    def test_add_with_category(self):
        code, text = self.add("2026-11-02", "12.50", "Coffee beans", "--category", "food")
        self.assertEqual(code, 0)
        self.assertEqual(text, "added 12.50 Coffee beans [food]\n")
        code, text = self.run_cli("list")
        self.assertEqual(text, "2026-11-02     12.50  Coffee beans  [food]\n")

    def test_add_normalizes_category(self):
        _, text = self.add("2026-11-02", "12.50", "Coffee beans", "--category", "  Food ")
        self.assertEqual(text, "added 12.50 Coffee beans [food]\n")

    def test_add_blank_category_is_uncategorized(self):  # Review Focus 3
        _, text = self.add("2026-11-02", "12.50", "Coffee beans", "--category", "   ")
        self.assertEqual(text, "added 12.50 Coffee beans [uncategorized]\n")
        _, text = self.run_cli("list")
        self.assertEqual(text, "2026-11-02     12.50  Coffee beans  [uncategorized]\n")
```

- [ ] **Step 2: Run them to see them fail**

Run: `python3 -m unittest tests.test_cli -v`
Expected: `test_add_and_list` FAILS on the missing `[uncategorized]`; the three new tests end in `SystemExit: 2` (argparse: `unrecognized arguments: --category`).

- [ ] **Step 3: Add `--category` to the `add` subparser and change both output lines in `tally/cli.py`** to the formats in Produces. Normalize once, right after parsing the amount, and use that value for both the stored `Expense` and the confirmation line.

- [ ] **Step 4: Run the whole suite**

Run: `python3 -m unittest discover -s tests -v`
Expected: OK, 17 tests

- [ ] **Step 5: Commit**

```bash
git add tally/cli.py tests/test_cli.py
git commit -m "feat: add --category to add and show it in list"
```

### Task 4: `list --category`, `list --by-category` and the README

**Depends on:** Task 3

**Files:**
- Modify: `tally/cli.py`
- Modify: `README.md`
- Test: `tests/test_cli.py`

**Interfaces:**
- Consumes: `normalize_category`, `format_amount` from `tally/models.py`; the `list` line format and the `add --category` flag from Task 3 (the tests use the `add` helper Task 3 put in `CliTests`).
- Produces:
  - `tally list --category NAME`: the Task 3 lines, only for expenses whose `category == normalize_category(NAME)`, in file order.
  - `tally list --by-category`: one line per category that has expenses, sorted by name, each `f"{name:<12}{format_amount(total):>8}"`.
  - The two flags sit in an argparse mutually exclusive group on the `list` subparser, so giving both exits with status 2.
  - `_totals_by_category(expenses: list[Expense]) -> dict[str, int]` in `tally/cli.py`: category to summed cents. Private; only `main` uses it.

- [ ] **Step 1: Write the failing tests** in `tests/test_cli.py` (add `import json`)

```python
    def seed(self):
        self.add("2026-11-02", "12.50", "Coffee beans", "--category", "food")
        self.add("2026-11-03", "4.80", "Bus", "--category", "transport")
        self.add("2026-11-04", "12.50", "Lunch", "--category", "food")
        self.add("2026-11-05", "3", "Stamps")

    def write_old_file(self):
        rows = [{"date": "2026-10-30", "amount_cents": 480, "description": "Bus"}]
        Path(self.file).write_text(json.dumps(rows), encoding="utf-8")

    def test_list_filters_by_category(self):
        self.seed()
        code, text = self.run_cli("list", "--category", " FOOD ")
        self.assertEqual(code, 0)
        self.assertEqual(
            text,
            "2026-11-02     12.50  Coffee beans  [food]\n"
            "2026-11-04     12.50  Lunch  [food]\n",
        )

    def test_list_category_without_matches_prints_nothing(self):  # Review Focus 4
        self.seed()
        self.assertEqual(self.run_cli("list", "--category", "rent"), (0, ""))

    def test_list_category_uncategorized_finds_old_rows(self):  # Review Focus 2
        self.write_old_file()
        code, text = self.run_cli("list", "--category", "uncategorized")
        self.assertEqual(text, "2026-10-30      4.80  Bus  [uncategorized]\n")

    def test_list_by_category(self):
        self.seed()
        code, text = self.run_cli("list", "--by-category")
        self.assertEqual(code, 0)
        self.assertEqual(
            text,
            "food           25.00\n"
            "transport       4.80\n"
            "uncategorized    3.00\n",
        )

    def test_by_category_without_file_prints_nothing(self):  # Review Focus 4
        self.assertEqual(self.run_cli("list", "--by-category"), (0, ""))

    def test_category_and_by_category_together_exit_2(self):
        with self.assertRaises(SystemExit) as raised:
            self.run_cli("list", "--category", "food", "--by-category")
        self.assertEqual(raised.exception.code, 2)
```

`uncategorized` in `test_list_by_category` is the Review Focus 5 case: 13 characters, printed whole, then the amount in its 8 columns.

- [ ] **Step 2: Run them to see them fail**

Run: `python3 -m unittest tests.test_cli -v`
Expected: 5 of the new tests end in `SystemExit: 2` (argparse: `unrecognized arguments`). `test_category_and_by_category_together_exit_2` passes already, for the wrong reason (same unrecognized-arguments exit); after Step 3 it passes because of the exclusive group.

- [ ] **Step 3: Add the two flags and `_totals_by_category` to `tally/cli.py`** as described in Produces. `--by-category` is a `store_true` flag; `--category` defaults to `None`, and `None` means no filter (do not normalize `None`).

- [ ] **Step 4: Run the whole suite**

Run: `python3 -m unittest discover -s tests -v`
Expected: OK, 23 tests

- [ ] **Step 5: Add the new commands to `README.md`**

Replace the two example lines with these four, same indentation:

```
    python3 -m tally add --date 2026-11-02 --amount 12.50 --description "Coffee beans" --category food
    python3 -m tally list
    python3 -m tally list --category food
    python3 -m tally list --by-category
```

and add one sentence after the first paragraph: `Each expense has a category; one added without --category is "uncategorized".`

- [ ] **Step 6: Check the README commands against the real program**

Run the four README commands in order, each with `--file "$F"` right after `tally`, where `F="$(mktemp -d)/expenses.json"`, so no file is left in the repo.
Expected output, in order:

```
added 12.50 Coffee beans [food]
2026-11-02     12.50  Coffee beans  [food]
2026-11-02     12.50  Coffee beans  [food]
food           12.50
```

- [ ] **Step 7: Commit**

```bash
git add tally/cli.py tests/test_cli.py README.md
git commit -m "feat: filter and total expenses by category"
```
