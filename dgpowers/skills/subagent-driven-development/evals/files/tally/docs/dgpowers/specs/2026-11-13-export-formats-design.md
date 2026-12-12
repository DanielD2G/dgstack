# Export expenses in three formats

Status: approved on 2026-11-13.

## Intent

People keep their expenses in tally and then need them somewhere else: a
spreadsheet for the accountant, a note for a housemate, another program.
Today the only way out is copying the `list` output by hand. We want an
`export` command that writes the expenses as CSV, Markdown or JSON.

## Goals, non-goals, anti-goals

- Goal: `tally export --format csv|markdown|json` prints the expenses in
  that format; `--out PATH` writes them to a file instead.
- Goal: adding a fourth format later means adding one module, without
  editing the others.
- Non-goal: importing. Non-goal: filtering by date.
- Anti-goal: any third-party dependency. Standard library only.

## Approaches

1. **One module per format behind a small registry** (picked): each
   format is a module with one `export(expenses) -> str` function; the
   registry finds a format's module by name. Formats don't know about
   each other.
2. One `export.py` with three functions and an if/else: less code today,
   but every new format edits the same file.
3. Classes with a base `Exporter`: more ceremony than three pure
   functions need.

## Design

Requirements are numbered R1, R2, ... so the plan and the tests can name them.

**Registry** (`tally/export/__init__.py`):

- **R1:** `FORMATS = ("csv", "markdown", "json")`.
- **R2:** `get(name) -> Callable[[list[Expense]], str]`: imports
  `tally.export.<name>_format` and returns its `export` function.
  An unknown name raises `ValueError("unknown format: <name>")` and
  never tries to import anything.
- **R3:** Every exporter receives the expenses in stored order and sorts them
  itself by date, ascending, keeping stored order for equal dates.
- **R4:** Every exporter returns text that ends with exactly one newline.

**CSV** (`tally/export/csv_format.py`):

- **R5:** Header row `date,amount,description`.
- **R6:** `amount` is `format_amount(amount_cents)`, e.g. `12.50`.
- **R7:** Written with the `csv` module, default dialect, `\n` line endings, so a
  description with a comma or a quote is quoted correctly.
- **R8:** No expenses: the header row only.

**Markdown** (`tally/export/markdown_format.py`):

- **R9:** A table:

  ```
  | Date | Amount | Description |
  |---|---:|---|
  | 2026-11-02 | 12.50 | Coffee beans |

  Total: 12.50
  ```

- **R10:** A `|` in a description is written as `\|`.
- **R11:** After the table, a blank line and `Total: <sum>`.
- **R12:** No expenses: the two header lines, a blank line and `Total: 0.00`.

**JSON** (`tally/export/json_format.py`):

- **R13:** `{"expenses": [{"date": ..., "amount_cents": ..., "description": ...}], "total_cents": N}`
- **R14:** Keys in that order, `indent=2`, `ensure_ascii=False`.
- **R15:** No expenses: `"expenses": []` and `"total_cents": 0`.

**CLI** (`tally/cli.py`):

- **R16:** New command `export` with `--format` (required, choices are
  `FORMATS`) and `--out PATH` (optional).
- **R17:** Without `--out`, the text is written to the command's output as is
  (no extra newline).
- **R18:** With `--out`, the text is written to that file as UTF-8 and the
  command prints `wrote <n> expenses to <PATH>`.
- **R19:** An unknown format is rejected by argparse (exit code 2).
- **R20:** The README gets an `export` example.

## UI map

No front-end changes.

## Left to the builder

How each exporter is structured internally.
