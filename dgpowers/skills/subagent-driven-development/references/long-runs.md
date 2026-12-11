# Keeping a Long Run Alive

Part of subagent-driven-development, and read by executing-plans too.
Run both checks before Task 1, and the environment check again before
every wave.

A plan runs for hours. In a real five-day run, something was working for
under 18 of the 120 hours. The pipeline wasn't what stood still: the
machine slept and the API connection retried every fifteen minutes all
night, commands hung for ten to eighteen minutes waiting on a database
whose Docker had stopped, and a reboot cut six implementers off mid-wave
and wiped the development data that lived in memory. None of it was a
code problem, and all of it was cheaper to prevent than to recover from.

## 1. Keep the machine awake

Before Task 1, ask the harness to keep the computer awake for the run:

- In the Claude desktop app, use its keep-awake tool
  (`mcp__ccd_host__request_keep_awake`, a deferred tool you may need to
  load first). The user approves it.
- Elsewhere, there is usually no tool for it. Tell your human partner
  once, in one line, that a run this long needs the machine to stay awake
  and plugged in (on macOS, `caffeinate -dims` in a terminal of theirs
  does it), and carry on. Don't start a keep-awake process yourself
  without asking.

Ledger the outcome: `Keep-awake: on (desktop app)`, or `Keep-awake: asked
the user`.

## 2. Check the environment the suite needs

The project's test suite usually needs more than the code: a database, a
container runtime, a cache, a dev server, seeded data. Find out what from
the plan's Global Constraints, the Makefile or package scripts, the
compose file and the README, and write one ledger line listing them,
with the command that checks each (`docker info`, `pg_isready`, a port
check, a quick query for the seed).

Before Task 1 and before dispatching each wave:

- Run those checks, each with a short timeout (10 to 20 seconds). A check
  that hangs counts as down; never sit in a wait for a service.
- **All up:** dispatch.
- **Something is down:** bring it back with the project's own documented
  command (the compose `up`, the Make target that starts the database,
  migrate and seed) when that command only touches this project's local
  development environment. Anything else (a shared or remote database,
  installing software, a command you'd have to invent) stops you: ask
  your human partner, with the exact command you would run.
- Never dispatch implementers into a broken environment: each one burns
  its turns discovering the same outage, and its test evidence means
  nothing.

**A command that hangs mid-run** (a test run, a migration, a merge's
suite run going quiet for minutes) is a signal to check the services
before waiting longer, not after.

## 3. When the run was cut anyway

After a sleep, a reboot or a crash, before anything else: run the
environment checks, then `bash scripts/task-worktree list PLAN_FILE`,
then read the ledger (references/resuming.md). Work left uncommitted in
a task's worktree is still there; resume that task's implementer in it
instead of starting the task over.
