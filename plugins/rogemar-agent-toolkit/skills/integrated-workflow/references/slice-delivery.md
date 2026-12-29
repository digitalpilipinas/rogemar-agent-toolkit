# Deliver a complete slice

## Task records

Maintain [durable task handoffs](durable-handoffs.md) for every approved
planned, in-progress and completed task. Reuse the existing task documents/index
where possible; update at meaningful transitions and before a harness switch.
Keep local and GitHub copies on the same authorized Git history, with remote
availability verified explicitly. A handoff never grants publication authority or
makes unpushed code accessible to another machine. Preserve the existing plan/board
as status authority and select only the next relevant task record on resume.

## Implementation checks

Use `workflow-orchestrator` as the sole capability and worker dispatcher. At a
materially different phase, discover only the installed or surfaced capabilities
needed for that phase and verify the selected live route before relying on it.
`first-time-right-delivery` supplies requirement-to-evidence and counterexample
checks within this same plan and review. One suitable independent review may
cover correctness, counterexamples and scope; record that coverage. A complexity-
only review cannot establish correctness or required independence.

For optional scope-review, Ponytail, Unlazy, navigation and Project Learning,
read [supporting methods](supporting-methods.md) only when relevant.
They add methods to the existing owner, not another board, reviewer hierarchy or
mandatory cycle. Documentation and tooling increments need proof of their own
outcome, not an unrelated app build or deployment.

Automatic selection remains with `workflow-orchestrator`. For Swift, Xcode, E2E,
capability readiness and portable verification maintenance, apply its installed
`references/route-readiness.md` when relevant. Select methods from task meaning,
validate the chosen files/prerequisites, and carry the same evidence into worker
briefs. No second dispatcher or routine full-catalog audit is needed.

## Worker assignments

The parent agent supervises, integrates, and writes. It is the accountable
implementation owner and owns final acceptance. `workflow-orchestrator` assigns
sub-agents when search, QA, building, or testing earns a separate context.
Those workers may read and write inside the assignment in either strategy.
An assignment does not expand the user's grant, host permissions, or release
authority. A worker that only judges a diff stays read-only. A worker assigned
to build, fix, or add tests writes the files it owns. Two writers do not edit
the same file at the same time. Apply the authoritative [writer-isolation policy](../../workflow-orchestrator/references/writer-isolation.md) to shared state, generated outputs and Git operations as well. That policy is separate from the sprint strategy.

## Review by risk

- **Small bounded correction:** localized, reversible, understood behavior with
  limited impact and focused verification. Inspect the actual diff and affected
  behavior; run applicable checks and UI/accessibility checks when relevant.
  Local CodeRabbit and independent providers, including PR CodeRabbit/Codex,
  are optional unless repository policy or the approved contract requires them.
  Do not start a programme, board, reviewer panel or delivery ceremony for it.
