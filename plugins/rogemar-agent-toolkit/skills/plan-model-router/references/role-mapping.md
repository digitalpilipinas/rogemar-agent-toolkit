# Forge role mapping

The router owns the model catalogue and these assignments. [The 215 retained decisions](role-evidence.json) record each playbook purpose, actual responsibility, prior selection, candidate, fallback, qualification, failures and measured usage. [The comparison](validation-v6.md) separates historical results, the new benchmark and scoped qualification.

Default is the exact user-selected available profile. In a named mode, every helper follows the mode's difficulty table below, whatever lead the owner launched: the lead's model and reasoning no longer cap a helper, and a helper's default no longer needs paired evidence. The six consequential judging roles use the Hardest row, and `consequential: true` lifts any role to at least that row. Main-owned responsibilities do not create extra agents. Swarm/Arena resolve each participant's actual function. Without a named mode, named roles use the Balanced column exactly as in Balanced mode (owner decision, 2 Jan 2027): no lead copying, no lead ceiling and no paired-evidence rule.

Only current models are assigned: GPT-6.3 Astra, GPT-6.2 Sol, GPT-6.1 Terra and GPT-6 Luna. Retired models (GPT-6 Astra, GPT-6.1 Sol, GPT-6 Sol, GPT-5.6 Sol, GPT-5.6 Terra, GPT-5.6 Luna) are rejected as worker, consultant or Default profiles; their records stay as history.

## Difficulty table

These rows come from published benchmark scores and owner review (Artificial Analysis Coding Agent Index v2.1 and terminal-task results, read 2 January 2027). They are research-based defaults, marked provisional; no paired run has measured them. The four clerical roles with measured GPT-6 Luna / low passes keep that profile.

| Level | Peak | Balanced | Lean | Economy |
| --- | --- | --- | --- | --- |
| Lead (what you launch) | gpt-6.3-astra/xhigh | gpt-6.3-astra/high | gpt-6.3-astra/medium | gpt-6.2-sol/high |
| Hardest | gpt-6.3-astra/xhigh | gpt-6.3-astra/high | gpt-6.3-astra/high | gpt-6.2-sol/xhigh |
| Core work | gpt-6.3-astra/high | gpt-6.3-astra/medium | gpt-6.2-sol/high | gpt-6.2-sol/medium |
| Routine | gpt-6.3-astra/medium | gpt-6.2-sol/high | gpt-6.2-sol/medium | gpt-6.1-terra/high |
| Chores | gpt-6.1-terra/medium | gpt-6.1-terra/medium | gpt-6.1-terra/low | gpt-6.1-terra/low |

A recorded failure moves the job up one row: a failed default uses the next harder row, and again if that row also failed (a failed measured Luna chore first moves to the Chores row). `known_failures` stays as history. Where two rows differ in both model and effort, the published coding score orders them, for example GPT-6.3 Astra / medium (50) above GPT-6.2 Sol / high (47).

## Roles

`*` marks a research-based provisional default; other entries have measured evidence or are the lead. Qualified records now label a route (`qualified-for-tested-contract`); they are no longer required to use one.

