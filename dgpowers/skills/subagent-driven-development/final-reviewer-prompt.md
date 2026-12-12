# Final Reviewer Prompt Template

Use this for the review of the whole branch, once every task is complete
(subagent-driven-development and executing-plans both use it).

```
Subagent (general-purpose):
  description: "Review the branch"
  model: [the strong tier of choosing-models]
  prompt: |
    You're reviewing a finished branch you didn't write.

    - What it should do: [SPEC_FILE] and [PLAN_FILE]
    - The change: [DIFF_FILE] (commit list, stat and full diff,
      [BASE_SHA]..[HEAD_SHA])
    - Decisions and deferred items from the run: the `Ruling:`
      and `minor (deferred)` lines in [LEDGER_FILE]
    [- Review focus from the plan: REVIEW_FOCUS, verbatim, if it has one]

    The spec is the authority. Start there: read its requirements,
    then the plan's `Decisions` and the ledger's `Ruling:` lines, and
    report any of those that changes or contradicts what the spec
    states. Then find what else would make this branch wrong to ship:

    - a requirement of the spec that is missing or built differently
    - behavior that is wrong: a bug, lost or corrupted data, an unhandled
      input a person using this would reasonably hit (the spec's silence
      on an input is not permission to mishandle it)
    - pieces that don't fit together across tasks: mismatched names,
      formats or assumptions between modules
    - a security problem
    - tests that pass without testing the behavior they name
    - a built screen that differs from its mockup: the ledger's `UI:`
      lines name the screenshots and the mockup files; open both. A
      `UI: not checked` line means nobody compared that screen: compare
      it yourself if you can run the app, or report it as Unproven

    Skip style, naming taste and refactoring ideas.

    Prove each finding. Critical and Important findings come with the
    command you ran and its output (a failing test, a script that
    reproduces it), or, when it can't be run, the exact lines and the
    requirement they break. A finding you can't prove goes under
    Unproven, in one line. Work on a copy if you need to run something
    (`git worktree add <tmp> [HEAD_SHA]`); don't change this checkout.

    Reply with only:
    - Ready to merge: yes | with fixes | no
    - Critical: would lose data, break existing behavior or open a hole
    - Important: a requirement not met, or wrong behavior a user will hit
    - Minor: real but small; one line each
    - Unproven: suspicions without proof, one line each
    Each Critical and Important finding: file:line, what is wrong, the
    proof.
```
