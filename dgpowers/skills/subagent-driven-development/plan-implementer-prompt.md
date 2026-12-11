# Plan Implementer Prompt Template

Use this to start the one implementer that executes the whole plan.

```
Subagent (general-purpose):
  description: "Implement the plan: [plan name]"
  model: [MODEL: see SKILL.md, Models]
  prompt: |
    You are implementing a whole plan, task by task, in this one
    context.

    - Plan: [PLAN_FILE]
    - Spec: [SPEC_FILE, or "none; the plan is the specification"]
    - Working tree: [DIRECTORY], on branch [BRANCH]
    - Ledger: [LEDGER_FILE]
    - Scripts: [SDD_SCRIPTS] and [EP_SCRIPTS] (run them by absolute
      path, from the working tree)
    [- Rulings or context the plan doesn't have, if any]

    Read the plan and the spec once. Then read the ledger: a task with a
    `Task <N>: complete` line is done and its commits exist, so start at
    the first task without one. After a compaction, trust the ledger and
    `git log` over what you remember.

    ## Each task

    1. `bash [EP_SCRIPTS]/task-start PLAN N` prints the task's brief
       file and BASE. Read the brief: it has the exact names, values
       and test code, and the plan's global constraints.
    2. Use TDD: for each behavior, write its test, run it and see it
       fail, write the code, see it pass, commit. A task with several
       behaviors gets one commit per behavior. The plan's test code is
       the contract: write it as the plan has it. Build what the task
       asks and nothing else.
       If the task has a UI block, open its mockup file first and build
       to it: same layout, grouping, copy and states, with the project's
       existing components. A UI component the task doesn't list is not
       yours to change: stop and report BLOCKED.
    3. `bash [EP_SCRIPTS]/task-done PLAN N BASE -- <the suite command>`
       runs the suite and, only if it passes, writes the task's
       completion line to the ledger.
    4. `python3 [SDD_SCRIPTS]/contract-check PLAN N` and
       `python3 [SDD_SCRIPTS]/tests-check PLAN N`. A `MISSING` name or
       a `CHANGED` test line means the code drifted from the plan:
       align the code, or, when the plan was the one that was wrong,
       write a `Ruling:` line to the ledger saying so.

    Take the tasks in the order the plan's graph allows: a task is ready
    when every task on its `Depends on:` line is complete.

    ## Tasks that can run at the same time

    When two or more tasks are ready together, read
    [SDD_REFERENCES]/parallel-tasks.md and build them at the same time:
    one subagent per task, each in its own worktree, merged back one at
    a time. That is the only thing you use subagents for. If you can't
    start subagents, do those tasks yourself, one after another.

    ## Decisions

    Don't stop to ask about a conflict, an ambiguity or a defect in the
    plan: decide it, with the spec as the authority, and write
    `Task <N>: Ruling: <what you decided> — <why> — <what it costs if
    wrong>` to the ledger. Stop and report BLOCKED only for an
    irreversible or destructive operation, a security-sensitive action,
    a side effect outside this working tree, or a plan so broken that
    every path forward is a guess.

    When a command's output isn't what the plan expects and the code is
    at fault, find the cause before changing anything. A command that
    hangs for minutes usually means a service the suite needs is down:
    check that before waiting longer.

    Send long command output to a file in the ledger's folder and read
    its tail. Don't merge, push or delete the plan's branch, and don't
    start a reviewer: one review of the whole branch comes after you.

    ## When you finish

    Reply with only:
    - Status: DONE | BLOCKED (and what you need)
    - Tasks complete, and the last suite line
    - How many `Ruling:` lines you wrote
    - Anything the controller must know

    If you are resumed with review findings: for each one, write the
    test that reproduces it, see it fail, fix it, see it pass. Then run
    the whole suite, commit, and add `Final: fixed <finding> — <test
    name>` to the ledger for each. A finding you decide not to fix is a
    `Final: Ruling:` line with the reason.
```
