# Antigravity role table

Read the selected mode column for the actual job. For Default use the
owner's exact model and effort. For a preset, translate the cell using this
list and check availability with `agy models`. If the helper model is missing,
refused or unsupported, follow the [helper fallback](../SKILL.md#helper-fallback).
Omit `Model` to inherit an eligible main model. Never step down the table.

The presets follow one table by difficulty level (owner-approved, 1.5.1):

| Level | Peak | Balanced | Lean | Economy |
| --- | --- | --- | --- | --- |
| Lead | Neon · High | Neon · High | Helium · XHigh | Helium · High |
| Hardest | Neon · XHigh | Neon · High | Helium · XHigh | Helium · High |
| Core | Neon · High | Helium · XHigh | Helium · High | Helium · High |
| Routine | Helium · XHigh | Helium · High | Helium · Medium | Helium · Medium |
| Chores | Helium · Low | Helium · Low | Helium · Low | Helium · Low |

Levels: lead = `parent-coordinator`, `workflow-coordinator`; hardest =
`hardest-tasks`, `acceptance-auditor`, `integration-owner`, `correctness-reviewer`;
chores = `findings-consolidator`, `reflect-synthesizer`, `reflect-tooling`,
`reflect-divergent`, `status-monitor`, `learning-curator`; routine = the `how-*`
jobs, validation, visual, browser, simulator, emulator, device and QA runners,
`design-system-reviewer` and `accessibility-reviewer`; every other job is core.
Swarm and arena workers use their real job's row. Carbon is in no default cell;
the owner may choose Carbon · High only for Peak `hardest-tasks` or
`acceptance-auditor`. These defaults are research-based and provisional: a local
Balanced trial (2 Jan 2027, main agent `gemini-4-neon-high`) passed for bug-fix
on `gemini-helium-xhigh`, how-explorer on `gemini-helium-high` and
findings-consolidator on `gemini-helium-low`, each seen in the transcript; other
modes and the design jobs are untested.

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
parent-coordinator	coordination	owner's exact choice	Neon · High	Neon · High	Helium · XHigh	Helium · High
workflow-coordinator	coordination	owner's exact choice	Neon · High	Neon · High	Helium · XHigh	Helium · High
integration-owner	coordination	owner's exact choice	Neon · XHigh	Neon · High	Helium · XHigh	Helium · High
findings-consolidator	coordination	owner's exact choice	Helium · Low	Helium · Low	Helium · Low	Helium · Low
why-synthesizer	coordination	owner's exact choice	Neon · High	Helium · XHigh	Helium · High	Helium · High
reflect-synthesizer	coordination	owner's exact choice	Helium · Low	Helium · Low	Helium · Low	Helium · Low
feature	engineering	owner's exact choice	Neon · High	Helium · XHigh	Helium · High	Helium · High
refactoring	engineering	owner's exact choice	Neon · High	Helium · XHigh	Helium · High	Helium · High
bug-fix	engineering	owner's exact choice	Neon · High	Helium · XHigh	Helium · High	Helium · High
perf-issue	engineering	owner's exact choice	Neon · High	Helium · XHigh	Helium · High	Helium · High
hillclimb	engineering	owner's exact choice	Neon · High	Helium · XHigh	Helium · High	Helium · High
hardest-tasks	engineering	owner's exact choice	Neon · XHigh	Neon · High	Helium · XHigh	Helium · High
how-explorer	engineering	owner's exact choice	Helium · XHigh	Helium · High	Helium · Medium	Helium · Medium
how-explainer	engineering	owner's exact choice	Helium · XHigh	Helium · High	Helium · Medium	Helium · Medium
why-investigators	engineering	owner's exact choice	Neon · High	Helium · XHigh	Helium · High	Helium · High
reflect-tooling	engineering	owner's exact choice	Helium · Low	Helium · Low	Helium · Low	Helium · Low
swarm-workers	engineering	owner's exact choice	Uses its real job's row	Uses its real job's row	Uses its real job's row	Uses its real job's row
bug-triager	engineering	owner's exact choice	Neon · High	Helium · XHigh	Helium · High	Helium · High
judgment-and-prose	design	owner's exact choice	Neon · High	Helium · XHigh	Helium · High	Helium · High
reflect-divergent	design	owner's exact choice	Helium · Low	Helium · Low	Helium · Low	Helium · Low
arena-runners	design	owner's exact choice	Uses its real job's row	Uses its real job's row	Uses its real job's row	Uses its real job's row
architect-runners	design	owner's exact choice	Neon · High	Helium · XHigh	Helium · High	Helium · High
ux-flow-designer	design	owner's exact choice	Neon · High	Helium · XHigh	Helium · High	Helium · High
ui-designer	design	owner's exact choice	Neon · High	Helium · XHigh	Helium · High	Helium · High
design-system-reviewer	design	owner's exact choice	Helium · XHigh	Helium · High	Helium · Medium	Helium · Medium
interaction-designer	design	owner's exact choice	Neon · High	Helium · XHigh	Helium · High	Helium · High
accessibility-reviewer	design	owner's exact choice	Helium · XHigh	Helium · High	Helium · Medium	Helium · Medium
validation-runner	verification	owner's exact choice	Helium · XHigh	Helium · High	Helium · Medium	Helium · Medium
visual-reviewer	verification	owner's exact choice	Helium · XHigh	Helium · High	Helium · Medium	Helium · Medium
browser-qa	verification	owner's exact choice	Helium · XHigh	Helium · High	Helium · Medium	Helium · Medium
simulator-qa	verification	owner's exact choice	Helium · XHigh	Helium · High	Helium · Medium	Helium · Medium
emulator-qa	verification	owner's exact choice	Helium · XHigh	Helium · High	Helium · Medium	Helium · Medium
physical-device-qa	verification	owner's exact choice	Helium · XHigh	Helium · High	Helium · Medium	Helium · Medium
qa-runner	verification	owner's exact choice	Helium · XHigh	Helium · High	Helium · Medium	Helium · Medium
how-critics	review	owner's exact choice	Helium · XHigh	Helium · High	Helium · Medium	Helium · Medium
reflect-judgment	review	owner's exact choice	Neon · High	Helium · XHigh	Helium · High	Helium · High
arena-cross-judge-pool	review	owner's exact choice	Neon · High	Helium · XHigh	Helium · High	Helium · High
interrogate-reviewers	review	owner's exact choice	Neon · High	Helium · XHigh	Helium · High	Helium · High
correctness-reviewer	review	owner's exact choice	Neon · XHigh	Neon · High	Helium · XHigh	Helium · High
scope-reviewer	review	owner's exact choice	Neon · High	Helium · XHigh	Helium · High	Helium · High
acceptance-auditor	review	owner's exact choice	Neon · XHigh	Neon · High	Helium · XHigh	Helium · High
status-monitor	operations-learning	owner's exact choice	Helium · Low	Helium · Low	Helium · Low	Helium · Low
learning-curator	operations-learning	owner's exact choice	Helium · Low	Helium · Low	Helium · Low	Helium · Low
```
