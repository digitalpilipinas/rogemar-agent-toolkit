# Specialist skill collaboration contract

This contract defines how a specialist skill recommends collaboration to
`workflow-orchestrator`. A specialist may apply a narrower supporting method
within its assignment under the [method contract](method-contract.md). It may
not start another playbook, dispatch workers, change model ceilings, or make
final readiness claims.

## Collaboration hint

Each optional hint should provide:

- `use_when`: the task shape and evidence conditions that justify collaboration.
- `role`: the specialist or bounded worker role being recommended.
- `preferred_agent_type`: a surfaced custom-agent type when one is useful, or
  `None`. This is a behavior and permission preference, not authority to create
  or configure an agent.
- `desired_profile`: the role's lowest useful model and effort shape when a
  profile matters, or `None` for ordinary local work.
- `effective_profile_evidence`: observed runtime availability and the active
  mode/no-mode qualification result, including explicit user and host limits. Record `ceiling-constrained` or `Unverified` rather
  than implying a desired profile was used.
- `inputs`: sufficient task context and source/artifact pointers, their relevant
  candidate identity and refresh conditions; carry constraints explicitly rather
  than copying the entire conversation. Use [context efficiency](context-efficiency.md)
  when the handoff is substantial.
- `required_capabilities`: the capability need, not an exhaustive tool list.
- `preferred_route`: the selected skill plus its underlying plugin, MCP,
  connector, app, CLI, or local tool when one is required.
- `fallback_route`: the smallest safe alternative if the preferred route is
  unavailable or unsuitable.
- `availability_evidence`: what was actually observed about surfacing,
  enablement, authentication, or the absence of a discovery mechanism.
- `owned_scope`: the exact behavior, surface, hypothesis, or evidence stream.
- `non_goals`: what the collaborator must not redesign, edit, or decide.
- `permissions`: read-only, isolated write, tool, connector, and external-action limits.
- `expected_evidence`: files, lines, sources, measurements, screenshots, tests, or reproduction steps.
- `output_format`: the concise result and status fields returned to the orchestrator.
- `independence_requirement`: why a fresh context is worth its coordination
  cost, or why the work should remain with the main agent.
- `synthesis_owner`: normally the main agent; name another owner only when the
  task explicitly assigns one.
- `escalation_condition`: evidence that returns the work to the main agent or Rogemar.

## Ownership and sequencing

1. Follow the repository's actual instructions and selected entry; use
   `workflow-orchestrator` when coordination is needed. Do not assume every
   repository's `AGENTS.md` already names this toolkit.
2. The orchestrator classifies the lifecycle phase, affected surfaces, and risks.
3. At each task handoff, the orchestrator selects or deliberately reuses applicable
   methods under [the shared contract](method-contract.md). Pass essential instructions,
   evidence and actual worker readiness; parent capabilities do not establish worker access.
4. Specialist skills run sequentially when they require shared context.
5. The orchestrator may run authorized independent evidence streams in parallel.
   Bounded implementation packages require existing user-authorized execution
   and worker scope; planning-only approval or main-agent assignment cannot
   create write authority. Concurrent writers follow [writer isolation](writer-isolation.md);
   prove independent scopes or isolate/sequence the affected work.
6. The main agent reconciles findings and Worker diffs and owns the final
   decision and integrated validation.

Apply an in-scope narrower method without changing task ownership. Return a
collaboration hint for a new assignment, broader scope or another worker. The
orchestrator retains ordering, deduplication, permissions, budgets, model
qualification and reconciliation.

A role profile is a desired routing input, not a fixed override. The
orchestrator selects a surfaced agent type, then the active harness profile policy
computes an effective profile (Codex uses `plan-model-router`). In Codex, no-mode
routes use the Balanced table for named roles. Named Forge modes use the role's
difficulty-table row within their pool and live backend, whatever parent was
launched; only verified exact hard-role exceptions may leave the pool. Explicit user and host limits
always apply. Record requested and observed profiles; report constraints
without silently clamping or dropping overrides. If a permitted profile cannot meet
the evidence burden, the work returns to the main agent.

A capability hint is not permission to install, authenticate, spend credits,
read private connector data, expose additional files, or mutate an external
system. The orchestrator must confirm that authority separately.

## Worker result

For new workers, apply [sub-agent naming](subagent-naming.md) after native profile
qualification, using supported naming controls or the ordinary handoff fallback. Keep the returned identity and original name on reuse; record the
current assignment, mode and runtime evidence in this same handoff.

Every delegated result should state:

- Status: Verified, Partial, Unverified, Blocked, or Deferred.
- Findings and evidence within the assigned scope.
- Files, surfaces, sources, or measurements inspected.
- Checks performed and their actual results.
- Assumptions, conflicts, and remaining risks.
- Recommendation and the next owner.

Workers must not claim overall readiness, authorize release, expand scope, or
silently continue after a ceiling, permission, or evidence boundary is hit.

## Forge requests

Every Forge companion and playbook uses this handoff contract, including
comparison panels and autonomous programme recipes. A named step suggests a
specialist or bounded Worker; it never dispatches independently. Resolve the
profile through the active harness controls at execution time. Codex uses
`plan-model-router/references/dispatch-contract.md`: named Forge modes govern
workers; without a mode, named roles use the Balanced table. Inspect native role pins
and pass the resolver's qualified settings into the actual dispatch call.
