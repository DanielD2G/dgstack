---
name: using-dgpowers
description: Use at the start of a conversation where you will build, change, plan or design something - says which dgpowers skill each kind of work starts with.
---

# Using dgpowers

Answer the user in the language they write to you in, not the language this skill is written in.

dgpowers is a set of skills for taking a change from an idea to reviewed
code. When one fits the work in front of you, start with it: each skill
decides how to ask its questions and what to read, so it works best
loaded first. If it turns out not to fit, drop it and say so in a line.

## Which skill starts which work

| The user wants to... | Start with |
|---|---|
| build, add, change or redesign something; plan anything new | `brainstorming` |
| see how a new screen, field, modal or flow would look before building it | `mocking-up-ui` |
| turn an approved design or spec into an implementation plan | `writing-plans` |
| execute a plan: one implementer for all of it, other agents only for large independent work, one final review | `subagent-driven-development` |
| execute a plan themselves in this session, or there are no subagents | `executing-plans` |
| dispatch a subagent or an agent thread, for a plan or for anything else | `choosing-models` picks its model |

The usual path for new work is brainstorming (with its UI map), then
mocking-up-ui when the change touches what a user sees, then
writing-plans (a task graph), then subagent-driven-development or
executing-plans. Each skill says when to hand over to the next one.

## Names

Installed as a plugin, the skills are namespaced: `dgpowers:brainstorming`,
`dgpowers:writing-plans`, and so on. When one skill tells you to invoke
another by its bare name ("invoke writing-plans"), it means the dgpowers
one. If a skill with the same name exists from another source, prefer
the dgpowers one for this work.

## What doesn't need a skill

A plain question, a one-line edit the user spelled out exactly, or
reading something back to them. The test is the one brainstorming uses:
if everything that matters is already in the request, just do it and say
what you did.

## Writing for your human partner

What these skills produce for a person to read (a design doc, a plan,
a final message) says the thing plainly:

- Lead with what they need: the result, the decision, the question.
- Plain words. "Is" and "has", not "serves as" and "boasts"; "use", not
  "leverage". No filler ("it is important to note") and no stacked
  hedges.
- No decoration: no emojis, no bold on every noun, no closing summary
  that repeats what was just said, no praise.
- A number, a name or a path beats an adjective.

The user's own instructions (CLAUDE.md, AGENTS.md, a direct request)
come before any skill, and a skill comes before your defaults.