| Role | Level | Default | Peak | Balanced | Lean | Economy |
| --- | --- | --- | --- | --- | --- | --- |
| `parent-coordinator` | Lead | Exact user choice | gpt-6.3-astra/xhigh | gpt-6.3-astra/high | gpt-6.3-astra/medium | gpt-6.2-sol/high |
| `workflow-coordinator` | Lead | Exact user choice | gpt-6.3-astra/xhigh | gpt-6.3-astra/high | gpt-6.3-astra/medium | gpt-6.2-sol/high |
| `integration-owner` | Lead | Exact user choice | gpt-6.3-astra/xhigh | gpt-6.3-astra/high | gpt-6.3-astra/medium | gpt-6.2-sol/high |
| `findings-consolidator` | Chores (measured Luna) | Exact user choice | gpt-6-luna/low | gpt-6-luna/low | gpt-6-luna/low | gpt-6-luna/low |
| `why-synthesizer` | Core | Exact user choice | gpt-6.3-astra/high * | gpt-6.3-astra/medium * | gpt-6.2-sol/high * | gpt-6.2-sol/medium * |
| `reflect-synthesizer` | Routine | Exact user choice | gpt-6.3-astra/medium * | gpt-6.2-sol/high * | gpt-6.2-sol/medium * | gpt-6.1-terra/high * |
| `feature` | Core | Exact user choice | gpt-6.3-astra/high * | gpt-6.3-astra/medium * | gpt-6.2-sol/high * | gpt-6.2-sol/medium * |
| `refactoring` | Core | Exact user choice | gpt-6.3-astra/high * | gpt-6.3-astra/medium * | gpt-6.2-sol/high * | gpt-6.2-sol/medium * |
| `bug-fix` | Core | Exact user choice | gpt-6.3-astra/high * | gpt-6.3-astra/medium * | gpt-6.2-sol/high * | gpt-6.2-sol/medium * |
| `perf-issue` | Hardest | Exact user choice | gpt-6.3-astra/xhigh * | gpt-6.3-astra/high * | gpt-6.3-astra/high * | gpt-6.2-sol/xhigh * |
| `hillclimb` | Hardest | Exact user choice | gpt-6.3-astra/xhigh * | gpt-6.3-astra/high * | gpt-6.3-astra/high * | gpt-6.2-sol/xhigh * |
| `hardest-tasks` | Hardest | Exact user choice | gpt-6.3-astra/xhigh * | gpt-6.3-astra/high * | gpt-6.3-astra/high * | gpt-6.2-sol/xhigh * |
| `how-explorer` | Core | Exact user choice | gpt-6.3-astra/high * | gpt-6.3-astra/medium * | gpt-6.2-sol/high * | gpt-6.2-sol/medium * |
| `how-explainer` | Routine | Exact user choice | gpt-6.3-astra/medium * | gpt-6.2-sol/high * | gpt-6.2-sol/medium * | gpt-6.1-terra/high * |
| `why-investigators` | Hardest | Exact user choice | gpt-6.3-astra/xhigh * | gpt-6.3-astra/high * | gpt-6.3-astra/high * | gpt-6.2-sol/xhigh * |
| `reflect-tooling` | Chores (measured Luna) | Exact user choice | gpt-6-luna/low | gpt-6-luna/low | gpt-6-luna/low | gpt-6-luna/low |
| `swarm-workers` | Actual task role | Actual task role | Actual task role | Actual task role | Actual task role | Actual task role |
| `bug-triager` | Core | Exact user choice | gpt-6.3-astra/high * | gpt-6.3-astra/medium * | gpt-6.2-sol/high * | gpt-6.2-sol/medium * |
| `judgment-and-prose` | Core | Exact user choice | gpt-6.3-astra/high * | gpt-6.3-astra/medium * | gpt-6.2-sol/high * | gpt-6.2-sol/medium * |
| `reflect-divergent` | Routine | Exact user choice | gpt-6.3-astra/medium * | gpt-6.2-sol/high * | gpt-6.2-sol/medium * | gpt-6.1-terra/high * |
| `arena-runners` | Actual task role | Actual task role | Actual task role | Actual task role | Actual task role | Actual task role |
| `architect-runners` | Hardest | Exact user choice | gpt-6.3-astra/xhigh * | gpt-6.3-astra/high * | gpt-6.3-astra/high * | gpt-6.2-sol/xhigh * |
| `ux-flow-designer` | Core | Exact user choice | gpt-6.3-astra/high * | gpt-6.3-astra/medium * | gpt-6.2-sol/high * | gpt-6.2-sol/medium * |
| `ui-designer` | Core | Exact user choice | gpt-6.3-astra/high * | gpt-6.3-astra/medium * | gpt-6.2-sol/high * | gpt-6.2-sol/medium * |
| `design-system-reviewer` | Core | Exact user choice | gpt-6.3-astra/high * | gpt-6.3-astra/medium * | gpt-6.2-sol/high * | gpt-6.2-sol/medium * |
| `interaction-designer` | Core | Exact user choice | gpt-6.3-astra/high * | gpt-6.3-astra/medium * | gpt-6.2-sol/high * | gpt-6.2-sol/medium * |
| `accessibility-reviewer` | Routine | Exact user choice | gpt-6.3-astra/medium * | gpt-6.2-sol/high * | gpt-6.2-sol/medium * | gpt-6.1-terra/high * |
| `validation-runner` | Routine | Exact user choice | gpt-6.3-astra/medium * | gpt-6.2-sol/high * | gpt-6.2-sol/medium * | gpt-6.1-terra/high * |
| `visual-reviewer` | Routine | Exact user choice | gpt-6.3-astra/medium * | gpt-6.2-sol/high * | gpt-6.2-sol/medium * | gpt-6.1-terra/high * |
| `browser-qa` | Routine | Exact user choice | gpt-6.3-astra/medium * | gpt-6.2-sol/high * | gpt-6.2-sol/medium * | gpt-6.1-terra/high * |
| `simulator-qa` | Routine | Exact user choice | gpt-6.3-astra/medium * | gpt-6.2-sol/high * | gpt-6.2-sol/medium * | gpt-6.1-terra/high * |
| `emulator-qa` | Routine | Exact user choice | gpt-6.3-astra/medium * | gpt-6.2-sol/high * | gpt-6.2-sol/medium * | gpt-6.1-terra/high * |
| `physical-device-qa` | Routine | Exact user choice | gpt-6.3-astra/medium * | gpt-6.2-sol/high * | gpt-6.2-sol/medium * | gpt-6.1-terra/high * |
| `qa-runner` | Routine | Exact user choice | gpt-6.3-astra/medium * | gpt-6.2-sol/high * | gpt-6.2-sol/medium * | gpt-6.1-terra/high * |
| `how-critics` | Hardest | Exact user choice | gpt-6.3-astra/xhigh * | gpt-6.3-astra/high * | gpt-6.3-astra/high * | gpt-6.2-sol/xhigh * |
| `reflect-judgment` | Hardest | Exact user choice | gpt-6.3-astra/xhigh * | gpt-6.3-astra/high * | gpt-6.3-astra/high * | gpt-6.2-sol/xhigh * |
| `arena-cross-judge-pool` | Hardest | Exact user choice | gpt-6.3-astra/xhigh * | gpt-6.3-astra/high * | gpt-6.3-astra/high * | gpt-6.2-sol/xhigh * |
| `interrogate-reviewers` | Hardest | Exact user choice | gpt-6.3-astra/xhigh * | gpt-6.3-astra/high * | gpt-6.3-astra/high * | gpt-6.2-sol/xhigh * |
| `correctness-reviewer` | Hardest | Exact user choice | gpt-6.3-astra/xhigh * | gpt-6.3-astra/high * | gpt-6.3-astra/high * | gpt-6.2-sol/xhigh * |
| `scope-reviewer` | Core | Exact user choice | gpt-6.3-astra/high * | gpt-6.3-astra/medium * | gpt-6.2-sol/high * | gpt-6.2-sol/medium * |
| `acceptance-auditor` | Hardest | Exact user choice | gpt-6.3-astra/xhigh * | gpt-6.3-astra/high * | gpt-6.3-astra/high * | gpt-6.2-sol/xhigh * |
| `status-monitor` | Chores (measured Luna) | Exact user choice | gpt-6-luna/low | gpt-6-luna/low | gpt-6-luna/low | gpt-6-luna/low |
| `learning-curator` | Chores (measured Luna) | Exact user choice | gpt-6-luna/low | gpt-6-luna/low | gpt-6-luna/low | gpt-6-luna/low |

Consequential roles: `architect-runners`, `interrogate-reviewers`, `reflect-judgment`, `arena-cross-judge-pool`, `acceptance-auditor`, `how-critics`. Their level is Hardest in the four presets (Default stays exact), and an explicit candidate or saved preference below the Hardest row is rejected.

## Task fit and consultants

Monitoring and clerical consolidation use the catalogue's Luna or Terra support profiles. They do not validate recommendations, select minimum scope, fix code or approve delivery. Analytical synthesis is a separate task. Browser/device-readiness prose is not proof of live operation; the single-form fixture is not a full design system or independent visual/accessibility audit.

Use the exact evidence contract for implementation. Database evidence cannot qualify UI work, and UI implementation roles reject the database contract. Consultant exceptions apply only to exact verified hillclimb/hardest-tasks profiles outside the mode pool, with a concrete practical need and matching evidence; retired-model consultants are history only. Explicit user hard limits still win. Max and supported Ultra remain available in Default; they are not table targets, because the published scores show no coding gain over XHigh for their extra cost.

Parent targets are proposals: the lead row is what the owner should launch. A saved mode or worker launch does not switch the running parent, and a different running lead does not block or change helper routing in a named mode.
