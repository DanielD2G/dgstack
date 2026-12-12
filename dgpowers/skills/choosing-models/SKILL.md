---
name: choosing-models
description: Use before dispatching a subagent or opening an agent thread, to pick the model and reasoning effort that fit the task - which tier for searching, implementing a plan, a parallel task, a review or an open design problem, and how that maps to Anthropic (Claude) and OpenAI (Codex) models. Also when the user asks which model to use for a piece of work ("qué modelo uso para esto", "con qué modelo despacho el revisor").
---

# Choosing models

Answer the user in the language they write to you in, not the language this skill is written in.

A subagent without a model runs on yours, which is rarely right: a
search doesn't need it and a review of a whole branch may need better.
Pick per dispatch, name the model in the dispatch, and tell your human
partner once which tier each role got.

Their choice comes first. If they named a model, use it, at the effort
of the task's row. A model of another provider means the same tier
here. If it sits below the tier of a role nothing else checks (the
final review, most of all), use it and say so once. After theirs comes
whatever tier the skill or plan you are running names, then this table.

| The task | Tier | Effort |
|---|---|---|
| Search, read and report, extract, summarize | light | the model's starting effort |
| A mechanical edit fully spelled out | light | the model's starting effort |
| Build one task or a whole plan | standard | medium |
| Fix a bug whose cause is known | standard | high |
| Review a whole branch; judge whether something is safe to ship | strong | high |
| Design left open; a root cause nobody has found; architecture | strong | high |
| The strong tier fell short, or hours of ambiguous work as an outcome | top | high |

For what the table doesn't name: the more is left to decide, and the
less anything downstream checks the result, the higher the tier.

What measurement says, against intuition:

- A chain of dependent steps is not a place for a cheaper worker. If
  you want it cheaper, lower the effort of the same model. Cheaper
  models pay off only when work fans out into independent pieces.
- The light tier follows a short brief well and drifts on a long
  procedure. Don't give it a skill to run alone.
- A failed cheap run costs its tokens, the retry and whatever was built
  on it. On the edge between two tiers with nothing checking, go up.
- Above high effort the gains are uneven.

A dispatch that comes back blocked or wrong goes again one tier up,
with what it got wrong added to the brief, after ruling out that the
brief or the plan is what's wrong. Say that you escalated.

[references/models.md](references/models.md) has the model behind each
tier on Anthropic and OpenAI, their effort names, and how to pass the
choice in Claude Code and Codex. If a name there is refused, use your
harness's own aliases and say the reference is out of date.
