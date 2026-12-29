# Antigravity role table

Read the selected mode column for the actual job. For Default use the
owner's exact model and effort. For a preset, translate the cell using this
list and check availability with `agy models`. If the helper model is missing,
refused or unsupported, follow the [helper fallback](../SKILL.md#helper-fallback).
Omit `Model` to inherit an eligible main model. Never step down the table.

| Cell | CLI model ID | `invoke_subagent` `Model` |
| --- | --- | --- |
| Carbon · High | `gemini-4-carbon-high` | `Gemini Carbon (High)` |
| Helium · High | `gemini-helium-high` | `Gemini Helium (High)` |
| Helium · Low | `gemini-helium-low` | `Gemini Helium (Low)` |
| Helium · Medium | `gemini-helium-medium` | `Gemini Helium (Medium)` |
| Helium · XHigh | `gemini-helium-xhigh` | `Gemini Helium (XHigh)` |
| Hydrogen · Low | `gemini-4-hydrogen-low` | `Gemini Hydrogen (Low)` |
| Hydrogen · Medium | `gemini-4-hydrogen-medium` | `Gemini Hydrogen (Medium)` |
| Hydrogen · XHigh | `gemini-4-hydrogen-xhigh` | `Gemini Hydrogen (XHigh)` |
| Neon · High | `gemini-4-neon-high` | `Gemini Neon (High)` |
| Neon · Medium | `gemini-4-neon-medium` | `Gemini Neon (Medium)` |
| Neon · XHigh | `gemini-4-neon-xhigh` | `Gemini Neon (XHigh)` |

```tsv
role	group	default	peak	balanced	lean	economy
parent-coordinator	coordination	owner's exact choice	Neon · XHigh	Neon · High	Helium · XHigh	Helium · Medium
workflow-coordinator	coordination	owner's exact choice	Neon · XHigh	Neon · High	Helium · XHigh	Helium · Medium
integration-owner	coordination	owner's exact choice	Neon · XHigh	Neon · High	Helium · XHigh	Helium · Medium
findings-consolidator	coordination	owner's exact choice	Hydrogen · Low	Hydrogen · Low	Hydrogen · Low	Hydrogen · Low
why-synthesizer	coordination	owner's exact choice	Neon · XHigh	Neon · High	Helium · XHigh	Helium · Medium
reflect-synthesizer	coordination	owner's exact choice	Hydrogen · Low	Hydrogen · Low	Hydrogen · Low	Hydrogen · Low
feature	engineering	owner's exact choice	Neon · XHigh	Neon · High	Helium · High	Helium · Medium
refactoring	engineering	owner's exact choice	Neon · XHigh	Neon · High	Helium · XHigh	Helium · Medium
bug-fix	engineering	owner's exact choice	Neon · XHigh	Neon · High	Helium · XHigh	Helium · Medium
perf-issue	engineering	owner's exact choice	Neon · XHigh	Neon · High	Helium · XHigh	Helium · Medium
hillclimb	engineering	owner's exact choice	Neon · XHigh	Neon · High	Helium · XHigh	Helium · Medium
hardest-tasks	engineering	owner's exact choice	Carbon · High	Neon · XHigh	Neon · High	Helium · High
how-explorer	engineering	owner's exact choice	Neon · XHigh	Neon · High	Helium · XHigh	Helium · Medium
how-explainer	engineering	owner's exact choice	Neon · XHigh	Neon · High	Helium · XHigh	Helium · Medium
why-investigators	engineering	owner's exact choice	Neon · XHigh	Neon · High	Helium · XHigh	Helium · Medium
reflect-tooling	engineering	owner's exact choice	Hydrogen · Low	Hydrogen · Low	Hydrogen · Low	Hydrogen · Low
swarm-workers	engineering	owner's exact choice	Uses its real job's row	Uses its real job's row	Uses its real job's row	Uses its real job's row
bug-triager	engineering	owner's exact choice	Neon · XHigh	Neon · High	Helium · XHigh	Helium · Medium
judgment-and-prose	design	owner's exact choice	Neon · XHigh	Neon · High	Helium · XHigh	Helium · Medium
reflect-divergent	design	owner's exact choice	Hydrogen · Low	Hydrogen · Low	Hydrogen · Low	Hydrogen · Low
arena-runners	design	owner's exact choice	Uses its real job's row	Uses its real job's row	Uses its real job's row	Uses its real job's row
architect-runners	design	owner's exact choice	Neon · Medium	Neon · High	Helium · High	Helium · Medium
ux-flow-designer	design	owner's exact choice	Neon · XHigh	Neon · High	Helium · Low	Helium · Medium
ui-designer	design	owner's exact choice	Neon · XHigh	Neon · High	Helium · Low	Helium · Low
design-system-reviewer	design	owner's exact choice	Neon · XHigh	Neon · High	Helium · XHigh	Helium · Medium
interaction-designer	design	owner's exact choice	Neon · XHigh	Neon · High	Helium · Medium	Helium · Low
accessibility-reviewer	design	owner's exact choice	Helium · High	Helium · High	Helium · Medium	Helium · Medium
validation-runner	verification	owner's exact choice	Neon · XHigh	Neon · High	Helium · XHigh	Helium · Medium
visual-reviewer	verification	owner's exact choice	Neon · XHigh	Neon · High	Helium · XHigh	Helium · Medium
browser-qa	verification	owner's exact choice	Hydrogen · Low	Hydrogen · Low	Hydrogen · Low	Hydrogen · Low
simulator-qa	verification	owner's exact choice	Neon · XHigh	Neon · High	Helium · XHigh	Helium · Medium
emulator-qa	verification	owner's exact choice	Neon · XHigh	Neon · High	Helium · XHigh	Helium · Medium
physical-device-qa	verification	owner's exact choice	Helium · High	Helium · High	Helium · Medium	Helium · Medium
qa-runner	verification	owner's exact choice	Neon · XHigh	Neon · High	Helium · XHigh	Helium · Medium
how-critics	review	owner's exact choice	Neon · XHigh	Neon · High	Helium · Low	Helium · Medium
reflect-judgment	review	owner's exact choice	Neon · Medium	Neon · High	Helium · XHigh	Helium · Low
arena-cross-judge-pool	review	owner's exact choice	Neon · Medium	Neon · High	Helium · XHigh	Helium · Medium
interrogate-reviewers	review	owner's exact choice	Neon · Medium	Neon · High	Helium · High	Helium · Medium
correctness-reviewer	review	owner's exact choice	Neon · XHigh	Neon · High	Helium · High	Helium · Medium
scope-reviewer	review	owner's exact choice	Neon · XHigh	Neon · High	Helium · Low	Helium · Medium
acceptance-auditor	review	owner's exact choice	Carbon · High	Neon · XHigh	Neon · High	Helium · High
status-monitor	operations-learning	owner's exact choice	Hydrogen · Low	Hydrogen · Low	Hydrogen · Low	Hydrogen · Low
learning-curator	operations-learning	owner's exact choice	Hydrogen · Low	Hydrogen · Low	Hydrogen · Low	Hydrogen · Low
```
