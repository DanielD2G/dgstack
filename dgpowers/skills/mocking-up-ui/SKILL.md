---
name: mocking-up-ui
description: Draws HTML mockups of every piece of front end a change will touch, before it is planned or built, so nobody improvises UI during implementation. Infers every screen the flow needs (asking when unsure), researches real references for the pieces that are new or complex, then draws 2 or 3 options per piece in the product's visual identity for the user to choose from. Covers new fields inside the existing component, modified components, new modals and screens, and every step of a multi-step flow. Use it when brainstorming hands over a design doc with a UI map, and whenever the user wants to see how a new field, control, modal, step or screen would look before building it ("dibujame cómo quedaría el campo nuevo", "maquetá el wizard antes de hacerlo", "mostrame opciones para meter este filtro en la tabla", "mock up the new settings step", "how would this field look in the checkout form?"). Not for redesigning an element for its own sake (improve-ui) or exploring brand-new looks (build-design).
---

# Mocking Up UI

Answer the user in the language they write to you in, not the language this skill is written in. The mockup copy uses the product's own language and tone.

Agents build front ends badly when they improvise: they invent spacing,
reach for colors and components the product doesn't have, drop states
and forget screens. This skill moves every visual decision to before
the plan, so the implementer copies a picture instead of inventing one.

You deliver, for every row of the UI map, an HTML mockup your human
partner chose, covering the states that row lists, or an explicit skip.

**Browser:** read `references/browsers.md` before the first page you
open. It sets which browser to use and what to do with none.

## The map

Read `references/ui-map.md`: the map's format, what gets drawn and what
gets skipped, and the coverage check you finish with.

- Coming from brainstorming, the design doc has a `## UI map`; read the
  whole doc.
- Called directly, build the map from the request and the code and
  write it to `ui-map.md` in the output folder.

Output folder: `docs/dgpowers/mockups/YYYY-MM-DD-<topic>/`, with the
spec's date and topic when there is one. One subfolder per piece. Never
overwrite earlier work.

**Find every screen.** A screen nobody listed is one the implementer
will invent. Walk the flow as the person using it and note everything
they'd see, including back, cancel, error, empty, limit, success and a
phone. For anything implied and not requested, ask in one message
before drawing; draw the ones they don't answer. In that message, show
the list of pieces and how many options each gets, so they can trim it:

| Piece | Research | Options |
|---|---|---|
| A new screen, modal, or the step that sets a flow's look | yes | 3 structures |
| A component or interaction the product doesn't have | yes | 2 or 3 |
| A field or control that follows an existing pattern | no | 2 placements |
| The other steps of a flow, once its look is picked | no | 1 |
| A small addition to an existing piece | no | 1, or a skip with a reason |

## The identity

Read `references/identity-extraction.md` and take enough to draw pieces
that look native: tokens, fonts, the icon set, the components involved
and a few siblings. Write `identity.md` and `tokens.json` in the run
folder. Don't start a dev server without asking.

From there: no new colors, fonts, icon sets, radii or shadows, and no
emojis. Icons are inline SVG from the product's set
(`references/icons.md` for missing ones). Something the identity truly
lacks is derived from existing tokens and recorded in `decision.md` as
a proposed token.

## The options

- For pieces marked for research, read `references/research.md` and
  study 4 to 8 real references for structure and interaction, not
  color. Write `<piece>/research.md`.
- For a component that changes, rebuild how it looks today as
  `<piece>/option-0-current.html`: the comparison and the frame. A new
  screen takes its shell from the closest existing one.
- Options for a piece differ in structure or placement, not color.
  Write them as `<piece>/option-N-<name>.html` following
  `references/html-rules.md`, then copy `assets/compare.html` to
  `<piece>/index.html` and fill in `TITLE` and `OPTIONS`.
- Copy the user or the design doc fixed goes in word for word. If you'd
  word it differently, ask when you show the options.

## Check before showing

- `find <run> \( -name 'option-[1-9]*.html' -o -name 'step-*.html' \) -exec python3 <skill-dir>/scripts/check_brand.py <run>/tokens.json {} +`
  lists colors, fonts and emojis outside the identity. Fix every hit
  except recorded proposed tokens.
- Open each file in the browser next to option 0: same product, the
  difference between options visible at a glance, every state renders,
  no console errors or overflow. With no browser, say it wasn't seen.
- Don't install anything to test a mockup.

## The choice

Show one piece, or one flow, at a time: the `index.html`, each option
in a line, your recommendation and why. They can mix options; build the
mix and show it. Once a flow's look is chosen, draw its other steps in
that direction and show them together.

Record each choice in `decision.md` (the chosen file, what was dropped
and why, screens they declined, proposed tokens) and in the design
doc's UI map, replacing `draw` with the chosen file's path. Commit the
mockups with the design doc. If they stop the drawing, mark the rest
`skipped by user`: those pieces reuse existing components and invent
nothing.

Finish with the coverage check from `references/ui-map.md`. Coming from
brainstorming, invoke writing-plans. Called directly, offer the plan or
the implementation; don't touch app code until they say so.
