---
name: choosing-models
description: Use before dispatching a subagent or opening an agent thread, to pick the model and reasoning effort that fit the task - which tier for searching, implementing a plan, a parallel task, a review or an open design problem, and how that maps to Anthropic (Claude) and OpenAI (Codex) models. Also when the user asks which model to use for a piece of work ("qué modelo uso para esto", "con qué modelo despacho el revisor").
---

# Choosing models

Answer the user in the language they write to you in, not the language this skill is written in.

A subagent without a model runs on yours. That is rarely the right
choice both ways: a search doesn't need your model, and a review of a
whole branch may need a better one. Pick on purpose, per dispatch.

## Whose choice it is

1. Your human partner's. If they named a model for a role or for
   everything, use it and don't argue it per task. Their harness may
   also force one (in Claude Code, `CLAUDE_CODE_SUBAGENT_MODEL` with
   `CLAUDE_CODE_SUBAGENT_MODEL_FORCE`, which ignores what you pass).
   Take the effort from the table row of the task. If they named a
   model of another provider than the one you run on, use the same
   tier here. When their model sits below the tier the table gives a
   role nothing else checks (the final review, most of all), use it
   and say so once, in a line, before the run.
2. The skill or plan you are running, when it names a tier for a role.
3. This table.

## Pick the tier from the task

| The task | Tier | Effort |
|---|---|---|
| Find things: search the code, read files or docs and report, extract, summarize | light | the provider's starting effort for that model |
| A mechanical edit fully spelled out (rename, move, apply a given diff across files) | light | the provider's starting effort for that model |
| Build one task of a plan that describes it but leaves the code to write | standard | medium |
| Build one task of a parallel wave whose plan text already carries the code and the tests | light | the provider's starting effort for that model |
| Implement a whole plan, task after task, in one context | standard | medium |
| Fix a bug whose cause is known, in existing code | standard | high |
| Review a whole branch; judge whether something is safe to ship | strong | high |
| A plan that leaves design decisions open; a root cause nobody has found; architecture | strong | high |
| The strong tier already tried and fell short, or hours of ambiguous work handed over as an outcome | top | high |

Three questions settle the cases the table doesn't name:

- **How much is left to decide?** Everything decided in the brief is
  light or standard work. Decisions left open are strong work.
- **Who catches a mistake?** If a test suite or a later review will, go
  lower. If this agent is the last check, go higher.
- **How long does it run alone?** The cheapest tier follows a short
  brief well and drifts on a long procedure: in a dgpowers trial it
  finished every task of a plan but built a parallel wave one task at a
  time and skipped the final fix. Don't give it a multi-step process to
  run unsupervised.

## What not to save on

- **One dependent chain is not a place for a cheaper worker.** Splitting
  a chain across cheaper agents costs more than one agent doing it; if
  you want it cheaper, lower the effort of the same model. Cheaper
  models pay off when work fans out into independent pieces.
- **The failed run is the expensive one.** A cheap agent that fails
  bills its tokens, then the retry, then whatever was built on its
  output. When a task is on the edge between two tiers and nothing
  downstream checks it, take the higher one.
- **Effort before model.** Within a tier, raise effort for edge cases
  and verification, lower it for quick, reviewed steps. Above high the
  gains are uneven; don't reach for the maximum by default.

## When a dispatch falls short

A subagent that comes back blocked, or wrong on something its brief
covered, goes again one tier up, with what it got wrong added to the
brief, at the effort of the new tier's row. Don't re-run it on the same
model with the same brief, and don't jump two tiers. Say in a line that
you escalated and why. First rule out that the brief or the plan is
what's wrong: a better model doesn't fix a test the plan got wrong.

## The tiers today

Read [references/models.md](references/models.md) for the model behind
each tier on Anthropic and on OpenAI, the effort names each one uses,
and how to pass the choice in Claude Code and in Codex. Model names
change faster than this file: if a name there is refused, or your
harness lists newer ones, use the harness's own aliases and tell your
human partner the reference is out of date.

## Say what you picked

When you dispatch, name the model in the dispatch itself, never leave it
implied, and in a multi-agent run tell your human partner once which
tier each role got ("implementer on sonnet, final reviewer on opus").
They can change it before the run spends anything.
