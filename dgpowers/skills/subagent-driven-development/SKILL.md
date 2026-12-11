---
name: subagent-driven-development
description: Use when executing an implementation plan in the current session - hands the whole plan to one implementer that works the tasks in order and builds the tasks the plan's graph marks as independent at the same time, each in its own worktree, then gets one fresh review of the whole branch
---

# Subagent-Driven Development

Answer the user in the language they write to you in, not the language this skill is written in.

You hand the whole plan to **one implementer**, which works through it
task by task in a single context and writes its progress to a ledger.
Where the plan's graph says tasks are independent, that implementer
builds them at the same time with subagents, each in its own worktree.
When it finishes, **one fresh reviewer** reads the whole branch, and the
implementer fixes what the review proves.

Why this shape: a new agent per task starts from zero every time and
re-reads the same code, and a reviewer per task finds little that a
review of the whole branch doesn't. One implementer keeps what it
learned in Task 1 when it reaches Task 5. Subagents are kept for the two
things they are good at: work that can run in parallel, and a reviewer
that hasn't seen how the code was written.

You are the controller. You don't implement and you don't review: you
set the run up, start the implementer, and handle the review and the
finish. Keep your own messages to a line between tool calls.

**Don't stop to check in.** Your human partner asked for the plan to be
executed. Decide conflicts and ambiguities yourself, with the spec as
the authority, and write each decision to the ledger as
`Ruling: <what you decided> — <why> — <what it costs if wrong>`. Stop
and ask only for: an irreversible or destructive operation, a
security-sensitive action, a side effect outside this worktree (a merge,
a push, a publish), or a plan so broken that every path forward is a
guess.

## Setup

1. Work in an isolated place: a git worktree (your harness's own tool if
   it has one) or at least a feature branch. Don't start on main or
   master without your human partner's consent.
2. Run `bash scripts/sdd-workspace PLAN_FILE` by its absolute path, from
   the working tree. It prints the plan's git-ignored workspace
   (`<repo-root>/.dgpowers/sdd/<plan>/`). The ledger is
   `<workspace>/progress.md`.
   - If a ledger is already there, read
     [references/resuming.md](references/resuming.md) first.
   - Otherwise create it, with `# SDD ledger — plan: <plan file path>`
     as its first line.
3. Read [references/long-runs.md](references/long-runs.md) and do what
   it says: keep the machine awake for the run and check that what the
   suite needs (database, containers, seeded data) is up.
4. Read the plan's header (goal, Global Constraints, Task Graph, Review
   Focus). You don't need the tasks' text; the implementer reads them.

## Start the implementer

Dispatch one implementer with
[plan-implementer-prompt.md](plan-implementer-prompt.md): the plan, the
spec, the working tree, the ledger and the two script folders. Give it a
model on purpose (see Models). If your harness can open the implementer
as its own thread or session that your human partner can watch and steer,
and they asked for that, open it that way with the same prompt; otherwise
it is a subagent.

While it works, wait in long stretches. The ledger shows progress
(`Task <N>: complete …` lines) if you need to look.

**When it comes back:**

- **DONE:** go to the final review.
- **BLOCKED:** it says what it needs. If it is one of the four things
  that stop a run, ask your human partner. Otherwise rule, ledger the
  ruling, and resume the implementer with it.
- **It was cut off** (an error, a context limit, a restart) or returned
  with tasks left: start a new implementer with the same prompt. The
  ledger and the commits tell it where to pick up; nothing is redone.

## Models

Before the first dispatch, read choosing-models and pick a model for
each role. In its terms:

- **Plan implementer:** standard. It is where almost all of the run's
  time goes, so its model sets the pace. Strong when the plan leaves
  real design decisions open. Not light: it has a long procedure to run
  alone.
- **Task implementers of a wave:** light when the plan's text already
  carries the code and the tests of that task, standard otherwise.
- **Final reviewer:** strong.

Tell your human partner once which model each role got. If they name
one model for everything, use it.

## Final review

Read [references/final-review.md](references/final-review.md) and follow
it: one fresh reviewer over the whole branch, one fix pass by the same
implementer for what the review proves, then the finish.