- **Substantive work:** an ordinary feature, vertical slice or meaningful bug fix
  requires scoped implementation evidence, `code-review-and-quality`, and one
  independent full review of the complete slice at acceptance, through the
  project's [review route](coderabbit-review.md#review-routes): local
  CodeRabbit when it is installed and authenticated, otherwise a fresh-context
  reviewer or another review tool the project uses. Where the project uses cloud
  PR reviews (GitHub CodeRabbit and Codex), branch delivery also requests them once
  the complete slice is ready: start them with full-PR coverage and wait for all
  due reviews before consolidating, validating findings or fixing, within the shared
  [cloud review allowance](coderabbit-review.md#cloud-review-allowance).
  Invoked local providers review fully.
- **Sensitive work:** add the independent domain evidence warranted by changed
  authorization, privacy, data integrity, migrations, concurrency, compatibility
  or recovery. A tiny sensitive edit is not automatically a small correction.

The small-change exception never weakens an existing required gate, hides a
substantive slice behind individually small commits, or turns review absence into
a pass. Additional providers such as Antigravity, Grok and Junie are conditional
on explicit selection and authority; do not activate them all by default.

## Host limits

Honor compatible explicit choices. Reassess task fit, capabilities and applicable
parent/mode constraints before delegation. A harness name, saved mode or installed
skill does not prove tool access, worker dispatch or a live parent-model switch.
Keep one engineering owner and never import another harness's model IDs or controls.

## Method limits

`e2e`, the SwiftUI skills, and `opendesign` are selected only for those situations.
They install with the `web`, `mobile`, `swift`, `ios`, and `opendesign` packs.

Apply the matching principle from the [principle index](../../engineering-playbooks/references/principles.md)
when its trigger fits the current edit; the `forge-principle-*` skills are
explicit-only, as in upstream PStack, so read the principle file directly.
A principle guides that edit. It does not start another agent. `forge-automate-me`,
`forge-make-bot-ui`, and `forge-no-comments` are explicit-only: use them only when
the owner explicitly asks for a personal mode, a bot page, or comment cleanup.
A plain restatement uses `forge-teach` short restate mode (which skips `forge-how`
and `forge-why`); `forge-bro` is explicit-only. `benchmark-checklist`, `correct`,
and `principle-explain-the-number` are not standalone skills in this repository. Do not invent them.

## Invocation and controls

```text
Use $integrated-workflow to implement the approved plan at <path>.
Harness: <name, or infer>
Delivery to main: [LOCAL ONLY | DIRECT COMMIT AUTHORIZED | BRANCH + PR, STOP BEFORE MERGE | BRANCH + PR + MERGE AUTHORIZED]
```

The owner keeps one delivery option. If more than one is left, ask which one before starting.

Accept these optional controls when the owner needs to specify them; reuse
recorded decisions and ask only for material missing scope or authority:

```text
Plan name/path: <approved source>
Execution strategy: AGILE_FOCUSED (one slice or task this sprint) | AGILE_CONTROLLED_PARALLEL (several non-conflicting slices or tasks)
Database or migrations: NONE | LOCAL | STAGING | PRODUCTION
Delivery to main: LOCAL ONLY | DIRECT COMMIT AUTHORIZED | BRANCH + PR, STOP BEFORE MERGE | BRANCH + PR + MERGE AUTHORIZED
Independent external review: DISABLED | OPTIONAL: <providers/models> | REQUIRED AT <boundary>: <providers/models>
Simulator visual/accessibility QA: REQUIRED | CONDITIONAL | DEFERRED
Physical-device QA: REQUIRED BEFORE MERGE | DEFERRED UNTIL BUILD | NOT APPLICABLE
```

## Branch and draft

Use one branch and optional draft PR per complete vertical slice, even when the
slice spans several sprints and commits. Reuse that branch/draft while resuming
work. Start a new branch/worktree from the verified target for a new independent
slice; preserve explicitly approved stacked dependencies or separate-PR plans.
Do not create another PR merely because a sprint ended.

A draft PR is already an open GitHub PR. Treat **ready for review** as the cloud
QA handoff. With publication authority, push incremental commits to the feature
branch and optionally maintain its draft. Run proportionate local checks as work
progresses. The final independent full review (local CodeRabbit or the project's other
review route) belongs at slice acceptance,
before creating a ready PR or converting the draft; do not require a full review
of every intermediate commit. Any stricter recorded checkpoint still applies.

Keep the slice draft or branch-only until its approved functionality is complete,
the integrated diff and applicable local/UI/runtime evidence are ready, and local
review requirements are satisfied. Draft status is not a way to merge incomplete
work. Avoid accumulating unrelated features into one unreviewable PR; follow the
approved slice boundary and surface material scope drift.

## Interface evidence

For visible or interactive changes, select the relevant design, UX and
accessibility methods automatically through the orchestrator. Follow
[UI/UX implementation](ui-ux-implementation.md): inspect the existing
interface, implement accessible behavior, refine affected interactions, and
verify the rendered result before final candidate readiness. Activate only the
specialists justified by the affected surface; OpenDesign services are conditional.

Early architecture, security and diagnostic reviews may proceed while building.
Missing required runtime evidence remains blocked or explicitly deferred; useful
partial code review does not establish UI readiness. Record simulator `failed`
when an executed check finds a defect, and `blocked` when its prerequisite is
unavailable. Preserve browser, simulator, assistive-technology and physical-device
evidence separately. After reviewer-driven UI changes, rerun affected UI checks.

## Review roles

Use the orchestrator's [review support/decision roles](../../workflow-orchestrator/references/provider-routing.md#review-support-and-decision-roles)
for authorized local pre-commit reviews, complete-slice reviews and ready-PR review
waves. Separate low-usage status
monitoring and feedback consolidation from correctness validation, minimum-viable
scope decisions and implementation. Consolidation preserves every provider finding
and its provenance; a qualified decision owner validates and disposes the combined
set before the implementation owner applies the smallest sufficient fixes. The main
agent retains final acceptance. This adds no review cycle or mandatory agent panel.

## Ready PR monitoring

When authorized branch delivery reaches a ready PR, the active workflow includes
monitoring and resolving its review/check results through the allowed boundary.
Observe each cloud reviewer the project uses, such as GitHub CodeRabbit and Codex, as
a separate reviewer, plus all applicable
human, bot, conversation, inline-thread and check-annotation surfaces. Optional
selected providers feed the same process. A posted request is not a completed review.

Do not start or poll a PR-review monitor while the PR is draft. Configured GitHub
checks or bots may still run; do not disable them or claim draft status suppresses
them. At ready transition, inspect existing results and the exact head before
requesting missing due reviews. Reuse a valid equivalent review where the
provider and repository allow it, without passing stale evidence forward.

## Review decisions

For an active ready-PR cloud review wave with substantive or explicitly required
coverage, wait for every due full initial cloud review to complete before consolidating,
validating findings or fixing. For later waves, wait for every due review in the
wave and retain only still-valid prior coverage under the
[shared completion barrier and allowance](coderabbit-review.md#ready-pr-coderabbit-and-codex).
Then consolidate duplicate and interacting findings and validate the combined
proposed correction against the whole affected contract.
The implementation owner applies the smallest sufficient batch of valid fixes;
reviewers do not independently patch competing suggestions. Reconcile all
recommendations, including ones that merit rejection or deferral, rather than
implementing every suggestion. Follow
[review convergence and dispositions](execution-loop.md#review-convergence).

Reject false positives, speculative support and unnecessary complexity with
concise evidence. Include optional improvements only when valuable now, easy,
localized, reversible, within approved scope and low-risk cumulatively. Required
significant scope/complexity changes need the owner's bounded decision. Keep
settled dispositions across reviewers; reopen only with materially new evidence.

Verify the published fix on the remote head before claiming a PR issue resolved.
Obtain due focused rereview, honor required CI/approvals and stop optional churn
once acceptance is satisfied. Monitoring ends on verified completion at the
allowed boundary, closure, return to draft, cancellation or an actionable block.
For stop-before-merge delivery, report readiness and stop without merging.

This is active-task follow-through, not installation of a permanent background
job. Use a harness scheduler only for an explicit request to keep watching after
the task yields; preserve scope, changed-only updates and stop conditions.

## Candidate and report

Review the complete intended candidate and affected callers, including intended
untracked additions, deletions and file modes. Identify its comparison base,
contents and runtime; HEAD alone does not identify uncommitted changes. Before
committing, compare staged contents to the reviewed candidate and proportionately
revalidate differences. Reuse unchanged evidence only within its recorded scope.

Commit, push, request reviews, merge and deploy only within existing explicit
authority. Confirm remote feature-head identity after pushes and target contents
after direct-main delivery or merge. No merge or SHA receipt alone proves deployment.
The main agent checks the delivered work against the original outcome.

Report completed and incomplete increments, intentional changes, evidence grouped
as passed/failed/blocked/deferred/not applicable, review dispositions, relevant
branch/PR/SHAs, preserved exclusions and the next safe action. Optional polish and
duplicate findings do not restart delivery once required gates are satisfied.
