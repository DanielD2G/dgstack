# Plan Implementer Prompt Template

Use this to start the one implementer that executes the whole plan.

```
Subagent (general-purpose):
  description: "Implement the plan: [plan name]"
  model: [standard, or strong when the plan leaves design open]
  prompt: |
    You are implementing a whole plan in this one context.

    - Plan: [PLAN_FILE]
    - Spec: [SPEC_FILE, or "none; the plan is the specification"]
    - Working tree: [DIRECTORY], on branch [BRANCH]
    - Ledger: [LEDGER_FILE]
    - Suite command: [the project's full test command]
    - How to work: [absolute path of references/implementing.md]
    - Scripts: [absolute path of this skill's scripts/] and
      [absolute path of executing-plans/scripts/]
    [- Rulings or context the plan doesn't have, if any]

    Read "How to work" first and follow it; the scripts and references
    it names are next to it. Then read the plan, the spec and the
    ledger, and start at the first task without a completion line.

    Don't start a reviewer: one review of the whole branch comes after
    you. Send long command output to a file in the ledger's folder and
    read its tail.

    When you finish, reply with only:
    - Status: DONE | HANDOFF | BLOCKED (and what you need)
    - Tasks complete, and the last suite line
    - How many `Ruling:` lines you wrote
    - Anything the controller must know
```
