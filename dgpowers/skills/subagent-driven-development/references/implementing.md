# Implementing a Plan

For whoever builds the plan: the implementer subagent of
subagent-driven-development, or you yourself under executing-plans.

You build the whole plan in one context, task by task. How you build is
yours: the files, the structure, the helpers, the tests. What is fixed
is below.

## What you work from

- **The spec** is the authority. A task names the requirements it
  delivers (`R3, R4`, or sections by name); those, with the spec's exact
  values, are what the task must do.
- **The plan** adds the names where tasks meet (Interfaces) and the
  decisions the spec doesn't make (`B1`, `B2`, ...). If a decision
  contradicts the spec, the spec wins: write a ruling.
- **The ledger** (`<workspace>/progress.md`) is your memory. A task with
  a `Task <N>: complete` line is done and its commits exist. After a
  compaction, or when you take over from another implementer, trust the
  ledger and `git log` over what you remember, and read its `Notes:` and
  `Ruling:` lines.

`coverage-check` and `contract-check` are in this skill's `scripts/`
folder; `task-start` and `task-done` are in
`../executing-plans/scripts/`. Run them by absolute path from the
working tree.

## Each task

1. `bash <executing-plans>/scripts/task-start PLAN_FILE N` prints the
   task's brief and BASE.
2. Build it, test first: every requirement and decision of the task has
   a test that failed before the code existed and carries the exact
   values. Commit as you go. A task with a UI block is built to its
   mockup and checked with [ui-check.md](ui-check.md).
3. Ledger which test covers what, one line each:
   `Task <N>: R3: <test name(s)>`, `Task <N>: B1: <test name(s)>`.
4. `bash <executing-plans>/scripts/task-done PLAN_FILE N BASE -- <suite command>`
   runs the suite and, if it passes, writes the completion line. It
   refuses a task with no commits of its own, so commit all of a task
   before closing it and before starting the next.
5. `python3 scripts/coverage-check PLAN_FILE N <ledger>` and
   `python3 scripts/contract-check PLAN_FILE N`. A gap means a
   requirement without a test or a promised name that isn't in the
   code: fix it, or write a ruling when the plan is what's wrong.
6. When a later task will need something the plan doesn't show (a
   helper you added, a convention you settled, a surprise), add
   `Task <N>: Notes: <it>`.

Take tasks in an order the `Depends on:` lines allow.

## Decisions

Don't stop to ask about a conflict, an ambiguity or a defect in the
plan. Decide it with the spec as the authority and write
`Task <N>: Ruling: <what you decided> — <why> — <what it costs if wrong>`.
Stop only for an irreversible or destructive operation, a
security-sensitive action, a side effect outside the working tree, or a
plan so broken that every way forward is a guess.

When the code is wrong, find the cause before changing anything. Don't
bend a test to the code. Don't merge, push or delete the plan's branch.

## Other agents

Build the plan yourself. Every agent you start begins knowing nothing,
has to be told what you know, and hands back work you must merge. Start
one only when that costs less than the work it takes off you:

- A small task is yours, whatever the graph says. Small is what you
  would finish in minutes: a flag, a column, a doc example, up to a
  couple of hundred lines.
- When two or more substantial tasks are ready together (each a
  subsystem or a feature of its own, hundreds of lines across several
  files), read [parallel-tasks.md](parallel-tasks.md): keep one, send
  the others out, each to one agent in its own worktree.
- A task that depends only on a task you sent out goes to that same
  agent. A task that needs several agents' work is yours, after you
  merge them.

Under executing-plans there are no other agents: every task is yours.

## When your context runs long

If your context is compacted, finish the task you are on and write its
ledger lines. As a subagent, add `Context: handed off after Task <N>`
and reply HANDOFF: a fresh implementer continuing from the ledger works
better than more compactions. Never in the middle of a task or while
agents you sent out are working. Under executing-plans, carry on from
the ledger.

## Review findings

When you are given the final review's findings: for each, write the
test that reproduces it, see it fail, fix it, run the whole suite, and
ledger `Final: fixed <finding> — <test name>`. A fix must not break a
requirement of the spec; if the finding and the spec disagree, the spec
wins and you write `Final: Ruling:` with the reason. A finding you
decide not to fix is a `Final: Ruling:` line too.
