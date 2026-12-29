# Fix Root Causes





When debugging, do not paper over symptoms. Trace every problem to its root cause and fix it there.

**Why:** Symptom fixes accumulate. Each workaround makes the system harder to reason about, and the real bug remains. Root-cause fixes are slower upfront but reduce total debugging time.

**Pattern:**
- Reproduce first (if you can't reproduce it, you can't verify your fix)
- Ask "why" until you hit the root cause
- Resist the urge to add guards (adding a nil check to silence a crash is a symptom fix)
- Ask whether the state that triggered the symptom is legitimate. If it is, handle it where the code broke. If it should never exist, a guard, retry, swallowed error or clamped value there hides the bug, so find what produced it.
- If a workaround needs a paragraph-long comment to justify it, the code is wrong (fix the code, not the comment)
- Check for the pattern, not just the instance (grep for the same pattern, fix all instances)
- When stuck, instrument. Don't guess (add logging, read the actual error)

**Restart bugs: suspect state before code**

Code doesn't change between runs. State does. When something "fails after restart," suspect stale persistent state first: config files, caches, lock files, serialized state. If clearing a state file restores behavior, prioritize state validation as the fix.

Trace related instances to understand the mechanism, but edit only the approved scope. Propose unrelated repairs separately and preserve compatibility checks until their invariant is established.

After an expensive investigation, use the existing [diagnostic evidence method](../../../bug-triage/SKILL.md#regression-and-diagnostic-evidence) to propose a cheap signal that would distinguish the next occurrence. Preserve task scope and avoid noisy or private telemetry.
