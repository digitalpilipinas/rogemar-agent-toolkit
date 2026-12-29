# Plan, check and hand off work

## Classify work

1. Classify the request as answering, research, brainstorming, planning,
   design, implementation, diagnosis, review, release, or monitoring.
2. Inspect repository instructions, current state, relevant files, constraints,
   and available tools before making repository-specific claims.
3. Identify the affected surfaces and risk lenses: UX, data, authorization,
   privacy, security, compatibility, performance, accessibility, operations,
   or documentation.
4. Select the smallest effective specialist set. Use sub-agents for independent,
   naturally parallel work and for bounded implementation slices when the task,
   approved plan, or Rogemar explicitly authorizes delegation. Do not force the
   main agent to repeat work that an authorized worker can complete safely.
5. Separate facts, assumptions, decisions, open questions, and evidence.

## Shared instructions

For an authorized global/project instruction alignment task, use the
[shared working core](global-working-instructions.md) and the matching
[Codex](harness-instructions/codex.md), [Cursor](harness-instructions/cursor.md),
[Claude](harness-instructions/claude.md), [Bitrig](harness-instructions/bitrig.md)
or [Devin](harness-instructions/devin.md) adapter. They are opt-in
source templates for supported instruction surfaces, not automatically applied
settings or authority to overwrite existing guidance. Keep project policy in its
repository; preserve local differences and verify loading separately from copying.

## Review responsibilities

`create-plan` owns planning. `code-review-and-quality` owns the independent review and may request focused `code-review-tests` evidence. CodeRabbit and harness-native reviewers are separate evidence providers; consolidate findings by root cause without relabeling their verdicts. They are required only when the approved acceptance contract requires them.
When CodeRabbit is selected, invoke its own installed skill for a full review of
the agreed candidate. Keep its procedure and verdict independent; do not replace
it with a shortened shared review or a sample of the diff. See
[provider routing](provider-routing.md) for overlapping installations.

When Integrated Workflow is installed and owns an active ready-PR cloud review
wave, carry existing per-provider counts, candidate coverage and pending states
through handoffs. Follow [delivery review routing](provider-routing.md#delivery-review-cadence)
before consolidating, validating cloud findings or dispatching cloud-review fixes;
do not create a second review loop. Selected local providers retain full agreed
coverage and local reconciliation at the existing cadence. Outside that lifecycle, retain the task's
own acceptance requirements rather than mandating both cloud providers.
Follow the [review support/decision handoff](provider-routing.md#review-support-and-decision-roles)
locally and in the cloud: Luna collection and consolidation do not validate findings
or make minimum-scope or implementation decisions. Preserve the active delivery
workflow's review cadence and acceptance requirements.

## Define the outcome

Record:

- User goal, audience, and desired outcome.
- In scope, out of scope, constraints, and success criteria.
- Relevant evidence and source boundary.
- Locked decisions, assumptions, and open decisions.

If an unresolved decision would materially change the implementation, pause and
ask one focused question or produce bounded options.

## Design and planning

As applicable, define:

- User journey and complete state set: initial, loading, empty, success, error,
  retry, disabled, permission-denied, offline, and destructive states.
- Public interfaces, data ownership, authorization, validation, and error
  behavior.
- Compatibility with existing inputs, persisted data, APIs, and clients.
- Accessibility, privacy, performance, observability, and rollback needs.

Use `create-plan` for the plan artifact. In Codex, use installed `plan-model-router` only for
multi-PR, sprint, phased, materially mixed-risk work, or an explicit routing
request. Planning remains read-only.

## Implementation

Use `first-time-right-delivery` for non-trivial implementation. Preserve
repository-native abstractions and keep each increment small enough to verify.
Use the relevant specialist skills for the actual repository technology or
domain, rather than adding generic stack assumptions here. After plan approval and
execution authorization, assign each increment to the main agent or an authorized worker with
an explicit scope. Sequence dependent increments and parallelize only disjoint
ones; do not duplicate implementation that an assigned worker is completing.

## Verification

Use the cheapest check that can fail for the right reason. Route to:

- `bug-triage` for ranked hypotheses and reproduction.
- `code-review-and-quality` for diff or pull-request review; add `code-review-tests` only for focused test evidence.
- `test-architecture-engineer` when deciding sufficient test layers.
- `accessibility-auditor`, `visual-qa`, or `performance-profiler` when those
  risks are applicable.
- `privacy-safety-review` or `security-best-practices` for relevant sensitive
  behavior.

Include positive and negative cases as applicable: malformed, unauthorized,
legacy, duplicate, concurrent, offline, disabled, private, boundary, and
rollback inputs. Do not treat automated checks as proof of manual or device QA.

## Findings

When findings arise, reuse the project's tracker. If none is suitable, keep one
`docs/quality/findings.md` when repository writes are authorized, otherwise use
an existing authorized task receipt and report the durable-record gap. Preserve
stable IDs, source links, evidence, status, disposition and next action; count
distinct reports, observed failures and verified post-fix recurrences separately.
Do not equate duplicate reports with failures or make an unknown count zero.
When installed, Integrated Workflow's `references/findings-tracking.md` owns the
full contract, including its ready-PR cloud review barrier. Otherwise this core
fallback applies without installing a skill or creating an external issue.

## Release checks

Use `deploy-checklist` and any target-specific release skill only when release
is in scope. Confirm:

- Validation against the actual final diff or commit.
- Migration, compatibility, rollout, and rollback posture.
- Environment and secret requirements without exposing values.
- Monitoring, alerts, support, and post-release checks.
- Local, CI, staging, production, simulator, device, and deferred evidence as
  separate statuses.

Do not claim deployment, CI, monitoring, or external-tool success unless it was
actually observed.

## Phase handoffs

Every phase handoff should carry:

- Goal and user behavior.
- Evidence and source boundary.
- Decisions, invariants, and non-goals.
- Affected surfaces and dependencies.
- Acceptance criteria and required validation.
- Risks, rollback or disable path, and unresolved questions.
- Next action and owner or responsible capability.
- Required capability, preferred route, observed availability, fallback, and
  any authorization still needed when a live integration affects the next
  phase.

## Pending decisions

For a catch-up or decision handoff, include every pending human decision in the
current authorized scope. For each, give the recommendation, alternatives, relevant
evidence, consequence of delay and the work it blocks. Group duplicates without
losing distinct decisions. Separate agent-owned next actions from owner decisions;
do not turn routine reversible work into a question. If none remain, say so.
