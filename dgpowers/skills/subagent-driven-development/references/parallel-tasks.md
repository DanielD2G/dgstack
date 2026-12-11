# Building Tasks at the Same Time

Part of subagent-driven-development. The plan's implementer reads this
when two or more tasks are ready together.

The plan's graph says which tasks need each other. Tasks with no
dependency path between them touch disjoint files, so they can be built
at once: one subagent per task, each in its own git worktree, merged
back into the plan's branch one at a time. A lone ready task you just do
yourself, in the plan's working tree.

All scripts are in this skill's `scripts/` folder; run them by absolute
path, from the plan's working tree.

## Start the wave

1. Check the environment the suite needs (services up, each check with
   a short timeout). Don't send subagents into a broken environment.
2. For each ready task, up to four at once:
   - `bash scripts/task-worktree add PLAN_FILE N` prints `path=`,
     `branch=` and `base=`. Ledger
     `Task <N>: started (worktree <path>, branch <branch>, base <base7>)`.
   - `bash scripts/task-brief PLAN_FILE N` prints the brief's path.
   - A fresh worktree has no installed dependencies and no untracked
     config. Run the project's setup in it, or put the exact commands
     first in the dispatch.
3. Dispatch all of them **in one message**, so they start together,
   each with [task-implementer-prompt.md](../task-implementer-prompt.md):
   the brief path, a report path next to it
   (`task-<N>-report.md`), the worktree as "Work from", and a line on
   what this task can rely on from the tasks already complete.

## Bring each task back

As each subagent reports DONE, on the plan's branch, one task at a time:

1. `bash scripts/task-worktree merge PLAN_FILE N`
2. `bash <executing-plans>/scripts/task-done PLAN_FILE N <base> -- <the suite command>`:
   the suite on the merged branch, and the task's completion line. Each
   task's tests ran against an older base, so this run is where two
   tasks that pass alone and fail together show up.
3. `python3 scripts/contract-check PLAN_FILE N` and
   `python3 scripts/tests-check PLAN_FILE N`
4. `bash scripts/task-worktree remove PLAN_FILE N`

Then go on with whatever the merge made ready.

## When it goes wrong

- **A subagent reports BLOCKED or NEEDS_CONTEXT:** answer it and resume
  it, or finish the task yourself in its worktree. The other tasks carry
  on.
- **Merge conflict** (`merge` exits 3, nothing merged): the graph said
  these tasks were independent and they weren't. Ledger `Ruling: Task
  <N> conflicts with Task <M> on <files> — missing edge in the plan`,
  merge the plan's branch into the task's branch in its worktree, resolve
  it keeping both tasks' behavior, run the tests there, then merge again.
- **Suite red after a merge:** the merged tasks interact. Read the
  failing tests, write a test for the interaction if there isn't one,
  and fix it on the plan's branch before the next merge.
- **A task needs a file another running task owns:** it waits for that
  one to merge; cut it a new worktree from the updated branch. Ledger
  the missing edge.
- **No subagents, or the repository can't make worktrees:** build the
  tasks yourself, one after another.

When the wave is done, `bash scripts/task-worktree list PLAN_FILE`
prints nothing and the suite is green on the plan's branch.
