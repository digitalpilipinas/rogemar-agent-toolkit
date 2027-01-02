---
name: forge-principle-guard-the-context-window
description: "Apply when large outputs, long files, repeated reads or delegation make context handling material. Preserve sufficient evidence and reduce repeated work across the complete task."
disable-model-invocation: true
license: MIT
---
# Guard the Context Window

Read [the shared Forge runtime](../workflow-orchestrator/references/forge-runtime.md) before dispatch or a runtime action. This skill supplies the method. The active Forge entry selects the profile router.

Use the orchestrator's [context-efficiency contract](../workflow-orchestrator/references/context-efficiency.md).
Read enough source and failure evidence to make the next decision correctly.
Bulk alone does not justify delegation; a worker must earn its context and
coordination cost. Keep small common rules inline and substantial conditional
detail in references. Native compaction may free space while losing detail;
preserve durable task state and verify critical evidence after uncertain recovery.

Before starting a helper, budget the whole job including retries, give it
full context up front, and cap its scope (files, question, done, stop).

Full text: [principle](../engineering-playbooks/references/principles/guard-the-context-window.md).
