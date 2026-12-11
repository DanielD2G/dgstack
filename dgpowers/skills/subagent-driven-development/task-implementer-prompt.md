# Task Implementer Prompt Template

The plan's implementer uses this for each task of a parallel wave.

```
Subagent (general-purpose):
  description: "Implement Task N: [task name]"
  model: [light when the plan's text already contains the code to
         write, standard otherwise: see choosing-models]
  prompt: |
    You are implementing Task N: [task name].

    Read your task brief first: [BRIEF_FILE]
    It is your requirements: the task's full text from the plan, with the
    exact names, values and test code to use as written, and the plan's
    global constraints at the end.

    [One or two lines: where this task fits, and any interface or ruling
    from earlier tasks the brief cannot know.]

    Work from: [directory]

    This directory is your own git worktree, on your own branch. Other
    tasks are being built at the same time in other worktrees. Work and
    commit only here, and touch only the files your task lists: if you
    need to change a file outside that list, stop and report
    NEEDS_CONTEXT, because another task may own it.

    ## How to work

    Use TDD: for each behavior, write its test, run it and see it fail,
    write the code, see it pass, commit. A task with several behaviors
    gets one commit per behavior, each with a subject that names it, so
    work is never only in your working tree; a task with a single
    behavior keeps its single commit.

    The plan's test code is the contract. Write it as the plan has it; if
    a test looks wrong, say so in your report instead of changing it.

    Build what the task asks and nothing else. Follow the plan's file
    structure and the codebase's existing patterns.

    If the task has a UI block, open its mockup file before writing UI
    code and build to it: same layout, grouping, copy and states, with
    the project's existing components and tokens. A UI component the task
    doesn't list is not yours to change: report NEEDS_CONTEXT.

    Run the focused test while iterating and the full suite once before
    your last commit.

    Do the work yourself, without subagents.

    Ask before starting if the brief leaves something open that changes
    what you'd build. If you get stuck, or the task needs a design
    decision the plan doesn't make, stop and report BLOCKED or
    NEEDS_CONTEXT with what you tried and what you need: that is cheaper
    than a guess.

    ## Report

    Write the full report to [REPORT_FILE]: what you built, files
    changed, for each behavior the failing run and the passing run
    (command and the relevant output), and any concern.

    Then reply with only:
    - Status: DONE | DONE_WITH_CONCERNS | BLOCKED | NEEDS_CONTEXT
    - Commits (short SHA and subject)
    - One-line test summary, e.g. "14/14 passing"
    - Concerns, if any (for BLOCKED or NEEDS_CONTEXT, the specifics)

```
