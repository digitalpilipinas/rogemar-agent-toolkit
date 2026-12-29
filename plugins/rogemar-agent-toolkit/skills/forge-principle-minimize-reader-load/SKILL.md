---
name: forge-principle-minimize-reader-load
description: "Apply when reviewing or shaping code that's hard to trace. Count layers between question and answer, and hidden state in the reader's head; collapse one-caller wrappers and shrink mutable scope."
disable-model-invocation: true
license: MIT
---
# Minimize Reader Load

Read [the shared Forge runtime](../workflow-orchestrator/references/forge-runtime.md) before dispatch or a runtime action. This skill supplies the method. The active Forge entry selects the profile router.

Minimize the work a reader must do on two independent axes, and guard both: layers to trace between question and answer, and hidden or mutable state to hold in their head.

- **Collapse layers** that do not earn their keep: wrappers with one caller, adapters with no second implementation, indirection introduced for a future that never came. Inline them.
- **Make adjacent layers change the abstraction.** Collapse pass-through layers that repeat the same methods and arguments.
- **Demand interface compression.** Prefer boundaries that hide meaningful decisions over a broad interface that hides little.
- **Shrink state scope:** prefer pure functions (returns over mutations), locals over fields, fields over module state, and module state over globals. Derive instead of sync.
- **Name the invariant at the boundary,** not in every consumer.
- Before adding a layer or a piece of state, ask: does this reduce reader load somewhere else by at least as much?

Test: can a new reader answer "where does X come from?" and "what can change X?" in under 30 seconds? If not, cut layers or cut state.

Full text: [principle](../engineering-playbooks/references/principles/minimize-reader-load.md).
