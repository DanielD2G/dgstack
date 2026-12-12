# Export Formats Implementation Plan

> **For agentic workers:** implement this plan with subagent-driven-development or executing-plans.

**Goal:** `tally export --format csv|markdown|json [--out PATH]` writes the expenses in the chosen format, and a new format is one new module.
**Spec:** docs/dgpowers/specs/2026-11-13-export-formats-design.md

## Task Graph

| Wave | Tasks | Needs |
|------|-------|-------|
| 1 | Task 1 | nothing |
| 2 | Task 2 | Task 1 |

## Commands

| Command | Run when | Tasks |
|---------|----------|-------|

## Review Focus

- A description containing a newline, in Markdown → the row stays on one line (see B1)
- A description with a comma, quote or non-ASCII text in CSV and JSON → round-trips intact; JSON keeps the characters unescaped
- Two expenses on the same date → stored order is kept in all three formats
- Expenses not stored in date order → every format comes out sorted
- `--out` pointing to a directory that doesn't exist or can't be written → a one-line error on stderr and a non-zero exit, no traceback (see B2)
- `--out` with zero expenses → still writes the file and prints `wrote 0 expenses to <PATH>`
- `export` with a missing or empty expenses file → behaves like an empty list

## Open Questions

- None.

---

### Task 1: Registry and the three exporters

**Depends on:** none

**Spec:** R1, R2, R3, R4, R5, R6, R7, R8, R9, R10, R11, R12, R13, R14, R15

**Interfaces:**
- Produces: `tally.export.FORMATS: tuple[str, ...]`; `tally.export.get(name: str) -> Callable[[list[Expense]], str]`; each of `tally/export/csv_format.py`, `markdown_format.py`, `json_format.py` exposes `export(expenses: list[Expense]) -> str`.

**Outcome:** `get("csv" | "markdown" | "json")` returns a working exporter; each returns sorted text ending in one newline, including for an empty list; an unknown name raises the spec's `ValueError`.

**Decisions:**
- B1: A description with a line break in Markdown, which the spec doesn't cover → each line break (`\n`, `\r\n`, `\r`) is written as a single space, so one expense stays one table row.

### Task 2: `export` command and README example

**Depends on:** Task 1

**Spec:** R16, R17, R18, R19, R20

**Interfaces:**
- Consumes: `tally.export.FORMATS`; `tally.export.get(name) -> Callable[[list[Expense]], str]`.

**Outcome:** `tally export` works end to end through `main`, to the given output stream or to a file, and the README shows an example.

**Decisions:**
- B2: `--out` can't be written (missing directory, permissions), which the spec doesn't cover → `error: <reason>` on stderr, exit code 2, and nothing printed to stdout.
- B3: Zero expenses with `--out`, which the spec doesn't cover beyond the empty-format rules → the file is still written and the message says `wrote 0 expenses to <PATH>`.
