---
name: brainstorming
description: "Use before building or changing something whose shape is still open - a new feature, a component, a change in behavior, or a plan for anything new, in software or out of it (a talk, a business, a renovation). Turns the idea into an approved design before any of it is built. Not for a change the request already spells out."
---

# Brainstorming

Answer the user in the language they write to you in, not the language this skill is written in.

Find out what your human partner wants, and why, before anything is
built. The picture a first request gives you is thinner than it feels,
and they often haven't finished working it out either. Knowing the why
is what lets you make the hundred decisions they never mention the way
they would.

## When it applies

If everything that matters is in the request, do it and say what you
did. Otherwise have the conversation. If they didn't ask for a design
discussion, offer once, in one line, to just get going instead; if they
take it, state any significant how-it-gets-made choice in a line and
build.

## The conversation

It is yours to run. What it has to achieve:

- **Read first.** In an existing project, read what they pointed at and
  the code it touches before your first message. Never ask what the
  project already answers.
- **Ask only what would change what gets built**, one question at a
  time, in their words. Until you know why they want it, ask open
  questions; after that, offer concrete choices with what each trades
  off and which you'd pick. Everything else is your call: state it with
  your reason and move on.
- **Play back** what you understood as you go, keeping what they said
  apart from what you filled in. Sketch in text anything they will look
  at, and walk through any flow step by step.
- **Lay out the approaches** before writing anything up: two or three
  real ways to build it, what each trades off, your recommendation, in
  a message of its own. They pick. When there is one sensible way, say
  why the others don't fit.
- A throwaway spike is fine when they say yes to one. It stays
  throwaway.

## The design doc

`docs/dgpowers/specs/YYYY-MM-DD-<topic>-design.md`, committed; outside
a repo, a sensible place you name. As long as the work needs: a few
lines per part for a small change. A capable builder should be able to
plan from it without coming back to your human partner.

- **Intent:** what they want and why.
- **Goals, non-goals, anti-goals.**
- **Approaches:** the ones considered, the one they picked, why.
- **Design:** how it behaves, and the parts of the how they decided.
- **Requirements:** a list numbered `- **R1:** ...`, `- **R2:** ...`. Each is one thing someone
  can observe, with its exact values: the input or condition and the
  result, the message, the limit. The plan hands these to tasks and the
  build has a test for each one, so what is not here is not checked.
  An example and the rule it illustrates must agree.
- **UI map** (below).
- **Left to the builder.**
- **My calls:** what you decided that they didn't, so they can check it.

**UI map.** Implementers build UI badly when they improvise it, so every
piece of UI the change touches is found now and drawn before the plan.
Read `../mocking-up-ui/references/ui-map.md` and build the map from the
code: every screen, component and state the change touches, with the
file that renders it, and `draw` or `skip: <reason>` for each. Ask, in
one message, about screens the flow implies and nobody requested (a
confirmation, an empty state, an error page); don't add or drop them on
your own. When nothing a user sees changes, the section says
`No front-end changes.`

**Builder check**, for a project rather than a small change: before you
hand the doc over, dispatch a fresh subagent with
`builder-check-prompt.md`. Put in the doc what the conversation already
answers, settle the minor points as your calls, and bring the questions
only your human partner can answer in one message.

## The gate

Nothing is built until your human partner approves the design doc:
no product code, scaffolding, installs or implementation skill. Then,
if the UI map has rows marked `draw`, invoke mocking-up-ui. Once every
row is a chosen mockup or a skip, invoke writing-plans.
