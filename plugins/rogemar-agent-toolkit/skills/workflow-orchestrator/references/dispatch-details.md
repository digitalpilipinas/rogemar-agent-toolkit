# Select methods and assign work

## Operating checks

For material assignments, retries, action binding or intent ambiguity, apply
[the operating contract](operating-contracts.md) within the existing
plan and receipts. Use its read-only helper for declared-state checks when useful;
it is not another dispatcher, sandbox, approval system or mandatory small-task gate.

At task start/resume, before acceptance and at verified completion, apply the shared
automatic checkpoints in the installed `engineering-playbooks/references/agent-friendly-workflow.md` when a project verification map or learning enrollment exists. Select the actions without waiting for skill names; preserve task authority and required evidence. If that optional pack is absent, inspect the project’s recipes and existing gate record directly; do not install a pack implicitly.

## Discover capabilities

For non-trivial work, and always before choosing a manual, CLI, or other
workaround, derive the capabilities needed from the task, repository, affected
surfaces, and risk. Inspect the capability catalog exposed in the current
environment for relevant skills and surfaced plugin, MCP, connector, app, or
tool routes. The user does not need to name ordinary helpful capabilities.

- Discover in layers: inspect skill names and descriptions, expand only the
  relevant members of any namespaced or specialist family, and inspect the
  surfaced live tool/MCP/app/connector registry separately. A live tool may be
  available without a matching skill, while an installed plugin may expose no
  callable tool. Do not load an entire family or activate overlapping routes.
- Limit automatic discovery to capabilities already installed or surfaced in
  the active harness environment. Installed marketplace plugins participate like
  any other installed plugin; do not search the external marketplace or suggest
  a new installation unless the owner separately asks for that discovery.
- Distinguish installed or advertised from usable. Before relying on a live
  route, verify that its underlying tool is surfaced and, when material,
  enabled and authenticated. A skill or plugin name alone is not proof of
  callable access.
- Choose one primary route and only the fallback needed if that route is
  unavailable, unsuitable, or outside the approved evidence boundary. Do not
  run a fallback alongside a healthy primary unless independent evidence is
  required or the owner asks for both.
- Discovery does not grant authority. Do not install, enable, authenticate,
  spend credits, access private connector data, expose new files, or perform an
  external mutation unless the task or owner authorizes that action.
- If an installed capability layer cannot be inspected, record that layer as
  Unverified and use the smallest safe repository-local fallback. State the
  resulting evidence limitation instead of implying integration success.

Skip broad capability discovery for a simple known-file task whose existing
local route is sufficient. Re-run the targeted preflight at a phase boundary
when the next phase needs materially different live capabilities.

## Forge profiles

For Codex, Cursor, Claude, Antigravity, Devin and Universal Forge, follow the shared [Forge mode and status contract](forge-mode-status.md) at entry,
resume and dispatch: explicit request → task mode → saved preference; ask once
if none exists. Show role, model, effort, mode and evidence status without
repeated introductions. Setup inspection alone does not require a mode choice
or write preferences; apply the prompt when beginning a Forge execution task.
Generic/core-only workflows do not prompt for a Forge mode or emit Forge labels.

## Codex workers

When Codex Forge is active, automatically use the installed `plan-model-router` for
EVERY justified new worker assignment. Follow its
`plan-model-router/references/dispatch-contract.md` contract:
read saved preferences and current runtime capabilities, select the task role,
run the resolver, and copy its qualified model/effort into the actual native
spawn arguments. Do not stop at a mapping table or recommendation. Re-resolve for materially different work and
after mode changes; a changed profile requires a fresh compatible assignment.

Codex Default, Peak, Balanced, Lean and Economy share one executable catalogue
owned by the router. Named-mode workers follow the mode's difficulty table,
whatever parent was launched; only verified exact hard-role exceptions may leave the
mode pool. Default
uses the exact selected profile. Without a mode, named roles use the Balanced table.
Main-owned coordination and integration remain with the current main agent.
A desired parent profile is advisory unless a supported live control applies it.
Never recursively activate Forge or start a second coordinator when one is active.

