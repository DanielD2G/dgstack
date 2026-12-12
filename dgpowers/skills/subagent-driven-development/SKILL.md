---
name: subagent-driven-development
description: Use when executing an implementation plan in the current session - hands the whole plan to one implementer that builds it in a single context, sends out only large tasks that don't depend on each other, then gets one fresh review of the whole branch
---

# Subagent-Driven Development

Answer the user in the language they write to you in, not the language this skill is written in.

You hand the whole plan to **one implementer**, which builds it task by
task in a single context and keeps a ledger. Then **one fresh reviewer**
reads the whole branch, and the implementer fixes what the review
proves.

Use as few agents as the work allows. An agent per task starts from
zero each time; one implementer still knows in Task 5 what it learned
in Task 1. Other agents are for three things: substantial work that can
run at the same time, a clean context when the implementer's fills up,
and a reviewer who hasn't seen how the code was written.

You are the controller. You don't implement and you don't review. Keep
your own messages to a line between tool calls.

Don't stop to check in: your human partner asked for the plan to be
executed. Decide conflicts yourself with the spec as the authority and
ledger each as `Ruling: <what> — <why> — <cost if wrong>`. Stop only
for an irreversible or destructive operation, a security-sensitive
action, a side effect outside the working tree (a merge, a push), or a
plan so broken that every way forward is a guess.

## Setup

1. Work in a git worktree or at least a feature branch, never on main
   without consent.
2. `bash scripts/sdd-workspace PLAN_FILE` (by absolute path, from the
   working tree) prints the plan's git-ignored workspace. The ledger is
   `<workspace>/progress.md`; create it with
   `# SDD ledger — plan: <plan file path>` as its first line. If one is
   already there, read [references/resuming.md](references/resuming.md).
3. Do what [references/long-runs.md](references/long-runs.md) says.
4. Read the plan's header (the implementer reads the tasks) and find
   the project's test command; with no tests to run yet, that is fine.

`scripts/` and `references/` are this skill's folders; `task-start` and
`task-done` are in `../executing-plans/scripts/`, and choosing-models
is the sibling skill `../choosing-models/SKILL.md`. Run every script by
absolute path from the working tree.

## Run

Read choosing-models and give each role a model on purpose:
implementer standard (strong when the plan leaves design open, never
light), reviewer strong. Tell your human partner once which model each
got; if they name one, use it.

Dispatch the implementer with
[plan-implementer-prompt.md](plan-implementer-prompt.md). When it comes
back:

- **DONE:** go to the final review.
- **HANDOFF**, or it was cut off with tasks left: start a new one with
  the same prompt. It continues from the ledger.
- **BLOCKED:** if it is one of the things that stop a run, ask your
  human partner. Otherwise rule, ledger it, and resume the implementer.

## Final review

Follow [references/final-review.md](references/final-review.md): one
fresh reviewer over the whole branch, one fix pass by the same
implementer, then show what changed and ask how to integrate it.
