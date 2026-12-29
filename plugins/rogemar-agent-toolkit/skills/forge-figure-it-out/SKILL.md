---
name: forge-figure-it-out
description: "Design an auditable playbook when no narrower one fits: a large migration, an ambitious multi-part change, or work a human reviews after stepping away. Scales rigor to the task, runs a hypothesis loop, and logs decisions via forge-show-me-your-work. Use for $forge-figure-it-out, 'figure it out', a large migration, or when no narrower playbook applies."
license: MIT
---
# Figure it out

## Forge execution contract

Read [the shared Forge runtime](../workflow-orchestrator/references/forge-runtime.md) before dispatch or a runtime action. This skill supplies the method. The active Forge entry selects the profile router.



When the task matches no playbook, design one. When no approved workflow exists, the first deliverable is a proportionate workflow: a sequence of phases that scales rigor to the task, runs the scientific method, and leaves a decision trail a human can audit after stepping away. Bias toward more rigor. The cost of building the wrong thing dwarfs the cost of being careful.

Don't reinvent a playbook you already have. A focused single-unit task that matches Bug fix, Perf, Feature, Visual parity, Eval, or Multi-phase plan routes there. But a large or cross-cutting version of one (a migration across many call sites, an ambitious multi-part change), or work the user reviews after stepping away, belongs here even though a single-unit version would be a Feature. The rigor and the audit trail are the point.

## Start

Reuse the accepted plan, task IDs and evidence record. Read applicable Forge principles and add only missing work to that existing plan. Do not restart an approved programme or open a competing todo list.

## Phase A: Frame

Ground first, then commit. Don't start the run until you can state:

- The definition of done as a falsifiable predicate (the [prove-it-works](../engineering-playbooks/references/principles/prove-it-works.md) principle). "Done well" has to be checkable.
- Scope, quantified: rough units and effort, plus the blockers grounding surfaced. Raise them before spending hours, not after fifty doomed commits.
- The rigor level, biased high. One-way doors and high blast radius get more; reversible low-stakes steps get less. Rigor is gates and artifacts, not "try harder".

Present the framing and tradeoffs before committing to a long run. Continue already authorized work. Ask only when a material new scope, authority or consequential decision is unresolved; duration alone does not require another approval.

## Phase B: Design the workflow

Decompose into atomic, independently-landable units. Sequence riskiest-unknown-first so option value stays high. Scaffold and verification come before features (the [foundational-thinking](../engineering-playbooks/references/principles/foundational-thinking.md) principle).

- Choose the decisive existing check and capture a relevant baseline before changing behavior. Build a small verification harness only when existing checks cannot establish the outcome.
- For one-way-door design decisions, ask the orchestrator to select **forge-architect** skill (it runs **forge-arena**) with diverse, isolated, opinionated candidates and an independent read-only judge requested through the orchestrator under the active routing policy, preserving explicit user and host limits. Skip it for mechanical work whose shape is already concrete. A second arena over a settled design is over-engineering (the [laziness-protocol](../engineering-playbooks/references/principles/laziness-protocol.md) principle).
- Decide what fans out. Parallelize only across genuine seams, and isolate concurrent writers in separate worktrees with disjoint ownership; branches in one working directory do not isolate writes (the [separate-before-serializing-shared-state](../engineering-playbooks/references/principles/separate-before-serializing-shared-state.md) principle). Don't over-fan.
- Write the designed phase list down. That list is what the human reviews.

Then execute those steps through the existing accepted plan and task IDs. Apply the Phase C loop discipline and record material decisions and evidence as they occur. Do not create a second phase list or require a new row for every routine action.

## Phase C: Run the loop

Each unit is an experiment: state the hypothesis, make the smallest change, measure against the predicate on the real artifact, keep it if it advanced, revert it if it didn't.
Apply the [sequence-verifiable-units](../engineering-playbooks/references/principles/sequence-verifiable-units.md) principle, verifying each unit before starting the next instead of batching checks at the end.

- Verify by inspecting the artifact, never a self-report. When something passes too easily, suspect the observation method before the system. A blank screenshot passes a lazy gate.
- Inspect delegated artifacts yourself. Request independent review only when the accepted contract or material risk warrants it; reuse the existing review owner. If a worker games the gate, reset and harden the contract. If the gate itself is wrong, fix the gate in its own change rather than routing around it.
- A verdict is VERIFIED, NOT VERIFIED, or INCONCLUSIVE. Inconclusive is not a pass. Don't hide a negative.

## Phase D: Keep the audit trail

Log the run via the **forge-show-me-your-work** skill, the existing authoritative task/evidence record, with material decisions and evidence links. A TSV is an optional export, not another required log. forge-figure-it-out's work is usually ambitious enough to commit the trail so the reviewer can read it in the PR; commit it when confidence has to be shown. Prefer evidence produced by committed scripts so a reviewer can re-run it. The trail plus the diff is what lets the human come back and trust the work.

## Phase E: Verify and hand back

Check the whole against the Phase A predicate on the real product, not just the harness. Encode any recurring correction as a gate, a lint rule, a check, or a script, so the win can't silently regress (the [encode-lessons-in-structure](../engineering-playbooks/references/principles/encode-lessons-in-structure.md) principle).

**Reply:** the playbook you designed, the rigor level and why, the decision-trail path, what's verified against the predicate, and what's still open.
