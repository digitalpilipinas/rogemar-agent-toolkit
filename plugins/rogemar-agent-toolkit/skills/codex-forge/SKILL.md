---
name: codex-forge
description: Execute rigorous coding tasks with the full Forge engineering skill and playbook family. Use for Codex Forge, substantive implementation, diagnosis, refactoring, review, verification, or approved programme execution. Integrates with workflow-orchestrator and task-based Codex model routing.
license: MIT
---
# Codex Forge

At task start or resume, run [`project-readiness`](../project-readiness/SKILL.md) before planning or execution. It is read-only and quick when the project is ready.

Follow the [applicable method contract](../workflow-orchestrator/references/method-contract.md) at entry, every task handoff and delegation,
material changes, resume and acceptance. Select relevant methods automatically; preserve one owner,
required evidence and the original working fallback. Query the routing index only
for the current task; do not load or activate the whole catalog.

Read `references/forge-mode-status.md` from the installed `workflow-orchestrator`
skill and follow that shared contract at entry,
resume and dispatch: explicit request → task mode → saved preference; ask once
if none exists. Show role, model, effort, mode and evidence status without
repeated introductions. Setup inspection alone does not require a mode choice
or write preferences; apply the prompt when beginning an execution task.


Complete the shared mode contract’s bounded profile-evidence inspection before
reporting model/effort as unverified; distinguish requested, applied and verified
profiles rather than treating mode selection as a model switch.

Read [the runtime contract](references/codex-runtime.md) before runtime work.
`workflow-orchestrator` owns capability selection and every subagent dispatch.
`plan-model-router` owns model policy. `integrated-workflow` retains
approved programme and publication authority. The selected mode sets the lead to launch and each worker's difficulty-table row; the launched lead does not cap workers. Default uses one
exact user-selected profile. Without a named mode, named roles use the Balanced table.

The portable sibling is `universal-forge`; this entry retains tested Codex
bindings and its full native companions. Do not invoke both as execution owners.

## Automatic selection

When the project has a verification map or learning enrollment, apply the
shared checkpoint contract in the installed `engineering-playbooks/references/agent-friendly-workflow.md`
at task start or resume, acceptance, and verified completion. Select the needed
navigation, verifier and learning method automatically; the user need not name
each skill. Existing task scope, approval and publication authority still apply.

Invoke `$codex-forge` once with the desired outcome and constraints. Keep Forge
active for relevant follow-up work in this task until the user opts out. Select
and read the matching playbook and only the supporting skills needed by each
step; do not ask the user to remember or enumerate the family. Match the
subtask's evidence needs to installed specialist skills, including those outside
Forge, through `workflow-orchestrator`. A role is a task assignment, not a skill
command and not a reason to spawn a worker. Keep simple answers proportional.
Use hyphenated invocation IDs and picker labels (`$forge-how`, `$forge-setup`),
never spaced display titles as commands. Carry this selection intent in an
existing handoff when resuming; this is task context, not a background daemon.

For every justified new worker assignment, automatically use the orchestrator's
[router dispatch contract](../plan-model-router/references/dispatch-contract.md).
It runs the shared resolver and passes the resulting model and effort into the
native worker tool. Read [role-mapping.md](../plan-model-router/references/role-mapping.md)
for the five-mode role table and task-fit limits; the router's `--role-map` shows
group defaults and individual role contracts. Selecting a role does not
create an agent; simple work stays with the main agent.