This orchestrator alone dispatches specialists and workers. For Codex, classify
each assignment before resolving: set `implementation: true` for code-producing
work and `consequential: true` for security or architectural judgment. Protected
roles cannot opt out and, in the four presets, use at least the Hardest row. Research-based table defaults
are provisional, not measured; a parent fallback cannot replace required independence or hide a quality failure.
For Codex, preserve exact-generation IDs in dispatch and receipts. Read support
profiles from the router catalogue; do not rewrite saved pins or transfer old
qualifications when a new generation becomes available.

Each playbook supplies methods and bounded hints. For Codex workers, use installed `plan-model-router` at materially different packages or dispatch boundaries, preserving its runtime contract: Codex modes enforce the difficulty table, mode pools, verified role exceptions and exact Default profiles; without a mode, named roles use the Balanced table. Other harnesses use their actual model controls and inherit the parent when controls or identity are unavailable. Never import Codex or Cursor model names into another harness or invent a selector. Record requested and observed profiles only when delegation is material; unavailable identity remains Unverified.

Economy optimizes estimated account usage after required checks: keep sufficient
serial work with the parent, supply compact bounded handoffs, reuse valid evidence
and avoid redundant reviewers. Token counts, dollar estimates and account credits
are separate measurements; a cheaper model does not guarantee fewer tokens.

Check role requirements before dispatch and report any unmet requirement once.
Never relabel an ordinary review or parent takeover as independent native evidence.

For Forge dispatch, apply the router’s playbook-step qualification contract.
Classify actual function before model selection; supply `assignment_role` for
Swarm/Arena wrappers. Readiness prose is not runtime qualification. Budget the
whole bounded job, including fan-out, reconciliation and retries. Keep analytical
synthesis distinct from clerical findings consolidation.
Pass through the resolver's actual `qualification_scope` and known failures.
A read-only readiness answer cannot establish operational QA capability, and a
SQLite implementation pass cannot establish UI implementation capability. Apply
the actual playbook, tools and required evidence before assigning broader work.
For Codex alternate implementation or hard-task consultation, declare the router's
matching `evidence_contract` from the actual work. Do not copy a convenient contract
ID to bypass a failed qualification; retain unsupported work with the main agent.

## Cursor workers

Cursor Forge uses `cursor-forge-setup` as the primary role/profile resolver.
Read its saved native mappings, qualify task fit and pins, then apply exact
supported settings to the native worker call. The universal router is fallback
only for unavailable adapter/mappings; it cannot bypass owner limits, rejected
configuration or required evidence. Keep this same orchestrator as sole dispatcher.

## Claude workers

Claude Forge uses `claude-forge-setup` as the primary role/profile resolver.
Read its saved Claude mappings, qualify them against the live Claude worker
tool, then apply only settings that tool accepts. The universal router is
fallback only for an unavailable adapter or mapping. It cannot bypass owner
limits, a rejected configuration, or required evidence. Do not import Codex or
Cursor model IDs. Keep this same orchestrator as sole dispatcher.

## Antigravity workers

Use the installed `agy-forge` role table and its saved overrides. Check the
chosen ID against `agy models`.
Unless the helper fallback applies, pass the native `Model` label to `invoke_subagent`.
Verify the result in the conversation transcript. Keep Antigravity's fixed main model.
Follow `agy-forge` for fallbacks. Do not silently inherit another profile.

## Choose workers

Before delegating, decide whether a fresh context materially earns its cost.
Delegate only when independent investigation, a bounded specialist lens, an
independent counterexample, or a safely partitioned package will improve the
outcome more than its coordination, context, and validation cost. Keep
synthesis, requirements, integration, and final judgment with the main agent.

Choose a surfaced custom-agent type for its behavioral and permission contract,
not as a permanent model assignment. Role intent may be explorer, investigator,
implementation worker, debugger, reviewer, architect, or bounded experiment
worker; the main agent normally synthesizes. Use the role guidance in
the active harness's profile controls when a profile is needed; Codex uses installed `plan-model-router`.

- Limit default concurrency to three workers and nested delegation to one
  level. Use zero workers for trivial or serial work, one for one independent
  stream, and two or three only for proven-disjoint evidence or write scopes.
- Give each worker one bounded role, one owned surface or file set, explicit
  non-goals, acceptance criteria, required verification, stop conditions, and a
  structured evidence contract. Include `allowed_files` (or an equivalent
  exact scope) for write workers.
