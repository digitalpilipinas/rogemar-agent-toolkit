---
name: forge-architect
description: "Sketch types, signatures, and deep module boundaries before code, then stay in the loop while implementation fills in. Use for $forge-architect, 'architect this', 'design this', designing or deepening a module's interface and seams, or non-trivial work where jumping to code would lock in the wrong shape."
license: MIT
---
# Architect

## Forge execution contract

Read [the shared Forge runtime](../workflow-orchestrator/references/forge-runtime.md) before dispatch or a runtime action. This skill supplies the method. The active Forge entry selects the profile router.



Design before implementing. Sketch types, function signatures, class shapes, and module boundaries with `not implemented` bodies and pseudocode. Synthesize across multiple model perspectives, then fill in code against the chosen sketch. If implementation proves the sketch wrong, throw it out and redesign.

## Start

Reuse the active plan and task IDs. Track relevant design phases there rather than opening a competing board or restarting accepted work. A short design question needs only the phases that can change its outcome. For deep-module vocabulary only, read [`references/module-design.md`](references/module-design.md) and skip Phases A-C.

1. Ground
2. Sketch
3. Agree
4. Implement
5. Scrap

## Phase A: Ground the problem

When domain meaning changes, use create-plan's
[bounded decision and domain method](../create-plan/references/task-framing.md#bounded-decision-questioning).

Build a real mental model of every system the new code touches. Ask the orchestrator to select **forge-how** skill over the relevant subsystems. Critique mode if existing structure is the constraint or the design must push back on it.

Naming a file isn't grounding. Produce the traced model `forge-how` prescribes. If the design redefines ownership or layering, also ask the orchestrator to select **forge-why** skill on the existing shape so the rationale becomes a constraint, not a guess.

Skip Phase A only when the work is genuinely greenfield with no surrounding system to integrate.

## Phase B: Sketch

Ask the orchestrator to select **forge-arena** skill with the design-sketch task and the Phase A grounding artifacts. Pass `references/runner-prompt.md` as each runner's prompt. Each candidate produces a design package shaped per `references/rationale-template.md`: the caller's usage written first, then the type sketch, function signatures, module map, and prose rationale derived from it.

Request bounded design candidates through the orchestrator using the `architect-runners` preference pool. Resolve profiles through the active router. In a Codex preset (Peak, Balanced, Lean or Economy), assignments follow the router's table (architecture judgment uses at least the Hardest row), whatever parent was launched; other harnesses follow their native role tables. Only the router’s qualified exact-role exceptions may leave the mode pool. A preference pool alone is not an exception. Without a mode, Codex uses its Balanced table; other harnesses preserve the parent model and effort ceilings. Explicit user and host limits always apply. The parent can sketch alternatives sequentially when delegation adds no independent value.

Compare distinct whole-shape alternatives when a consequential design fork or explicit exploration request justifies the cost. Use the smallest useful comparison; two candidates can be sufficient, but neither multiple prototypes nor workers are mandatory for a settled or obvious design. Preserve explicitly requested comparison coverage.

Screen every candidate against [`references/design-red-flags.md`](references/design-red-flags.md) before synthesis. Reject or revise shallow modules, information leakage, temporal decomposition, and pass-through methods.

Compare viable candidates on interface depth. Prefer the design that hides more complexity behind a smaller, simpler public surface. A rich interface can keep call chains short by concentrating capability instead of scattering it across layers.

For deep-module vocabulary, seam placement, deepening a cluster, or comparing alternative interfaces, read [`references/module-design.md`](references/module-design.md) (with [`references/DEEPENING.md`](references/DEEPENING.md) and [`references/DESIGN-IT-TWICE.md`](references/DESIGN-IT-TWICE.md), MIT notice in `upstream-notices/mattpocock-LICENSE`).

Arena returns one synthesized design package. The synthesis decision populates the rationale's "Synthesis decision" section.

## Phase C: Agree (opt-in)

Proceed to implementation only when the current request already authorizes it and the active mode permits writes. In planning or review mode, return a design artifact without scaffolding repository files.

Opt in to a checkpoint when the invoker explicitly asks: "$forge-architect with checkpoint," "stop and show me before implementing," or similar. Then surface the synthesized design and pause for sign-off.

With explicit commit authority, the synthesis can be recorded as its own commit. That's the "scaffold first" mode of the [foundational-thinking](../engineering-playbooks/references/principles/foundational-thinking.md) principle; subsequent commits read as filling in bodies against a stable contract. Keep intermediate experiments isolated; preserve published and persisted compatibility contracts until a validated migration permits changing them. For adversarial pressure on the design before implementing, ask the orchestrator to select **forge-interrogate** skill on the synthesized sketch.

If the human pushes back on the shape (in a checkpoint or after the fact), treat that as Phase A evidence. Re-ground and re-run Phase B before writing more code.

## Phase D: Implement against the sketch

Replace `not implemented` bodies with code, pseudocode with logic. The synthesized sketch is the contract.

Deviations from the sketch are signal worth surfacing, not friction to absorb silently. If a function needs a parameter the sketch didn't anticipate, ask whether the sketch was wrong, the requirement was missed, or the implementation is overreaching. Surface it; don't bolt it on.

## Phase E: Scrap when the architecture is wrong

If implementation keeps producing friction the sketch can't absorb, throw the sketch out. Don't bolt fixes onto a wrong design, per the **redesign-from-first-principles** and [fix-root-causes](../engineering-playbooks/references/principles/fix-root-causes.md) principles.

The signal is a *pattern*, not single instances. Tells:

- The same shape of workaround appearing repeatedly across unrelated code.
- Multiple unrelated edge cases that all need special-case branches.
- Types that need escape hatches (`any`, casts, optional fields always set in practice) to compile.
- The "we need a lock" reflex when the sketch said the state wasn't shared.
- Callers having to know the abstraction's internal rules to use it.
- Two or more independent Phase D deviations of the same shape across the implementation. Surfacing deviations is Phase D's job; a repeated pattern of them is Phase E's trigger.

Use judgment. A few edge cases don't condemn an architecture. Some problems are legitimately complex; complexity in the data is not complexity in the design. The rewrite signal is repeated friction of the same shape, not single hard cases.

When you scrap:

1. Re-ask the orchestrator to select **forge-how** skill over what's been built. The implementation lessons enter the new design as inputs, not vibes.
2. Redesign as if the new constraints had been day-one assumptions, per redesign-from-first-principles.
3. Subtract before adding, per the [subtract-before-you-add](../engineering-playbooks/references/principles/subtract-before-you-add.md) principle. The new sketch should be smaller than the old one before it grows.
4. Return to Phase B and re-run arena.

## Outputs

The caller's usage is written first and the type sketch derived from it. One file with new types and signatures for small changes; module map plus type definitions for larger work. The rationale ships alongside, shaped per `references/rationale-template.md`, including the usage sketch and the synthesis decision.

Prefer one authoritative state owner and one supported path for each task. Keep
implementation internals private, generate repeated lists from one source, and
check drift when duplication cannot be removed. Migrate supported callers before
removing a legacy path; the presence of two adapters alone is not proof of waste.
