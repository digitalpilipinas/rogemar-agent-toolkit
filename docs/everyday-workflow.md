# Everyday workflow

`integrated-workflow` is the default entry for any task. It uses a light path for
small corrections and asks for plan approval before substantive work.
How to use it: plan with `create-plan`, copy the start prompt the plan ends with,
and paste it into any assistant.

## Planning and execution

For planning alone, use `create-plan`. Describe the result,
constraints and important checks. It reads the repository, resolves meaningful
uncertainty and returns one proportionate plan. For an obvious safe correction,
formal planning is optional unless requested or required by the project.

To start work, paste the start prompt into your assistant. `integrated-workflow`
picks that assistant's Forge (`claude-forge`, `codex-forge`, `cursor-forge`,
`devin-forge`, `agy-forge`, or `universal-forge` elsewhere) and the supporting
skills, without restarting the plan. It comes with the engineering pack; on a
core-only install, follow the approved plan directly.

Codex's example syntax is `$skill-name`. Cursor and other harnesses use their actual
picker/command syntax or natural language; this document does not install slash
aliases. Replace example paths with the real approved plan.

```text
$create-plan Plan the requested change using the current repository.
Include the expected outcome, affected contracts, focused checks and recovery.
Do not implement yet.
```

```text
Use $integrated-workflow to implement the approved plan at docs/plans/current-change.md.
Harness: <name, or infer>
Delivery to main: [LOCAL ONLY | DIRECT COMMIT AUTHORIZED | BRANCH + PR, STOP BEFORE MERGE | BRANCH + PR + MERGE AUTHORIZED]
```

Keep one delivery option before pasting. With more than one left, it asks first.
When you prefer native `/poteto-mode`, preserve that externally managed PStack
entry and reconcile its handoff with the existing owner; do not run native and
portable coordinators in parallel.

Stricter task or repository rules always prevail. An implementation approval is not
by itself a permission to deploy, change protection, spend on new providers, or
publish releases.

## What happens automatically

At start or resume, `project-readiness` runs before planning or execution. It is
read-only: it detects the project's technologies, checks the paths toolkit skills
write, presents one setup plan only when items need the owner's approval, and
produces a situation map of the skills that apply. The slice-start announcement
names the matching rows.

The owner restores the original request, accepted plan, current candidate, effective
authority and unfinished gates. It selects only the required design, data, security,
accessibility, testing and review methods. Model selection stays with the active
native router; no static model table is duplicated here. A required absent Forge
mode is resolved once under its existing contract, not guessed from the parent.

Work proceeds in coherent vertical slices. Tests run as behavior changes. Precommit
checks verify the staged candidate and preserve unrelated work. Local full-slice
review occurs before ready-PR handoff, not automatically after every intermediate
commit. Early diagnosis and useful domain review may happen during implementation.

For substantive delivery, preserve local CodeRabbit and the active quality review.
An explicit owner exception is recorded for that task as waived, never as passed;
it does not waive unrelated repository checks or change the default policy.
At the ready PR, obtain both required full initial GitHub CodeRabbit and Codex reviews.
Wait for both to finish before consolidating, validating findings or assigning their
fixes. Later waves wait for every due provider in that wave. Each cloud provider keeps
its initial review plus at most one justified follow-up unless the owner explicitly
extends the allowance. Equivalent automatic reviews count; commits and resumed
sessions do not reset it. Do not infer that every push triggers a bot.

Consolidate by root cause into one existing finding record. Validate findings before
fixing, preserve rejected/deferred decisions, and make the smallest sufficient batch
of accepted corrections. Recheck affected behavior and shared causes. Unsupported
suggestions and harmless style preferences do not become mandatory work. A clean
merge does not mean zero bot comments.

## Four task sizes, one owner

| Work | Proportionate path |
| --- | --- |
| Small understood reversible correction | Relevant direct checks; no programme or mandatory external panel unless existing policy requires it. |
| Substantive feature or fix | Coherent slice, implementation evidence, complete local review, ready-PR cloud barrier and current-candidate validation. |
| Sensitive change | Add boundary-specific independence, negative cases, migration/concurrency/recovery evidence as warranted; size alone does not reduce risk. |
| Resume | Restore exact candidate, authority, source/version context, review counters and outstanding gates; invalidate only affected proof. |

A tiny authorization edit can be sensitive. A documentation edit needs proof of its
own outcome, not an unrelated mobile build. Learning and knowledge housekeeping
stay nonblocking except where a missing source fact is decisive to the task.

## Review names are not interchangeable

`code-review-and-quality` owns general quality review. `code-review-tests` contributes
testing/counterexample evidence to that same record. `/code-tests` is not assumed to
be an installed alias. CodeRabbit's external `coderabbit-review` route uses a separate
provider. `/code-rabbit` is not assumed to be its command in every host.

`agent-collaboration-terminal` keeps its existing Codex-managed execution route.
Its file-backed coordination method also works in other harnesses with equivalent
controls; preserve working routes and use the native/portable handoff when needed. Do not start every external CLI by default or let external reviewers
recursively invoke additional reviewers.

## Publication and completion

A draft PR is already published work, but not the ready-review boundary. Do not start
an active PR-review monitor while draft. Existing CI/bots may still run; draft status
does not disable them. Inspect actual automation before publishing any change.

Before merge: verify current candidate and target compatibility, required checks,
provider coverage, accepted/rejected/deferred findings, actual repository approvals
and merge authority. Do not weaken a gate for green CI. After an authorized merge,
verify target contents and required post-merge results. Merged is not deployed.

Stop at the named route boundary. A permanent watcher requires a separate scheduling
request. A blocked reviewer, missing runtime or exhausted review allowance produces
an actionable partial report; it does not erase valid independent work.

## Learning and knowledge

Project Learning's [mode and enrollment rules](../plugins/rogemar-agent-toolkit/skills/project-learning/SKILL.md#select-a-mode)
own capture and acceptance. Explicit captures remain pending for review; an enrolled
workflow can accept a qualifying repository-backed lesson at a verified checkpoint.
Other candidates and shared-skill proposals remain pending. Accepted rules stay
scoped, revisable and revocable. Useful research may be retained through a separately
enrolled ingest/query/lint method, with original-source lineage and privacy. Neither
route changes permissions or shared policy automatically.

See [workflow diagram source](diagrams/everyday-workflow.mmd) and
[implementation status](alignment/implementation-spec.md). Diagram rendering and
live host qualification are distinct validation steps, not implied by this document.

## Cross-harness continuity

Integrated Workflow maintains repository task handoffs for planned, active and
completed work. See its [durable handoff contract](../plugins/rogemar-agent-toolkit/skills/integrated-workflow/references/durable-handoffs.md).
For this toolkit update, start at the [task index](agent-handoffs/README.md).
GitHub availability follows the authorized Git route; local-only records are not
cloud-synchronized merely because they exist.