- Assign search, QA, build, and test work to workers when a separate context
  helps. Those workers may read and write inside `allowed_files`. A worker that
  only looks, or only judges a diff, stays read-only. The parent supervises,
  integrates, and remains a writer. Apply the shared writer policy, permit
  sequential workers when dependencies require them, and never allow two writers
  to edit the same file or surface at the same time.
- Follow [writer isolation](writer-isolation.md) for shared-worktree
  eligibility, isolated worktrees and serialization. Account for the main agent
  and shared databases, generated outputs and runtime resources.
  Preserve unrelated work in every lane. Report conflicts rather than reverting
  others' edits. The main agent inspects and reconciles the combined diff and
  performs or directs final integrated validation.

- Gather concise worker receipts rather than raw intermediate output. Preserve
  independent evidence long enough for reconciliation, then make one main-agent
  decision against the actual diff and validation.

Specialist skills may declare delegation hints, recommended roles, evidence,
and escalation conditions. They must not create unrestricted or recursive
spawning rules.

Use [skill-collaboration.md](skill-collaboration.md) as the shared
contract for specialist-to-orchestrator handoffs. A specialist skill may
describe a collaboration hint using that contract, but the hint is advisory;
the orchestrator decides whether and when to activate it.

## Profile limits

- Capture the parent model and reasoning effort before spawning when known. In a
  Codex preset they are advisory; inheritance, Default and role-less no-mode routing need
  both. In a Codex mode, enforce the mode pool and table or its verified exact
  hard-role exception.
  Without a mode, Codex uses the Balanced table. Other harnesses retain their native policy.
- Treat a role's stated model or effort as a desired profile, never a bypass of
  mode membership or an explicit limit. Record requested and observed profiles. Requalify a sufficient permitted
  profile or report the constraint; never silently clamp or drop overrides.
- In harnesses whose no-mode route keeps parent ceilings (not Codex), if a worker needs more capability than the ceiling permits, mark the
  handoff `ceiling-constrained` and return the unresolved work to the main
  agent or Rogemar.
- If worker model or effort cannot be verified, report it as Unverified and do
  not claim the ceiling was enforced.

## Sprint choices

Default to `AGILE_FOCUSED`. One vertical slice, or one task inside that slice,
is active in the sprint. The parent and its supervised workers finish that
slice or task before starting another. Workers may search, build, test, and
edit the files they own. A slice may continue into a later sprint on the same
branch. At a new implementation package or a material change in dependencies,
scope, or overlap, assess the actual repository and approved authority. Do not
continuously poll or create a detector. An explicit strategy and repository
restrictions take precedence.

Select `AGILE_CONTROLLED_PARALLEL` automatically only when delegation is already
permitted and the sprint can hold more than one vertical slice or task without
conflict. Conflict means shared files, contracts, dependency order, generated
outputs, databases, or runtime resources. Different filenames alone are not
enough. Use separate branches or worktrees when the slices need them, and run
them together only when that coordination is worthwhile. Assign acceptance
checks, stop conditions, and the parent as integration owner before dispatch.
Selection grants no additional authority.

When independence is unclear, stay focused. Search and review may still run on
the active slice. Briefly record the chosen strategy and reason in the existing
receipt, without a new board or a routine owner confirmation. Ask only when a
material scope or authority decision is missing and cannot be resolved within
the approved task.

If overlap or a shared dependency emerges, pause the affected slices or tasks
at a safe checkpoint, retain their edits and receipts, and continue those
packages one at a time. Keep unaffected slices or tasks running only while
their independence remains established. Do not reset, discard work, or switch
strategy merely because a task is taking longer than expected. Reassess
parallel eligibility when the dependency is resolved. Validate the final
integrated candidate.

## Worker handoffs

Start each assignment with `Read <absolute path to worker-rules.md> before starting.`
Resolve [worker-rules.md](worker-rules.md) beside this file. If the worker cannot
read that path, include the rules in the assignment instead.

Every worker handoff must additionally carry:

- Observed parent profile, selected mode, and applicable limits.
- Assigned model and reasoning effort.
- Permissions, tools, isolation, and budget.
- Owned files or surfaces and explicit non-goals.
- Required output, evidence, stop conditions, and escalation triggers.
