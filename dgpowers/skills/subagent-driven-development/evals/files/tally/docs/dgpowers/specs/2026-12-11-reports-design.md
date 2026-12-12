# Totals, search and sorting

Status: approved on 2026-12-11.

## Intent

After a few weeks of use, `tally list` is a long wall of lines. People
want three quick answers without opening the file: how much did I spend
(this month), where did that one expense go, and what were my biggest
expenses.

## Goals, non-goals, anti-goals

- Goal: `tally total` prints how much was spent, for everything or for
  one month.
- Goal: `tally search TEXT` finds expenses by their description.
- Goal: `tally list --sort amount` shows the biggest expenses first.
- Non-goal: categories, budgets, date ranges, regular expressions.
- Anti-goal: changing the expenses file or the output of a plain
  `tally list`. Scripts read both.

## Approaches

1. **Three small additions to the CLI, each reading through
   `store.load`** (picked): no new storage, nothing shared between them
   but the expense list.
2. A general `query` command with a filter language: more than anyone
   asked for.

## Design

Requirements are numbered R1, R2, ... so the plan and the tests can name them.

All three read expenses with `store.load` and respect `--file`. None of
them writes anything. Amounts are printed with `format_amount`.

**`tally total [--month YYYY-MM]`**

- **R1:** Prints one line: `total 123.45` — the sum of every expense.
- **R2:** With `--month 2026-11`, only expenses whose date starts with
  `2026-11-` count, and the line is `total 2026-11 123.45`.
- **R3:** No expenses (or none in that month) prints `total 0.00`
  (`total 2026-11 0.00` with a month). Exit code 0.
- **R4:** A month that is not four digits, a dash and two digits from `01` to
  `12` prints `error: not a month: '<value>'` to stderr and exits 2.

**`tally search TEXT`**

- **R5:** Prints every expense whose description contains TEXT, ignoring case,
  in the same line format as `list`, in stored order.
- **R6:** After the lines, prints `<n> found`, with the number of matches:
  `2 found`. With no matches the only line is `0 found`. Exit code 0.
- **R7:** TEXT that is empty or only spaces prints `error: empty search` to
  stderr and exits 2.

**`tally list --sort {date,amount}`**

- **R8:** `--sort date` orders by date, oldest first; expenses with the same
  date keep their stored order.
- **R9:** `--sort amount` orders by amount, largest first; expenses with the
  same amount keep their stored order.
- **R10:** Without `--sort`, `list` is unchanged: stored order.
- **R11:** Any other value is an argparse error, exit 2.

- **R12:** the README gets one example of each: `tally total --month
2026-11`, `tally search coffee`, `tally list --sort amount`.

## UI map

No front-end changes.

## Left to the builder

Where the code for each command lives, and whether the line format of
`list` is shared with `search` through a helper.
