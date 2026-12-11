# Models behind each tier

Checked on 2026-12-11 against the providers' own pages (links at the
end). Prices are per million tokens, input / output.

**Contents:** Anthropic · OpenAI · Passing the choice in Claude Code · Passing the choice in Codex · Sources

## Anthropic (Claude)

| Tier | Model | Alias in Claude Code | Price | The provider's own words |
|---|---|---|---|---|
| light | Claude Haiku 5.5 (`claude-haiku-5-5`) | `haiku` | $0.10 / $0.50 | lowest latency and price; subagent tasks |
| standard | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | `sonnet` | $2 / $10 | well-scoped coding: bug fixes, targeted code generation |
| strong | Claude Opus 5.5 (`claude-opus-5-5`) | `opus` | $4 / $20 | the starting point for most complex, multi-step coding |
| top | Claude Fable 5.2 (`claude-fable-5-2`) | `fable` | $8 / $40 | the hardest and longest-running tasks; not a default |

Effort levels: `low`, `medium`, `high`, `xhigh`, `max`. In Claude Code
the default is `medium` on all four, and that is the starting effort
for the light tier. `high` is for work where
verification matters or edge cases are likely; `max` is prone to
overthinking and should be tested before it is adopted.

Notes:

- Aliases resolve differently per provider. On Bedrock, Vertex or
  Foundry, `sonnet` and `haiku` may be an older generation; the tier
  still holds.
- Fable's safety classifiers can decline security and biology work and
  fall back to another model. For a security review, strong is the
  dependable choice.
- Anthropic measured the same trade this skill describes: Opus with
  Sonnet workers cost about a third less than Opus alone on work that
  fans out, and scored about the same; on a single dependent chain the
  one model at lower effort came out ahead every time. Haiku workers on
  a coding benchmark cut cost by 32% and the pass rate by about 4
  points.

## OpenAI (Codex)

| Tier | Model | The provider's own words |
|---|---|---|
| light | `gpt-6-luna` | focused, high-volume tasks: summarization, extraction, focused coding |
| standard | `gpt-6.2-sol` | everyday coding; agents that plan, use tools and check their work |
| strong | `gpt-6.2-astra` | demanding work, such as tracing a bug across services |
| top | `gpt-6.2-astra` at a higher effort | there is no model above Astra |

Effort levels in configuration: `low`, `medium`, `high`, `xhigh`, `max`
(and `ultra`, which spawns its own subagents: don't set it on a
subagent). They don't line up with the table in SKILL.md one to one:

- `gpt-6-luna`: start at `high`. It is the efficient model, and OpenAI
  runs it at high effort for explorers and narrow fixers.
- `gpt-6.2-sol`: `medium` for building, `high` for fixing bugs.
- `gpt-6.2-astra`: `high` for the final review and for open design
  problems; above that only for the hardest problem.

If `gpt-6.2-astra` is not available on the plan, the strong tier is
`gpt-6.2-sol` at `high`. `gpt-6.1-terra` is a fast alternative for
writing and for reading screenshots. Anything named `gpt-5.x` is
retired or being retired.

## Passing the choice in Claude Code

- Per dispatch: the Agent tool's `model` parameter takes an alias
  (`haiku`, `sonnet`, `opus`, `fable`), not a full model id. It wins
  over the agent definition's own `model`. `effort` can be passed the
  same way.
- Without it, a subagent inherits your model, and a nested subagent
  inherits its parent's.
- `CLAUDE_CODE_SUBAGENT_MODEL` is the user's default for subagents and
  loses to what you pass, unless `CLAUDE_CODE_SUBAGENT_MODEL_FORCE` is
  set, in which case your choice is ignored: don't fight it, say so.
- A subagent on a different model than the session does not pick up the
  session's effort. Pass `effort` when it matters.

## Passing the choice in Codex

- Per spawn: an explicit model and reasoning effort in the spawn
  request win over `agents.default_subagent_model` and
  `agents.default_subagent_reasoning_effort` in `config.toml`, which win
  over the parent's values.
- A custom agent file (`.codex/agents/<name>.toml`) with `model` and
  `model_reasoning_effort` wins over all of those. Set both: a file with
  only `model` keeps whatever effort was already resolved.
- Built-in roles: `explorer` for read-heavy work, `worker` for
  implementation and fixes, `default` otherwise.

## Sources

- https://platform.claude.com/docs/en/about-claude/models/choosing-a-model
- https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence
- https://code.claude.com/docs/en/model-config
- https://code.claude.com/docs/en/sub-agents
- https://developers.openai.com/codex/models
- https://developers.openai.com/codex/subagents
