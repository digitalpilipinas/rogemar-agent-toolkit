---
name: integrated-workflow
description: Default entry for any task. Reserve light checks for standalone small corrections. For approved work, run each vertical slice through checks, review, fixes and verified delivery within the authorized scope.
metadata:
  short-description: Choose checks for each task and deliver approved slices
---

# Integrated Workflow

Run steps 1-3 once at start or resume.

1. Run read-only [project-readiness](../project-readiness/SKILL.md) before planning, opening other skills or execution. Run each command separately (exit 2 from `plan` is not a failure; replace `<skills-dir>` with this skill's parent folder, e.g. `.agents/skills` or `.claude/skills`): `python3 -B "<skills-dir>/project-readiness/scripts/readiness.py" plan --root .` then `python3 -B "<skills-dir>/project-readiness/scripts/readiness.py" map --root .`.
2. Use [handoff discovery](../workflow-orchestrator/references/task-handoff-discovery.md) to read any handoff record and report the verified resume point and gaps. Do not silently start a competing plan.
3. Confirm [scope and authority](#invocation-and-delivery-boundaries) before acting.

### Pick the first matching case

| Case | Do this and stop at the stated point |
| --- | --- |
| Owner returns, asks status, or a decision blocks work | First read [forge-ketchup](../forge-ketchup/SKILL.md), even for a short status. Ask each open owner-only decision once as a direct question. No closing repeat, declined setup or extra waiver question. Start no new work for the blocked part. Route any independent authorized task through its own row below. |
| Information-only question, research or review-only | Only for an information-only question, research or review-only request (not a new feature or change request), do steps 1-3, 6 and 7, then answer with evidence. No plan, no edits. Stop. |
| Approved plan | Even for one line or a new idea, follow steps 4-12. After checks pass, even without a reviewer, read [code-review-and-quality](../code-review-and-quality/SKILL.md). Check correctness, readability, architecture, security and performance. Get an independent full review per step 11. If required independent review has not completed and the owner hasn't waived it, say "Not accepted yet: independent review pending." Report open fixes or rechecks without accepting. Record an explicit owner waiver as a waiver. If a decision blocks part, leave it alone and follow row 1 ([forge-ketchup](../forge-ketchup/SKILL.md)). Recommend one option. End with one question naming all options for that decision. Use "?". |
| Small correction outside an approved slice | Use the short path below. No plan or `forge-ketchup`. Stop. |
| New idea or no approved plan | Only without an approved plan, after steps 1-3, open [forge-reframe](../forge-reframe/SKILL.md) if in everyday words or an unfamiliar domain ("I'd like to…" counts). For these, start the plan with two or three possible meanings, a sign for each and your pick. Then open [create-plan](../create-plan/SKILL.md), show the concrete plan with its start prompt, ask "Do you approve this plan?" and STOP. Never ask where the code is before proposing a plan. Never build. |

Work one approved vertical slice at a time.
A slice is one user-visible behavior or verifiable outcome.
On the short path, skip steps 4, 5, 8, 9, 11 and 12 unless required for checks or delivery, then record the result.

4. For new features in everyday words or unfamiliar domains, use [forge-reframe](../forge-reframe/SKILL.md) once. Reuse prior results.
5. If substantive work has no approved plan, use `create-plan` and wait for approval as above. Otherwise, for the first incomplete slice whose dependencies are ready, define the next step and its check.
6. Have `workflow-orchestrator` select the skills and playbook for this step. Open the files for each active situation.
7. Do the step and check the result. Fix failures and rerun affected checks.
8. Record the evidence. Until the slice's checks pass, write the next step and return to step 5 automatically.
9. At a pause, status request, batch end or owner decision, read [forge-ketchup](../forge-ketchup/SKILL.md) if unread. Report progress. Ask as in row 1, without repeats. Then continue unless a decision blocks all remaining work.
10. Stop only where an owner decision or authority limit blocks progress. Continue independent authorized work.
11. Before accepting a substantive slice, read [code-review-and-quality](../code-review-and-quality/SKILL.md) even without a reviewer. Get an independent full review and fix valid findings (reviewers stay read-only; the implementation owner applies fixes and reruns checks). Say "Not accepted yet: independent review pending." only if a required independent review has not completed. Report open fixes or rechecks without accepting. Record an explicit owner waiver as a waiver, never as passed. For branch delivery, finish before PR readiness.
12. Verify delivery up to the authorized limit. Return to step 5 for the next approved slice or report what remains. Before reporting, read [code-review-and-quality](../code-review-and-quality/SKILL.md) if unread. If a required independent review has not completed, say "Not accepted yet: independent review pending." Report open fixes or rechecks (step 11). In either case do not accept or claim completion. Report an explicit owner waiver as a waiver, never as passed.

Keep the approved plan, one evidence record and one review process. Do not replan or rewrite approved dependencies.
Infer ordinary project details without a questionnaire.

## Open the files the active situations need

Classify the task first.
`workflow-orchestrator` alone selects skills and dispatches workers.
Query `skill-routing.json` only for this task.
A task may have several
active situations.
Open each file those situations name. Leave a file closed
only when its situation is absent.
Leave the rest of the catalog closed and do not open every file linked from this skill at the start.

| Situation | Open |
| --- | --- |
| Standalone small correction | [Proportional checks](#choose-proportional-checks); review, UI or delivery files only if applicable |
| Pause, owner return, status request, batch end or pending owner decision | [forge-ketchup](../forge-ketchup/SKILL.md), read-only |
| New feature or plan in everyday words, or unfamiliar domain | [forge-reframe](../forge-reframe/SKILL.md) once per feature |
| Substantive work on a named harness | [Harness table](#harness-and-engineering-methods), then that harness's Forge entry |
| Visible or interactive UI | [UI/UX implementation](references/ui-ux-implementation.md), including every matching [required craft check](references/ui-ux-implementation.md#required-craft-checks) |
| Unlazy, Ponytail, navigation or project learning | [Supporting methods](references/supporting-methods.md) |
| Gate evidence, commit or merge | [Execution loop](references/execution-loop.md) |
| CodeRabbit or a ready-PR review | [CodeRabbit review](references/coderabbit-review.md) |
| Only when the selected capability cannot be used | [Capability fallbacks](references/capability-fallbacks.md) |
| Swift, Xcode or an end-to-end journey | [Route readiness](../workflow-orchestrator/references/route-readiness.md) |
| Broad audit, independent migrations or repeated check failures | [Bounded dynamic workflows](../workflow-orchestrator/references/dynamic-workflows.md) when justified |
| Protected acceptance needs execution provenance | [Execution provenance](references/execution-provenance.md) |
| Verification map or project learning | [Automatic checkpoints](../engineering-playbooks/references/agent-friendly-workflow.md) |

Follow the [method contract](../workflow-orchestrator/references/method-contract.md) at entry, handoff, delegation, material change, resume and acceptance, selecting methods automatically while keeping evidence and fallbacks. Provenance grants no runner or publication authority. Keep [task records](references/slice-delivery.md#task-records) current at transitions and host switches.

## Invocation and delivery boundaries

Explicit execution of approved work defaults to `BRANCH + PR + MERGE AUTHORIZED` through safe merge; plan approval, automatic selection, editing and discussion alone grant no publication authority. The owner must explicitly invoke this workflow for execution or separately authorize delivery. Every edit needs execution authority. Substantive work also needs plan approval. Reuse settled decisions and see [invocation examples and controls](references/slice-delivery.md#invocation-and-controls).

- Record the route once. A stricter repo rule prevails and a skill cannot waive it. Owner limits (`LOCAL ONLY`, no-push, draft-only, `STOP BEFORE MERGE`) override the default. A delivery line that still lists more than one option chooses none, and the default does not apply: ask which one before starting.
- After required publication or merge approval, reuse the task PR for authorized commits, pushes, updates, ready status, reviews, fixes, CI, safe merge and target checks (inspect push/PR/merge automation first).
- Safe merge needs current-head checks, required reviews, repo approvals and trusted scope evidence. Never self-approve, bypass protection or weaken a gate; prepare blocked owner-only items and say what is needed.
- Direct target commits and pushes require explicit owner instruction and repo permission. Small or personal projects do not imply permission. Keep local checks and independent review (PR-only gates do not apply).
- Never expose secrets. DB scope caps the environment; production access, deploy, destructive actions, unrelated DB changes, store/OTA release, unapproved costly builds and extra paid providers need explicit approval.
- External review settings affect extra providers only; keep required independent and ready-PR reviews, and record any waiver or stricter contract at the gate.

## Scope and ownership

The parent writes, integrates and owns acceptance. Run [implementation checks](references/slice-delivery.md#implementation-checks) before new phases and `first-time-right-delivery` against evidence and counterexamples. Use [worker assignments](references/slice-delivery.md#worker-assignments) when separate context helps; workers keep existing permissions and reviewers stay read-only. Apply [writer isolation](../workflow-orchestrator/references/writer-isolation.md) to files, generated outputs, shared state and Git.

Default to `AGILE_FOCUSED` (one vertical slice, or one task inside that slice, per sprint). For more than one vertical slice or task, apply [strategy selection](../workflow-orchestrator/SKILL.md#automatic-execution-strategy) and use `AGILE_CONTROLLED_PARALLEL` only when work is independent (files, contracts, outputs, DBs, runtime) and integrable. Honor an explicit strategy; otherwise stay focused if unsure. Pause conflicting work, keep edits and continue independent work.

## Choose proportional checks

Judge risk regardless of size, using [verification efficiency](../workflow-orchestrator/references/verification-efficiency.md) for timing, repeated failures and evidence reuse. Define each gate once in the existing receipt using the [gate and evidence contract](references/execution-loop.md#gate-and-evidence-contract). Optional failures stay optional; missing required evidence blocks only that step. Never lower standards for a model mode, split commits or missing reviews.

- Standalone small correction: check the diff and affected behavior (including UI/a11y); external providers optional unless required.
- Substantive feature, slice or bug fix: require implementation evidence, `code-review-and-quality` and one independent full review via the [review route](references/coderabbit-review.md#review-routes).
- Sensitive work of any size: add independent domain evidence.

Use [supporting methods](references/supporting-methods.md) for optional scope review and [risk and provider rules](references/slice-delivery.md#review-by-risk) before picking reviewers. For visible or interactive changes, run [UI checks](references/slice-delivery.md#interface-evidence) before readiness and after review fixes; run conditional simulator QA on supported projects, and mark deferred checks deferred. Explicit simulator requests are required for their scope.

## Harness and engineering methods

Honor `Harness: <name>` or an explicit entry; otherwise infer the host or use the portable route. Each harness pairs its entry with shared `forge-*` methods.

| Harness | Entry | Profile selection |
| --- | --- | --- |
| Codex | `codex-forge` | `plan-model-router` |
| Cursor | `cursor-forge` (upstream PStack if absent) | `cursor-forge-setup` (universal router fallback) |
| Claude | `claude-forge` | `claude-forge-setup` |
| Devin | `devin-forge` | `devin-forge` mapping (`universal-plan-model-router` fallback) |
| Antigravity | `agy-forge` | Saved role table in `agy-forge` |
| Other or unknown | `universal-forge` (`engineering-playbooks` if absent) | `universal-plan-model-router` |

Check [host limits](references/slice-delivery.md#host-limits) before delegating. The parent selects the playbook and the skills via `workflow-orchestrator` and names them in the brief; a worker may add one narrower skill, never choose another playbook, open the catalog or start another orchestrator.

| Situation | Select |
| --- | --- |
| How a subsystem works | `forge-how` |
| Why the current shape exists | `forge-why` |
| Design a boundary | `forge-architect` |
| Compare credible designs | `forge-arena` |
| Adversarial diff review | `forge-interrogate` |
| What else a change can break | `forge-blast-radius` |
| No narrower playbook fits | `forge-figure-it-out` |
| Independent parallel slices | `forge-swarm` |
| Bug with a cheap regression test | `forge-tdd` |
| Friction at a verified milestone | `forge-reflect` |
| Docs, PR or commit message | `forge-technical-writing`, then `forge-unslop` |
| Before calling the slice done | [prove-it-works](../engineering-playbooks/references/principles/prove-it-works.md) |
| Repeated correction or lintable defect | [encode-lessons-in-structure](../engineering-playbooks/references/principles/encode-lessons-in-structure.md) |
| No reusable app recipe exists | `forge-create-verification-skill` |
| An existing app recipe has drifted | `forge-maintain-verification-skill` |

Read [principles](../engineering-playbooks/references/principles.md) directly; keep `forge-principle-*` explicit-only. See [method limits](references/slice-delivery.md#method-limits) for optional packs, personal modes and absent methods such as `benchmark-checklist`.

## Build and review a slice

Keep one branch and optional draft PR per slice via [branch and draft rules](references/slice-delivery.md#branch-and-draft). Stay in draft until behavior, local review, integration and required runtime evidence pass; never merge unfinished work or poll a draft.

Use [review roles](references/slice-delivery.md#review-roles) for local and cloud reviews. At ready status, [monitor the exact head](references/slice-delivery.md#ready-pr-monitoring), request missing full-PR reviews and wait for due initial cloud reviews (including configured GitHub CodeRabbit and Codex) before fixing; wait under the [shared allowance](references/coderabbit-review.md#ready-pr-coderabbit-and-codex) in later rounds. Apply [review decisions](references/slice-delivery.md#review-decisions); only the implementation owner applies fixes. Verify remote fixes, rereviews, CI and approvals. For stop-before-merge, report readiness and stop; post-yield scheduling needs an explicit request.

## Verify and report delivery

Read [execution loop](references/execution-loop.md) for gate evidence, simulator acceptance and exact-target delivery. Check the [whole candidate](references/slice-delivery.md#candidate-and-report), compare staged files to the reviewed candidate before commit, and verify the remote head or target after delivery. Merge alone never proves deployment. Report evidence, review decisions, remaining work and next safe action.
