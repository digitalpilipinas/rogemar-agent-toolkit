---
name: forge-swarm
description: "Check that the host and owner allow helpers first; not for one-agent hosts. Fan out N parallel workers, drain them, and return one report. Use for $forge-swarm, 'swarm this', or parallel coverage, races, gauntlets, and exploration."
license: MIT
---
# Swarm

Check that the host and owner allow helpers before starting; not for one-agent hosts. If helpers are unavailable or forbidden, do not swarm; run the needed checks sequentially and disclose single-agent coverage.

## Forge execution contract

Read [the shared Forge runtime](../workflow-orchestrator/references/forge-runtime.md) before dispatch or a runtime action. This skill supplies the method. The active Forge entry selects the profile router.

Coordinate bounded coverage, races, or mixed exploration and return one report.

For a selected broad audit, migration or repeated-check workflow, apply
[the bounded dynamic method](../workflow-orchestrator/references/dynamic-workflows.md).
It defines independent package review, finding challenges, coverage gaps and
cumulative stopping budgets. Do not add this review pattern to unrelated races
or small tasks, and do not replace existing delivery review gates.

For standing lanes across agents and sessions under one lead, use run-agent-lanes when installed.

1. **Frame.** State the done predicate, deliverable, independent slices, and worker budget. For a race declare first-pass, rank-all, or best-of before dispatch. A requested total number is a coverage target, not permission to exceed concurrency.
2. **Request assignments.** Give `workflow-orchestrator` each slice, role hint `swarm-workers`, scope, acceptance, non-goals, stop condition, and verification. Resolve `swarm-workers` through the router under the active mode; without a mode, Codex uses its Balanced table and other harnesses use parent defaults and ceilings. Explicit user and host limits always apply. Read-only workers may share a checkout. Writers need isolated worktrees or sequential ownership. Do not assume cloud agents, background flags, or remote branches exist as tool parameters.
3. **Run and drain.** The orchestrator schedules the smallest useful rolling window within exposed limits. Use actual status tools; do not invent wakeups. Track every assignment to a terminal receipt. On failure, reassign a narrower slice or absorb it locally and record the coverage change.
4. **Aggregate.** Coverage requires evidence for every required slice. A race follows its declared selection rule. Missing slices remain gaps even when other workers pass. Inspect artifacts and reconcile overlapping findings.
5. **Report.** Return one compact table of slice, owner, result, evidence, and gaps. Use Verified, Partial, Blocked, or Unverified without fabricated scores or costs. A selected candidate still requires final integration verification.

Verification briefs name the exact candidate and comparison SHAs (plus the working-tree identity for uncommitted work). Measurement briefs also name the method, sample count, sample unit, ordering, environment and fixtures. Require those identities and actual observations in the receipt. A missing identity or mismatched method leaves coverage unverified; retry only when correction can supply the missing evidence. A worker reports every demonstrated in-scope defect, not only the first.
