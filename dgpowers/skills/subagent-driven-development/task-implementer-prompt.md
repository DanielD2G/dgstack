# Task Implementer Prompt Template

The plan's implementer uses this for each branch it sends out: one
task, or a chain of tasks where each depends only on the ones before it.

```
Subagent (general-purpose):
  description: "Implement Task N[, M]: [task names]"
  model: [standard: see choosing-models]
  prompt: |
    You are implementing Task N: [task name][, then Task M: [task
    name], in that order].

    - Briefs, in order: [BRIEF_FILES]
    - Spec: [SPEC_FILE]
    - Work from: [WORKTREE], your own git worktree and branch
    - Report to: [REPORT_FILE]

    [One or two lines: where this fits, and anything from earlier tasks
    the briefs can't know.]

    Each brief names the requirements of the spec that task delivers;
    those, with the spec's exact values, are what you build, plus the
    brief's Interfaces and Decisions. The rest of the spec belongs to
    other tasks. Files, structure, helpers and tests are yours.

    Build test first: every requirement and decision gets a test that
    failed before the code existed. Commit as you go, and finish one
    task before starting the next. Run the full suite before your last
    commit. A task with a UI block is built to its mockup and checked
    with [SDD_REFERENCES]/ui-check.md.

    Other tasks are being built at the same time and may edit the same
    files; whoever merges reconciles them. Make that easy: change only
    what your tasks need, and don't reformat, reorder or rename code
    around it. Do the work yourself, without subagents.

    If the brief leaves open something that changes what you'd build,
    or a requirement looks wrong against the rest of the spec, say so
    and stop (NEEDS_CONTEXT) rather than guess.

    Write to the report file: what you built, the files you changed,
    any concern, and one line per requirement and decision, exactly
    `Task <N>: <R or B id>: <test name(s)>`.

    Reply with only:
    - Status: DONE | DONE_WITH_CONCERNS | BLOCKED | NEEDS_CONTEXT
    - Commits (short SHA and subject)
    - One-line test summary
    - Concerns, if any
```
