---
name: forge-principle-fix-root-causes
description: "Apply when debugging. Trace each symptom to its root cause and fix it there; reproduce first, ask why until you reach it, resist nil-check guards that silence crashes."
disable-model-invocation: true
license: MIT
---
# Fix Root Causes

Read [the shared Forge runtime](../workflow-orchestrator/references/forge-runtime.md) before dispatch or a runtime action. This skill supplies the method. The active Forge entry selects the profile router.

Trace every problem to its root cause and fix it there; do not paper over symptoms.

- Reproduce first, or you cannot verify your fix.
- Ask "why" until you reach the root cause.
- Do not add guards that only silence a crash, such as a nil check.
- Ask whether the state that triggered the symptom is legitimate. If it is, handle it where the code broke. If it should never exist, a guard, retry, swallowed error or clamped value there hides the bug, so find what produced it.
- If a workaround needs a paragraph-long comment to justify it, fix the code, not the comment.
- Grep for the same pattern and fix all instances.
- When stuck, instrument (add logging, read the actual error). Don't guess.
- When something fails after restart, suspect stale persistent state (config, caches, lock files, serialized state) before code. If clearing a state file restores behavior, prioritize state validation as the fix.

Trace related instances to understand the mechanism, but edit only the approved scope. Propose unrelated repairs separately and preserve compatibility checks until their invariant is established.

After an expensive investigation, use the existing [diagnostic evidence method](../bug-triage/SKILL.md#regression-and-diagnostic-evidence) to propose a cheap signal that would distinguish the next occurrence. Preserve task scope and avoid noisy or private telemetry.

Full text: [principle](../engineering-playbooks/references/principles/fix-root-causes.md).
