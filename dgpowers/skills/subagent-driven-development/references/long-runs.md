# Keeping a Long Run Alive

Part of subagent-driven-development, read by executing-plans too. A
plan can run for hours, and what stops it is rarely the code: the
machine sleeps, a database the suite needs goes down, a reboot cuts
agents off. In one five-day run something was working for under 18 of
120 hours.

**Before Task 1:**

- Ask for the machine to stay awake. In the Claude desktop app use its
  keep-awake tool (`mcp__ccd_host__request_keep_awake`, which may need
  loading). Elsewhere tell your human partner in one line that the run
  needs the machine awake and plugged in; don't start a keep-awake
  process yourself. Ledger `Keep-awake: on` or `Keep-awake: asked the
  user`.
- Find what the suite needs besides the code (database, containers,
  seeded data) and ledger each with the command that checks it.

**Before Task 1 and before sending agents out:** run those checks, each
with a short timeout. Bring a down service back only with the project's
own documented command for its local environment; anything else, ask.
Never send agents into a broken environment.

**A command that goes quiet for minutes** means check the services
before waiting longer.

**After a sleep, a reboot or a crash:** run the checks, then
`bash scripts/task-worktree list PLAN_FILE`, then read the ledger
([resuming.md](resuming.md)). Uncommitted work in a task's worktree is
still there.
