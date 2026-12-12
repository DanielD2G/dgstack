# Final Review and Finish

Part of subagent-driven-development. The implementer reported DONE and
every task has its line in the ledger.

## Review

1. `bash scripts/review-package PLAN_FILE MERGE_BASE HEAD` by its
   absolute path, from the working tree (MERGE_BASE is where the branch
   started, e.g. `git merge-base main HEAD`; a plan committed before
   the branch is left out of the diff, which is fine). It prints the
   file it wrote.
2. If the ledger has a `UI: not checked` line and you have a browser, run
   [ui-check.md](ui-check.md) for that task first. Then dispatch one
   reviewer on the strong tier (see choosing-models), with
   [final-reviewer-prompt.md](../final-reviewer-prompt.md): the package,
   the spec, the plan, the ledger, and the plan's Review Focus section
   verbatim if it has one. Ledger `Final review: dispatched`.

The reviewer proves its Critical and Important findings with a command
and its output.

## One fix pass

With no Critical or Important finding there is no fix pass: ledger the
rest and go to Finish. Otherwise re-grade each finding by what a person
using the software gets if it ships (the reviewer's labels are advice;
you may move one up or down and say why). Then:

- **Critical and Important:** continue the same implementer (your
  harness's way of messaging an agent that already ran) with the list,
  each finding with its proof. It writes the test that reproduces each
  one, sees it fail, fixes it, runs the suite and ledgers
  `Final: fixed …`. Its tests are the proof the
  finding is gone; there is no second review and no second pass. If the
  implementer can't be resumed, or doesn't act on the message, start a
  new one with the plan implementer prompt plus the findings: the
  ledger tells it the tasks are done and only the fixes are left.
- **Minor** and **Unproven:** ledger them as `Final: minor (deferred):
  <one-liner>` or `Final: unproven: <one-liner>`. They go to your human
  partner, who decides.

After the fix pass, or after a clean review, run the suite yourself
once and read the result. You write the `Final review:`, `Final: minor`
and `Final: unproven` lines; the implementer writes `Final: fixed` and
`Final: Ruling:`.

A ruling the reviewer disputes, or one made because the spec
contradicts itself, doesn't block: it goes first in "Rulings I made",
marked as needing your human partner's answer.

## Finish

Collect every ledger line containing `Ruling:` into your final message
under "Rulings I made", in order, each with what it costs if wrong, and
the deferred and unproven lines under "Deferred". Those lists are the
only place the decisions taken on your human partner's behalf reach
them.

Then show what changed and ask how to integrate it: merge locally, push
and open a PR, keep the branch, or discard it. Don't merge, push or
delete anything until they answer. Once they have answered, delete this
plan's workspace; the git history is the record.
