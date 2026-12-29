---
name: forge-principle-separate-before-serializing-shared-state
description: "Apply when concurrent actors might write to the same file, branch, key, or state object. Eliminate the sharing first; serialize structurally only when one shared writer is a real invariant."
disable-model-invocation: true
license: MIT
---
# Separate Before Serializing Shared State

Read [the shared Forge runtime](../workflow-orchestrator/references/forge-runtime.md) before dispatch or a runtime action. This skill supplies the method. The active Forge entry selects the profile router.

1. **Identify shared mutable state** (files both read and write, branches both push to, APIs both define and consume).
2. **Default: eliminate the shared write target.** Do these actors need one canonical object, or are they publishing independent facts? Give each actor its own owned file, key, branch, or state directory, and merge only at the read/reporting boundary. Two workers writing their own `lastX` field into one `state.json` is still shared mutation.
3. **Only when one shared write target is a real invariant, serialize access structurally** (lockfiles, sequential phases, exclusive ownership, single-writer actor, or atomic compare-and-swap). Instructions and conventions are not concurrency control. Treat "we need a lock" as a design smell to check, not as the default answer.

Full text: [principle](../engineering-playbooks/references/principles/separate-before-serializing-shared-state.md).