Resolve explicit task mode, established task mode, then saved preference before each materially different assignment.
`$forge-setup Use default`, `Use peak`, `Use balanced`, `Use lean`, or `Use economy`
configures the requested mode. `sprint` remains an alias for Economy. A task-only mode request stays in task context. The router
checks the pool, current backend, task fit, and any explicit user limits together.
If the requested worker model is unavailable or refused, follow the
[helper fallback](../workflow-orchestrator/references/forge-mode-status.md#helper-fallback)
in dispatch rule 6. Keep other ineligible assignments with the main agent
and report missing independent evidence.
Adapt the desired parent to the mode; apply it only through a supported current-task
model control, or report that the parent change still needs the user to apply it.

## Attribution

Codex Forge is inspired by and adapted from Lauren Tan (poteto)'s **PStack**
and **poteto-mode**, published in the [Cursor plugins repository](https://github.com/cursor/plugins/tree/12d587dfb20741cafc376c42c696c5f6e2a64487/pstack).
The original MIT attribution is preserved in `LICENSE.txt`. This is an independent
Codex adaptation; it does not imply endorsement or an unverified affiliation.

## Choose the work

Select the playbook below that matches the requested result. Carry its meaningful
steps and evidence into the existing task plan; mark inapplicable steps briefly.
Load only applicable principle files and companion skills. An engineering principle
is a decision aid, not permission to widen scope or impose unrelated work.

- Understand a subsystem with `forge-how`; reconstruct design history with
  `forge-why`. Use `forge-recall` for an explicitly requested context recovery.
- Model the data and affected boundaries before logic. Request `forge-architect`
  when a real architectural fork warrants it, and `forge-interrogate` when an
  independent adversarial review can resolve a consequential uncertainty.
- Request `forge-swarm` for justified coverage partitions and `forge-arena` for
  competing designs. The orchestrator decides whether fresh contexts earn their
  cost; the main agent remains an active writer and integrator.
- Use `forge-figure-it-out` when no bundled playbook fits. A standing approved
  programme uses the Orchestrate playbook inside `integrated-workflow`.
- Use `forge-unslop` and `forge-technical-writing` for their applicable prose
  surfaces, preserving the user's writing style. Use `forge-no-comments` only
  when the owner asks for comment cleanup or a focused comment review, and
  preserve unresolved safety and compatibility constraints. For skill authoring,
  use the installed Codex `skill-creator`, not a Cursor-format helper.
- Verify on the surface affected by the change using discovered native tools.
  Browser, terminal, and Argent device evidence are separate from source tests.
  Use `forge-create-verification-skill` when reusable verification is needed.
- Use Babysit for an explicit PR-status or remediation request. Shipping and
  Opening a PR apply only within the approved delivery route. Existing review
  gates and canonical finding dispositions remain authoritative.
- Use `forge-show-me-your-work` for useful decision evidence in long runs.
  Reflection and automation requests have their own skills; do not silently
  save memories, install tools, create jobs, or open side PRs.

## Execution discipline

Proceed through authorized reversible work. Investigate discoverable facts;
ask only for material unresolved owner decisions. A playbook invocation grants
no new external-action authority. Keep an unavailable service or required
runtime check visibly blocked and continue independent authorized work.

For each materially different package, the orchestrator requests a fresh model
fit assessment. In the four presets (not Default), workers follow the router's difficulty table whatever parent
was launched; consequential judgment uses at least the Hardest row. Only the router’s verified, exact role exceptions may leave
the mode pool for hillclimb/hardest-tasks when concretely needed and compliant with explicit user limits. Default has no automatic exceptions.
Without a mode, named roles use the Balanced table. Setup is optional;
`forge-setup` stores mode preferences; a real parent switch is a separate
runtime action whose outcome must be verified.
Reconcile the actual diff, executable evidence, and independently useful review
before acceptance. Never infer delivery from a worker summary or a green badge.

## Principles

Read the relevant file from [the shared principle index](../engineering-playbooks/references/principles.md) in full for any principle you apply. Each entry names when it applies.

**Core**

- **[Laziness Protocol](../engineering-playbooks/references/principles/laziness-protocol.md)**. Refactoring, sizing a diff, or tempted to add abstractions, layers, or signal threading. Bias to deletion and the smallest change that solves the problem.
- **[Foundational Thinking](../engineering-playbooks/references/principles/foundational-thinking.md)**. Before writing logic: core types and data structures, scaffold-vs-feature sequencing, what concurrent actors share.
- **[Redesign from First Principles](../engineering-playbooks/references/principles/redesign-from-first-principles.md)**. Integrating a new requirement into an existing design. Redesign as if it had been foundational from day one.
- **[Subtract Before You Add](../engineering-playbooks/references/principles/subtract-before-you-add.md)**. Sequencing an addition, refactor, or rewrite. Remove dead weight first, then build on the simpler base.
- **[Minimize Reader Load](../engineering-playbooks/references/principles/minimize-reader-load.md)**. Reviewing or shaping code that's hard to trace. Count layers and hidden state, collapse one-caller wrappers, shrink mutable scope.
- **[Outcome-Oriented Execution](../engineering-playbooks/references/principles/outcome-oriented-execution.md)**. Planned rewrites and migrations with explicit phase boundaries. Converge on the approved target while preserving required client and data compatibility.
- **[Experience First](../engineering-playbooks/references/principles/experience-first.md)**. Product, UX, or feature-scope tradeoffs. Choose user delight over implementation convenience.
- **[Exhaust the Design Space](../engineering-playbooks/references/principles/exhaust-the-design-space.md)**. A novel interaction or architectural decision with no precedent. Compare credible alternatives; prototype only the material uncertainty.
- **[Build the Lever](../engineering-playbooks/references/principles/build-the-lever.md)**. Repeated work or a meaningful verification gap. Use a reusable tool when it materially improves correctness or repeated work.

**Architecture**

- **[Model the Domain](../engineering-playbooks/references/principles/model-the-domain.md)**. Writing stateful logic, or code that branches a lot or repeats a shape assumption across files. Encode the domain in a structure (state machine, typed model, table or registry, reducer, boundary, the right collection) instead of scattered conditionals.
- **[Boundary Discipline](../engineering-playbooks/references/principles/boundary-discipline.md)**. Wiring validation, error handling, or framework adapters. Guards at system boundaries, trust internal types, keep business logic pure.
- **[Type System Discipline](../engineering-playbooks/references/principles/type-system-discipline.md)**. Designing types or a signature in any typed language. Make illegal states unrepresentable, brand primitives, parse external data at boundaries.
- **[Make Operations Idempotent](../engineering-playbooks/references/principles/make-operations-idempotent.md)**. Designing commands, lifecycle steps, or loops that run amid crashes and retries. Converge to the same end state.
- **[Migrate Callers Then Delete Legacy APIs](../engineering-playbooks/references/principles/migrate-callers-then-delete-legacy-apis.md)**. Introducing a new internal API while old callers exist. Migrate controlled callers together; remove legacy APIs only when compatibility permits.
- **[Separate Before Serializing Shared State](../engineering-playbooks/references/principles/separate-before-serializing-shared-state.md)**. Concurrent actors might write the same file, branch, key, or object. Eliminate the sharing first.

**Verification**

- **[Attack the Premise](../engineering-playbooks/references/principles/attack-the-premise.md)**. Repeated failed fixes share an assumption. Name it and run a discriminating check before another fix.
- **[Test Behavior, Not Implementation](../engineering-playbooks/references/principles/test-behavior-not-implementation.md)**. Adding or reviewing tests. Detect meaningful defects while preserving valid negative, security, schema and static contracts.

- **[Prove It Works](../engineering-playbooks/references/principles/prove-it-works.md)**. After a task, before declaring done. Verify against the real artifact, not a proxy or "it compiles".
- **[Fix Root Causes](../engineering-playbooks/references/principles/fix-root-causes.md)**. Debugging. Trace each symptom to its root cause, reproduce first, ask why until you reach it.
- **[Sequence Work into Verifiable Units](../engineering-playbooks/references/principles/sequence-verifiable-units.md)**. Multi-step work (sweeps, migrations, runs of similar edits) and how you stack commits and PRs. Break work into small units that each end in a check, verify each before the next, and order delivery so the sequence proves itself.

**Delegation**

- **[Guard the Context Window](../engineering-playbooks/references/principles/guard-the-context-window.md)**. Large outputs, long files, repeated reads or delegation make context handling material. Preserve sufficient evidence and reduce repeated work across the complete task.
- **[Never Block on the Human](../engineering-playbooks/references/principles/never-block-on-the-human.md)**. Tempted to ask "should I do X?" on reversible work. Proceed, present the result, let the human course-correct.

**Meta**

- **[Encode Lessons in Structure](../engineering-playbooks/references/principles/encode-lessons-in-structure.md)**. You catch yourself writing the same instruction a second time. Encode it as a lint, metadata flag, runtime check, or script instead of more text.

## Playbooks

Each playbook preserves a PStack task method with Codex runtime and authority
adaptations. Read the selected file in full. The Opening a PR helper is included
in addition to the 22 task playbooks.

- **Investigation.** Read-only question: how does X work, why was Y built this way, are we sure about Z, should we do X or Y. `playbooks/investigation.md`.
- **Bug fix.** A reported defect to reproduce, root-cause, and fix with runtime evidence. `playbooks/bug-fix.md`.
- **Perf issue.** A measured slowness to trace and improve against a baseline. `playbooks/perf-issue.md`.
- **Hillclimb.** Sustained, scientific improvement of one metric against a target: loop hypotheses with before/after measurement, a decision log, and one verified record per accepted win; commit only within authority. Distinct from Perf issue, which is a one-off fix. `playbooks/hillclimb.md`.
- **Runtime forensics.** Diagnose a runtime symptom (leak, idle-CPU spin, glitch) from live instrumentation. The deliverable is a diagnosis, not a fix. `playbooks/runtime-forensics.md`.
- **Trace forensics.** Diagnose a captured profiling artifact (cpuprofile, trace, spindump, heap snapshot) handed to you after the fact. The deliverable is a diagnosis, not a fix. `playbooks/trace-forensics.md`.
- **Feature.** New or changed behavior, built from a named data shape. `playbooks/feature.md`.
- **Refactoring.** A behavior-preserving change to structure or shape (rename, extract, inline, dedupe, move). `playbooks/refactoring.md`.
- **Prototype.** A throwaway sketch to make a design or behavioral decision cheaply, or to settle an empirical fork by observing it instead of asking the human ("prototype", "mock it up", "try this layout", "sketch it to decide"). `playbooks/prototype.md`.
- **Visual parity.** Pixel-exact UI equivalence: matching two implementations or migrating a styling system. `playbooks/visual-parity.md`.
- **Authoring or modifying a skill.** Writing or editing a SKILL.md. `playbooks/authoring-a-skill.md`.
- **Eval.** Testing how a skill, structure, or prompt change affects agent behavior before promoting it. `playbooks/eval.md`.
- **Babysit.** Driving a PR or a stack to merge-ready: conflicts, review threads, CI. `playbooks/babysit.md`.
- **Shipping.** The half after Babysit. Independently verifying a green stack, then landing the contiguous verified run bottom-up through `gh` by default or Origin when its CLI is available. `playbooks/shipping.md`.
- **Autonomous run.** A long task to drive to completion without stopping ("run until done", "/loop until X"). `playbooks/autonomous-run.md`.
- **Orchestrate.** A standing project handed to one coordinator chat: multi-day, many stacked PRs, bounded batches of subagents, minimal human turns ("run this whole project", "own this migration until it lands"). Distinct from Autonomous run, which drives one task to a predicate; work one agent could finish inside the session's budget routes there, not here, however program-shaped the phrasing sounds. `playbooks/orchestrate.md`.
- **Autopilot-full.** A queue of independent PRs run through the authorized delivery boundary: one owner per PR carries build through its authorized boundary, and the root swarm-verifies each merge-ready head before its owner merges ("autopilot this queue", "full autopilot", one-owner-per-PR programs). `playbooks/autopilot-full.md`.
- **Autopilot-stack.** A queue of changes built and verified with full autonomy, delivered as one linear reviewed base-branch stack the operator lands herself ("autopilot-stack", "stack them, don't ship", "build the stack, I'll land it"). `playbooks/autopilot-stack.md`.
- **Session pickup.** Resuming or taking over a prior agent's in-flight work from a transcript, cloud-agent URL, or pushed branch. `playbooks/session-pickup.md`.
- **Pause safely.** Suspending in-flight work cleanly so it can be resumed, on an explicit pause, going offline, a Codex restart, or imminent context compaction. The complement to Session pickup. Full steps: `playbooks/pause-safely.md`.
- **Multi-phase or multi-PR plan.** Work that spans phases or stacked PRs. `playbooks/multi-phase-plan.md`.
- **Worktree and simulator cleanup.** Reclaiming local disk by pruning merged or abandoned git worktrees and stale iOS simulators ("what's using my disk", "clean up worktrees", "prune safe-to-prune worktrees", "free up space", "delete old simulators"). `playbooks/worktree-cleanup.md`.
- **Opening a PR.** Use when PR creation is in the approved delivery route. `playbooks/opening-a-pr.md`.

Routine assignments, including implementation, may use qualified lower profiles.
Keep consequential judgment and coding-evidence checks with `plan-model-router`;
inspect its role ledger for qualification or a provisional parent rationale.
Do not copy its model table here or change saved preferences during inspection.
Use the router's current qualification scope and known failures when applying the
playbook. The [focused comparison](../plan-model-router/references/validation-v6.md)
distinguishes working UI/source-tracing evidence from readiness-only answers.
Use exact-generation model labels and qualifications from the router. New native
availability is not evidence that an old assignment or consultant exception transfers.

For measured claims use [Explain the Number](../engineering-playbooks/references/principles/explain-the-number.md) and its scoped benchmark checklist.

## Affected capability maintenance

For changed skill dependencies, broken recipes or an explicit update, route through
`workflow-orchestrator` to portable `codex-capability-maintainer` and the applicable
`forge-create-verification-skill` or `forge-maintain-verification-skill`. Their entry
names are retained across harnesses. Scope checks to affected behavior; reuse valid
evidence and native controls without a full audit or new delivery owner.
