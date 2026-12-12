---
name: executing-plans
description: Use when executing an implementation plan in the current session as the implementer yourself — your human partner chose inline execution, or no subagent tool is available
---

# Executing Plans

Answer the user in the language they write to you in, not the language this skill is written in.

You build the plan yourself, in this conversation, then get one fresh
review of the whole branch. It is the run subagent-driven-development
does, with you as the implementer. Use it when your human partner wants
to watch the work, or when there is no subagent tool.

Don't pause between tasks to check in, and keep narration to a line
between tool calls: the ledger carries the record.

## Setup

1. Work in a git worktree or at least a feature branch, never on main
   without consent.
2. `bash ../subagent-driven-development/scripts/sdd-workspace PLAN_FILE`
   (by absolute path, from the working tree) prints the plan's
   git-ignored workspace. The ledger is `<workspace>/progress.md`, with
   `# SDD ledger — plan: <plan file path>` as its first line. It is the
   same ledger subagent-driven-development uses, so a plan can change
   executors and carry on.
3. Do what
   [long-runs.md](../subagent-driven-development/references/long-runs.md)
   says.

## Build

Read
[implementing.md](../subagent-driven-development/references/implementing.md)
and follow it. You are the implementer it describes, with no other
agents: every task is yours, in order.

## Final review

Follow
[final-review.md](../subagent-driven-development/references/final-review.md).
You do the fix pass yourself. Without a subagent tool, do the review
yourself from
[final-reviewer-prompt.md](../subagent-driven-development/final-reviewer-prompt.md)
as a separate pass, ledger `Final review: self-review`, and tell your
human partner that an author's review is weaker than a fresh one.
