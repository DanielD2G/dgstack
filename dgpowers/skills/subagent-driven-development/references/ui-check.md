# Checking built UI against its mockup

A task with a **UI:** block is not done when its tests pass: tests don't
see layout, grouping or copy. Before the task's completion line, look at
what was built next to the mockup it was built from.

## The check

1. Read [browsers.md](browsers.md) and pick the browser this session
   has. No browser: write `Task <N>: UI: not checked — no browser` to
   the ledger and stop here.
2. Run the app the way the project does (its dev command, in the
   background) and open the screen the task changed. A project that
   can't be run here (needs credentials, a device, a service that is
   down): `Task <N>: UI: not checked — <why>`.
3. For each state on the task's "States to reproduce" line, put the
   screen in that state and take a screenshot. Save it as
   `<ledger folder>/ui/task-<N>-<state>.png`. Do the desktop width, and
   the mobile width too when the mockup has one.
4. Open the mockup file in the same browser, in the same state and at
   the same width, and compare the two. What counts as a difference:
   - something on screen the mockup doesn't show, or the reverse
   - a different order, grouping or alignment of the parts
   - different copy: a label, a placeholder, an error text, a count
   - a state that looks or behaves differently (empty, error, loading,
     disabled, filled)
   - a new visual pattern where the project already has a component
   What doesn't: pixel offsets, and the mockup's stand-in data.
5. Fix each difference and take the screenshot again. A difference you
   keep on purpose (the mockup can't be built with the project's
   components, the spec says otherwise) is a `Ruling:` line.
6. Write one ledger line per state:
   `Task <N>: UI: <state> matches <mockup file> — <screenshot file>`.
7. Stop what you started (the dev server, your tab).

## Who does it

The implementer of the task, when it has a browser. A subagent often
doesn't: then its ledger line says `not checked — no browser`, and the
agent above it that does have one runs the check after merging the
task, before the final review is dispatched. The final reviewer gets
the ledger, so it sees the screenshots and every `not checked` line.
