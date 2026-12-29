---
name: workflow-orchestrator
description: Use for non-trivial coding work that spans brainstorming, research, planning, UX or system design, implementation, debugging, review, testing, release, or monitoring and needs the smallest effective capability set, explicit handoffs, risk-based validation, and honest evidence reporting.
---

# Workflow Orchestrator

Use this skill to decide what work to do, which methods to use and what evidence is enough.
The main agent runs this workflow and alone dispatches specialists and workers.
It owns the goal and can write code.
This skill has no default model or separate coordinator.
Keep decisions, integration and final validation with that agent.

1. At entry, resume or a host change, run read-only [project-readiness](../project-readiness/SKILL.md) once, then use [task handoff discovery](references/task-handoff-discovery.md) before choosing a plan.
2. Tell the user which record you loaded and the next action, or where you looked and what is missing.
3. [Classify the request and risks](references/task-checks.md#classify-work) against repository rules, current files and user constraints.
4. Define the outcome, scope, evidence and [open decisions](references/task-checks.md#define-the-outcome).
5. Automatically select the smallest useful set of installed methods and verify the tools they need.
6. Choose one execution strategy and assign only authorized work.
7. Verify the integrated change and hand off the result with evidence.

Follow the [method contract](references/method-contract.md) at entry, handoff, delegation, material changes, resume and acceptance.
Query [skill-routing.json](references/skill-routing.json) for this task alone. Do not load or activate the whole catalog.
Preserve one owner, required evidence and the original working fallback.
Separate facts, assumptions, decisions and open questions.
If a missing decision changes implementation, pause the affected work and ask a focused question or offer bounded options.

## Open what the situation needs

| Situation | Open |
| --- | --- |
| Work pauses, the owner returns or asks for status, or a batch ends | [forge-ketchup](../forge-ketchup/SKILL.md) if installed, for a read-only update that lists decisions waiting for the owner |
| New feature, project or plan in everyday words, or planning in an unfamiliar domain | [forge-reframe](../forge-reframe/SKILL.md) if installed, once per feature |
| "Should we build, adopt or change X?" | [empirical-research](../empirical-research/SKILL.md) if installed, before planning it |
| A durable owner preference, a repeated decision or no principles to decide by | [design-principles](../design-principles/SKILL.md) if installed |
| Success of the project or a subsystem needs a measure | [project-goals](../project-goals/SKILL.md) if installed |
| Material assignment, retry, checking an action against its approval or unclear intent | [Operating contracts](references/operating-contracts.md) and [when to check assignment records with `workflow_contracts.py`](references/dispatch-details.md#operating-checks) |
| Project verification map or learning enrollment | [Automatic checkpoints](references/dispatch-details.md#operating-checks) at start or resume, acceptance and verified completion |
| Authorized global or project instruction alignment | [Shared core and host templates](references/task-checks.md#shared-instructions) |
| Planning, implementation or PR delivery | [Stage routing](references/stage-routing.md) |
| Broad audit, independent migrations or a backlog of failing checks | [Bounded dynamic workflows](references/dynamic-workflows.md) only when repeated coordination pays off |
| Large outputs, repeated reads or long handoffs | [Context efficiency](references/context-efficiency.md) |
| Specialist suggests delegation | [Skill collaboration](references/skill-collaboration.md) |
| Checks, repeated failures or reuse of evidence | [Verification efficiency](references/verification-efficiency.md) |
| Review providers overlap | [Provider routing](references/provider-routing.md) |

Keep small or coupled tasks on the ordinary route.
Preserve decisive evidence and freshness without starting a second acceptance cycle.
When installed, `integrated-workflow` is the default entry for any task and maintains task records.
Otherwise follow the approved plan and required checks directly.
`create-plan` and Forge remain optional direct entries.
When the host runs assigned work, the same model, authority and review limits apply.
Discovery alone starts no programme and grants no publication rights.

## Authority and delivery limits

- Keep planning read-only.
- Delegate only when the task, approved plan or owner authorizes it.
- A worker cannot expand the user's authority.
- Obtain authority before installing, enabling, authenticating, spending credits, accessing private data, exposing files or changing external or shared state.
- Never expose secret values.
- Require applicable approval for deletion, destructive actions, production changes, publication, merge and deployment.
- Preserve repository protections, required reviews, owner approvals and the approved delivery limit.
- A plan, tool, template, role or strategy grants no extra permission.
- Never install a missing pack implicitly.
- Missing optional capabilities do not block adequate in-scope work.
- Report any missing required evidence at the step it blocks.

## Capability preflight

For non-trivial work and before any workaround, [check available capabilities](references/dispatch-details.md#discover-capabilities).
Do not assume a stack or tool.
Infer technology, tools and risks from the project and explicit constraints.
Inspect relevant installed skill descriptions and the live tool registry separately.
Check actual access before relying on a service.
Limit discovery to installed or surfaced options unless the owner requests a marketplace search.
Use one primary route.
Use a fallback only if the primary cannot meet the task or evidence requirements.
Run both only for required independent evidence or at the owner's request.
If inspection fails, mark that layer Unverified and explain the limits of the safest local fallback.
Skip broad discovery for known files with a sufficient local route.
Refresh only when the next phase needs different capabilities.

## Harness and engineering methods

A harness is the host running the agent.
A profile specifies the model and reasoning effort.
Honor a compatible explicit entry or `Harness: <name>`. A name does not prove live capabilities.
Use installed `engineering-playbooks` for substantive engineering work through one compatible entry.
Do not run native and portable workflows twice.

| Harness | Preferred entry | Worker profile |
| --- | --- | --- |
| Codex | `codex-forge` | [Codex workers](references/dispatch-details.md#codex-workers) via `plan-model-router` |
| Cursor | `cursor-forge`, otherwise native PStack under this dispatcher | [Cursor workers](references/dispatch-details.md#cursor-workers) via `cursor-forge-setup` |
| Claude | `claude-forge` | [Claude workers](references/dispatch-details.md#claude-workers) via `claude-forge-setup` |
| Devin | `devin-forge` | Use the saved mode and `devin_mode` table in `devin-forge` |
| Antigravity CLI | `agy-forge` | [Antigravity workers](references/dispatch-details.md#antigravity-workers) via the saved role table and overrides |
| Other hosts | `universal-forge`, otherwise the shared method | `universal-plan-model-router` with actual native controls |

For Codex, Cursor, Claude, Antigravity, Devin and Universal Forge, follow [mode and status](references/forge-mode-status.md) at entry, resume and dispatch.
Resolve [Forge profiles](references/dispatch-details.md#forge-profiles) from the explicit request, then task mode, then saved preference.
Ask once if none exists for Forge execution.
Skip mode prompts for setup inspection and generic or core-only work.
Keep Forge labels out of generic work.
Show role, model, effort, mode and evidence status without repeated introductions.

Never import another host's model IDs or invent controls.
If controls or identity are unavailable, inherit the parent only when host rules and owner limits allow it.
Verify parent changes through supported live controls.
For a refused or unavailable helper, use the [helper fallback](references/forge-mode-status.md#helper-fallback).
On Antigravity, also apply `agy-forge/SKILL.md` under “Helper fallback” before inheriting a model.
Cursor and Claude may use the universal router only for an unavailable adapter or mapping.
Never bypass rejected configuration, owner limits or required evidence.

## Delegation policy

The main agent remains a writer and owns requirements and synthesis.
Use [worker selection](references/dispatch-details.md#choose-workers) only when a separate context improves the result enough to justify coordination and validation.
Keep trivial work proportional.
Use no workers for trivial or serial work.
Default to at most three workers and one nesting level.
Treat specialist hints as advice.
Never recursively start Forge or a second coordinator.

Capture parent model and reasoning before dispatch.
Apply [profile limits](references/dispatch-details.md#profile-limits) and native policy.
Record requested and observed profiles for material delegations.
If unverified, say so and never claim enforcement.
Use the host's role and permission contract when choosing a worker type.
After qualification, apply [sub-agent naming](references/subagent-naming.md) in every mode.
Record role, task, model and native reasoning in the supported name or handoff.
Keep mode in status and receipts.

Include [worker handoff details](references/dispatch-details.md#worker-handoffs) and exact `allowed_files` or equivalent for writers.
Keep inspection and review read-only.
Only authorized execution permits scoped edits, builds or test changes.
Approval of a planning document alone never permits edits.
Follow [writer isolation](references/writer-isolation.md) for all writers, shared outputs, databases and runtime resources.
Never let two writers edit the same file or area at once.
Preserve unrelated work and report conflicts.
Reconcile worker evidence with the combined diff and validate the result.

## Automatic execution strategy

Follow explicit strategy and repository restrictions first.
Assess [sprint choices](references/dispatch-details.md#sprint-choices) at a new package or material change in scope, overlap or dependencies.
Keep the main agent responsible for integrating the slices.
Record the choice and reason in the existing receipt.

- Default to `AGILE_FOCUSED`.
  One vertical slice, or one task inside that slice, is active at a time.
- Finish it before starting another.
  A slice can span sprints on the same branch.
- Select `AGILE_CONTROLLED_PARALLEL` only for more than one vertical slice or task when delegation is authorized and the benefit warrants coordination.
- Check files, contracts, dependency order, generated outputs, databases and runtime resources for conflicts.
- Stay focused if independence is unclear.
- Pause conflicting work safely, preserve edits and receipts, then resume affected work in sequence.
- Continue unaffected work only while it remains independent.

## Lifecycle

Keep specialists independently callable and activate them only for the current task.
Use `create-plan` for [design and planning](references/task-checks.md#design-and-planning).
Once execution is authorized, use `first-time-right-delivery` for [non-trivial implementation](references/task-checks.md#implementation).
Choose the cheapest [verification](references/task-checks.md#verification) that can expose the actual risk.
Check positive and negative cases.
Keep manual and device QA separate from automated checks.

Use [review responsibilities](references/task-checks.md#review-responsibilities) for independent review.
`code-review-and-quality` owns the review.
Use `code-review-tests` for focused test evidence.
When selected, use CodeRabbit's installed skill for the full agreed candidate.
Keep provider verdicts separate.
For an active Integrated Workflow ready-PR round, carry counts, coverage and pending states through handoffs.
Follow [delivery review cadence](references/provider-routing.md#delivery-review-cadence) before consolidating, validating or fixing.
Keep [collection and decision roles](references/provider-routing.md#review-support-and-decision-roles) separate.
Outside that workflow, follow the task's acceptance requirements.
Record [findings](references/task-checks.md#findings) in the existing tracker where possible.

Only for authorized release, use `deploy-checklist`, target-specific skills and [release checks](references/task-checks.md#release-checks).
Report local, CI, staging, production, simulator, device and deferred evidence separately.
Claim external results only when observed.

## Handoff contract

At each transition, give the next owner the [phase handoff](references/task-checks.md#phase-handoffs).
For catch-up or decision handoffs, include [all pending human decisions](references/task-checks.md#pending-decisions) and separate the agent's next actions.
If none remain, say so.

## Output

Lead with the current recommendation or result. Keep the response proportional
to the task. Use these evidence statuses:

- **Verified:** directly observed through the named check or source.
- **Partial:** some required evidence exists, but coverage is incomplete.
- **Unverified:** a recommendation or inference without direct proof.
- **Blocked:** progress depends on a failed or unavailable prerequisite.
- **Deferred:** intentionally left for a later environment or manual check.

Never invent quality scores, progress percentages, costs, timelines,
performance results, test results, CI status, deployment status, or tool access.
