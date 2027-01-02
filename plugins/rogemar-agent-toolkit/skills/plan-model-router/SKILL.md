---
name: plan-model-router
description: Resolve Codex task and worker profiles automatically within Forge through workflow-orchestrator. Use Default, Peak, Balanced, Lean, or Economy role mappings with exact-generation model availability, task-fit checks, and explicit dispatch arguments. Also use for standalone plan routing assessments.
---
# Plan Model Router

Read `references/forge-mode-status.md` from the installed `workflow-orchestrator`
skill and follow that shared contract at entry,
resume and dispatch: explicit request → task mode → saved preference; ask once
if none exists. Show role, model, effort, mode and evidence status without
repeated introductions. Setup inspection alone does not require a mode choice
or write preferences; apply the prompt when beginning an execution task.


This is the Codex implementation. Other harnesses use the installed
`universal-plan-model-router`; this script and its model catalogue are not a
portable fallback. Do not import Codex profiles into another harness.

Own model and effort resolution. `workflow-orchestrator` alone owns worker
selection, permissions, dispatch, and reconciliation. The user invokes
`codex-forge` or `integrated-workflow`; no separate router invocation is needed.

For every justified Forge worker assignment, follow
[dispatch-contract.md](references/dispatch-contract.md). Read the saved mode,
select a role for the actual task, run `scripts/resolve_profile.py`, then return
its qualified arguments to the orchestrator. A table lookup or a written model
recommendation is not dispatch. Reassess at a mode change or materially different
assignment. Keep simple direct work with the main agent; never spawn merely to
exercise a role or change the model.

The executable source is `scripts/routing_catalog.json`: five policies, parent
targets, the difficulty table and role levels, exact-generation model tiers and supported efforts, group defaults, role overrides and verified exceptions. Use `--list-modes`
and `--role-map` to inspect it. `references/role-evidence.json` records 215 historical
role/mode decisions, findings and focused validation; the executable catalogue
and role map define current presets. Read
[role-mapping.md](references/role-mapping.md) for contracts and evidence limits.

In a named mode, each helper follows its row of the mode's difficulty table
(Hardest, Core work, Routine, Chores), whatever lead was launched. The lead does
not cap a helper, and a research-based default does not need paired evidence; it
reports `research-default-provisional`. Consequential judgment uses at least the
Hardest row. A recorded failure moves the job up one row. Only current models are
assigned; retired models are rejected. Default preserves one exact user-selected
profile. Without a mode, named roles use the Balanced table exactly as in Balanced
mode: no lead copying, no lead ceiling and no paired-evidence rule. Explicit limits and actual availability
always apply. Never rename qualifications or explicit preferences across model generations;
old records stay as history, and retired models are never assigned.
Normalize Light to `low` and Extra High to `xhigh`.

Only an exact verified `hillclimb` or `hardest-tasks` exception can use a profile
outside the mode pool (the Balanced pool without a mode). The request must cite its evidence and explain the
difficult assignment. A provisional or failed record never authorizes dispatch.
A parent fallback is ordinary execution, not a replacement for independent review.
Normal hard work takes the Hardest row. Rank alternate
routine candidates by account-credit estimates, duration, then raw tokens; historical
worker-only usage is a proxy and excludes full coordination/retry/review costs.
Pass `implementation: true` for code-producing assignments and `consequential: true`
for security or architectural judgment within any role. Paired explanatory answers
cannot qualify implementation without the matching executable coding checks.
See [validation-v6.md](references/validation-v6.md) for the historical GPT-6 comparison,
fresh qualification and limitations. Return the qualification's actual scope:
a readiness answer is not runtime evidence, and a SQLite pass is not a UI test.
Fixture-bound qualifications and exact exceptions require the matching
`evidence_contract`; the dispatcher derives this from the actual work and proof.

Parent routing returns a proposal only. A saved mode cannot change the running
parent or existing workers. Apply a parent change only through a supported
current-task control and verify its effect; otherwise disclose that limitation.

For plan assessments beyond Forge role defaults, read
[routing-profiles.md](references/routing-profiles.md). Qualify the actual scope,
ambiguity, coupling, invariants, acceptance evidence, and rollback. Propose the
lowest sufficient available profile with an escalation trigger; a stronger
model never substitutes for required tests or review. Do not rewrite the plan
or duplicate its delivery gates.

For capability actions beyond model selection, use AQ-01 in the orchestrator's
`references/capability-lifecycle.md` when present. Model qualification does not
grant tool permissions. Preserve this router's native model evidence and limits;
the orchestrator remains the sole dispatcher.
