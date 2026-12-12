# Building Tasks at the Same Time

Part of subagent-driven-development. The plan's implementer reads this
when two or more substantial tasks are ready together.

What you send out is substantial work that doesn't need each other's
result. Small ready tasks you do yourself (see implementing.md).

All scripts are in this skill's `scripts/` folder; run them by absolute
path, from the plan's working tree.

## Lay out the branches

A **branch** is the work one agent gets: a ready task, plus every later
task that depends only on tasks of that same branch or on tasks already
complete. The agent that built Task 2 builds the Task 5 that needs only
Task 2, with what it learned still in its context. A task that needs
two branches belongs to neither: you build it after merging them.

Keep one branch for yourself, the one that leans most on what you
already know, and send out the rest: N branches cost N-1 agents. If
your subagents don't run in the background, so you can't work while
they do, send out all of them.

## Start them

1. Check the environment the suite needs (services up, each check with
   a short timeout). Don't send subagents into a broken environment.
2. For each branch you send out, up to four at once, before you touch
   the tree yourself:
   - `bash scripts/task-worktree add PLAN_FILE N`, with N the branch's
     first task, prints `path=`, `branch=` and `base=`. Ledger
     `Task <N>: started (worktree <path>, branch <branch>, base
     <base7>)`, and the same line for the branch's later tasks.
   - `bash scripts/task-brief PLAN_FILE N` for each task of the branch
     prints that brief's path.
   - A fresh worktree has no installed dependencies and no untracked
     config. Run the project's setup in it, or put the exact commands
     first in the dispatch.
3. Dispatch all of them **in one message**, so they start together,
   each with [task-implementer-prompt.md](../task-implementer-prompt.md):
   the briefs in task order, the spec path, a report path next to them
   (`task-<N>-report.md`), the worktree as "Work from", and a line on
   what the branch can rely on from the tasks already complete.
4. Build your own branch in the plan's working tree while they work.

## Bring each task back

As each subagent reports DONE, on the plan's branch, one branch at a
time (N is the branch's first task; steps 2 and 3 once per task of the
branch):

1. `bash scripts/task-worktree merge PLAN_FILE N`
2. `bash <executing-plans>/scripts/task-done PLAN_FILE N <base> -- <the suite command>`:
   the suite on the merged branch, and the task's completion line. For
   a later task of the same branch, which has no commits apart from
   that merge, ledger `Task <M>: complete (in Task <N>'s branch)`
   yourself once the suite is green. Each
   task's tests ran against an older base, so this run is where two
   tasks that pass alone and fail together show up.
3. Copy the `Task <N>: <id>: <test>` lines from the task's report to
   the ledger, then `python3 scripts/contract-check PLAN_FILE N` and
   `python3 scripts/coverage-check PLAN_FILE N <ledger>`
4. `bash scripts/task-worktree remove PLAN_FILE N`

Then go on with whatever the merge made ready.

## When it goes wrong

- **A subagent reports BLOCKED or NEEDS_CONTEXT:** answer it and resume
  it, or finish the task yourself in its worktree. The other tasks carry
  on.
- **Merge conflict** (`merge` exits 3, nothing merged): two tasks
  edited the same lines. That is ordinary work, not a defect in the
  plan. Merge the plan's branch into the task's branch in its worktree,
  resolve it keeping both tasks' behavior and both tasks' tests, run
  the suite there, then merge again. Ledger `Task <N>: merged with
  Task <M> by hand on <files>`.
- **Suite red after a merge:** the merged tasks interact. Read the
  failing tests, write a test for the interaction if there isn't one,
  and fix it on the plan's branch before the next merge.
- **Two merged tasks built the same thing twice** (two helpers that do
  one job, two copies of a constant): keep one, point both tasks' code
  at it, run the suite.
- **No subagents, or the repository can't make worktrees:** build the
  tasks yourself, one after another.

When every branch is merged, `bash scripts/task-worktree list PLAN_FILE`
prints nothing and the suite is green on the plan's branch.
