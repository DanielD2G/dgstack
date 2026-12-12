# Resuming From an Existing Ledger

Part of subagent-driven-development. This plan's workspace already has
a ledger at `<workspace>/progress.md`.

If its first line names your plan file, the run was started before:
tasks with a `Task <N>: complete` line are done. Run the environment
checks from long-runs.md, then start the implementer as usual; it reads
the same ledger, picks up at the first task without a line, and learns
from the `Notes:` and `Ruling:` lines what the run before it found. A ledger
whose first line names a different plan file is another plan's
progress: leave it and start your own.

A `Task <N>: started (worktree …)` line with no `complete` line is a
parallel task that was cut off. Its worktree and any commits on its
branch are still there (`bash scripts/task-worktree list PLAN_FILE`);
tell the implementer so in its prompt, so it finishes that task where
it stands instead of starting it over.

If the ledger already has a `Final review:` line, the tasks are done:
go to the final review's next step.
