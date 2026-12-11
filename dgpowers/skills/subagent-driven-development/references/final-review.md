# Final Review and Finish

Part of subagent-driven-development. The implementer reported DONE and
every task has its line in the ledger.

## Review

1. `bash scripts/review-package PLAN_FILE MERGE_BASE HEAD` by its
   absolute path, from the working tree (MERGE_BASE is where the branch
   started, e.g. `git merge-base main HEAD`). It prints the file it
   wrote.
2. Dispatch one reviewer on the strong tier (see choosing-models), with
   [final-reviewer-prompt.md](../final-reviewer-prompt.md): the package,
   the spec, the plan, the ledger, and the plan's Review Focus section
   verbatim if it has one. Ledger `Final review: dispatched`.

The reviewer proves its Critical and Important findings with a command
and its output.

## One fix pass

Re-grade each finding by what a person using the software gets if it
ships; the reviewer's labels are advice. Then:

- **Critical and Important:** resume the implementer with the list,
  verbatim. It writes the test that reproduces each one, fixes it, runs
  the suite and ledgers `Final: fixed …`. Its tests are the proof the
  finding is gone; there is no second review and no second pass. If the
  implementer can't be resumed, or doesn't act on the message, start a
  new one with the plan implementer prompt plus the findings: the
  ledger tells it the tasks are done and only the fixes are left.
- **Minor** and **Unproven:** ledger them as `Final: minor (deferred):
  <one-liner>` or `Final: unproven: <one-liner>`. They go to your human
  partner, who decides.

Before the fix pass counts, run the suite yourself once and read the
result.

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
