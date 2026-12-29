---
name: forge-principle-foundational-thinking
description: "Apply before writing logic: choosing core types and data structures, sequencing scaffold-vs-feature work, asking what concurrent actors share. Get the data structures right so downstream code becomes obvious."
disable-model-invocation: true
license: MIT
---
# Foundational Thinking

Read [the shared Forge runtime](../workflow-orchestrator/references/forge-runtime.md) before dispatch or a runtime action. This skill supplies the method. The active Forge entry selects the profile router.

- Get the data shape right before writing logic. Define core types early, trace every access pattern, and choose structures that match the dominant paths.
- DRY the structure, not every line: types and data models should converge. Three similar statements still beat a premature abstraction. Prefer explicit over clever.
- Test behavior and edge cases, not line counts.
- Before sharing state between actors, ask "what happens if another actor modifies this concurrently?" If not "nothing", isolate.
- Scaffold first: if every later phase benefits from something (CI, linting, test infrastructure, shared types), do it first. Setup before features, tests before fixes.
- Subtraction comes before scaffolding: remove dead weight first, then lay foundations.
- Keep commits small and single-purpose.
- Each increment should land a coherent abstraction or deepen one that exists. Do not spread a new capability across callers as special-case coordination.

Full text: [principle](../engineering-playbooks/references/principles/foundational-thinking.md).
