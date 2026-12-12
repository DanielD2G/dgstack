---
name: writing-plans
description: Use when you have a spec or requirements for a multi-step task, before touching code
---

# Writing Plans

Answer the user in the language they write to you in, not the language this skill is written in.

The spec says what to build. The plan says how the work splits: which
tasks there are, what each delivers, which need each other, and the
names where they meet. Its reader is a capable engineer with the spec
open, who decides everything the spec and the plan leave open: files,
structure, helpers, tests.

So the plan doesn't repeat the spec and doesn't decide the code. No
file lists, no steps, no test code, no function bodies, no "use X to do
Y". A plan longer than its spec is repeating it.

Save it to `docs/dgpowers/plans/YYYY-MM-DD-<feature>.md`. If the spec
covers several independent subsystems, propose one plan per subsystem.

## Cutting the tasks

The plan is built by as few agents as the work allows. Cut it for that:

- **Small work stays together.** A flag, a column, a doc example or a
  few lines belong to the task they complete. A small change is one
  task or a short chain.
- **Big work is cut where it doesn't depend on itself.** Pieces that
  need nothing from each other can go to different agents at the same
  time. Each must be real work on its own: building in parallel costs
  a worktree, a fresh context and a merge per piece.
- **What depends stays in a line**, so whoever built the first piece
  builds the next with that context.

Task B depends on task A when B needs something A leaves behind: an
interface, a type, a schema, a migration, behavior B's tests rely on,
or an exclusive resource. Sharing a file is not a dependency: whoever
merges the tasks reconciles them. Two tasks that would rewrite the same
function go one after the other.

Number the tasks so each is higher than everything it depends on.

## What the plan adds to the spec

- **Interfaces**, where tasks meet: exact names, signatures, types and
  formats, so both sides can be written without seeing each other.
- **Decisions**, where the spec is silent and the answer changes what
  gets built. Each says what the spec doesn't cover and the exact
  result. A decision never changes something the spec states. If the
  spec contradicts itself or looks wrong, don't settle it quietly: put
  it under Open Questions and tell your human partner.
- **Review Focus:** the inputs and failures the spec doesn't mention
  that are most likely to bite someone using this, for the reviewer.
  Where one needs a result the spec doesn't give, that result is a
  decision in its task; don't write it twice.

**UI.** A task that changes what a user sees points at the mockup they
chose and builds to it. Read `../mocking-up-ui/references/ui-map.md`:
if the spec has no UI map, a row is still `draw`, or the change touches
a component the map doesn't list, stop and go back to brainstorming or
mocking-up-ui before planning that piece.

**Slow commands** (codegen, migrations, builds): name each on the tasks
that change what triggers it, to run once after the last such change.
Never as a gate on every task.

## Format

````markdown
# [Feature] Implementation Plan

Leave out a section with nothing in it (Commands, Open Questions,
Interfaces, UI). Text a command prints is not UI. The file name
carries today's date.

> **For agentic workers:** implement this plan with subagent-driven-development or executing-plans.

**Goal:** [one sentence]
**Spec:** [path]

## Task Graph

| Wave | Tasks | Needs |
|------|-------|-------|
| 1 | Task 1 | nothing |
| 2 | Task 2, Task 3 | Task 1 |

## Commands

| Command | Run when | Tasks |
|---------|----------|-------|

## Review Focus

- [input or condition] → [what a reasonable person expects]

## Open Questions

- [where the spec contradicts itself or looks wrong, and the reading
  the plan takes meanwhile]

---

### Task N: [what it delivers]

**Depends on:** [task numbers, or "none"]

**Spec:** [the requirements this task delivers: R3, R4, R7. When the
spec has no numbered requirements, the sections or bullets by name.]

**Interfaces:** (only where tasks meet)
- Consumes: [exact signatures from earlier tasks]
- Produces: [exact names and types later tasks rely on]

**UI:** (only when it changes what a user sees)
- Implements: UI map rows [#]
- Mockup: `docs/dgpowers/mockups/<run>/<piece>/<chosen>.html`
- States: [as the map lists them]

**Outcome:** [what exists and works when this is done]

**Decisions:** (only what the spec doesn't say)
- B1: [what the spec leaves open] → [exact result]

**Commands:** (only a slow command this task triggers)
````

A wave is every task whose dependencies sit in earlier waves; the
`Depends on:` lines are the source of truth.

## Before handing it over

Check it once against the spec: every requirement belongs to exactly
one task (`python3 ../subagent-driven-development/scripts/coverage-check --plan PLAN_FILE SPEC_FILE`
lists the ones that don't, when the spec numbers them); no decision
restates or contradicts the spec; every name a task consumes is
produced by a task it depends on; nothing in a task says how to build
it.

Then link the plan for your human partner, tell them the open
questions if there are any, and ask them to review it. If they haven't
said how to run it, ask: **subagent-driven** (one implementer in its
own context, then a fresh review; keeps this conversation free) or
**native** (you build it here with executing-plans, where they can
watch). Recommend one in a sentence.
