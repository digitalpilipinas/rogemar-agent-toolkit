---
name: forge-principle-make-operations-idempotent
description: "Apply when designing commands, lifecycle steps, or processing loops that run amid crashes, restarts, and retries. Converge to the same end state regardless of partial prior runs."
disable-model-invocation: true
license: MIT
---
# Make Operations Idempotent

Read [the shared Forge runtime](../workflow-orchestrator/references/forge-runtime.md) before dispatch or a runtime action. This skill supplies the method. The active Forge entry selects the profile router.

Every state-mutating operation must converge to the correct state however many times it runs and wherever it starts from.

- Convergent startup: scan for existing state, clean stale artifacts, adopt live sessions
- Content-based cleanup: compare by content equivalence, not creation order
- Self-healing locks: treat a lock or crash artifact as stale only when its owner is gone (for example, its PID no longer runs)
- Idempotent scheduling: failed work respawns cleanly, fresh input regenerated after each cycle

Derive each step from the current state and the goal, not from what the last run did.

Test it: what happens if this runs twice in a row, or the previous run crashed at any possible point? Does re-execution converge to the same end state? If any answer is "it depends on what state was left behind," the operation needs a reconciliation step.

Full text: [principle](../engineering-playbooks/references/principles/make-operations-idempotent.md).
