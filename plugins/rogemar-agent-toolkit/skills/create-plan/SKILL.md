---
name: create-plan
description: Plan a software change from repository evidence, clear scope, practical increments, and observable acceptance. Use for an explicit planning request or when non-trivial work needs sequencing; keep routine changes brief and leave model selection to the active harness.
license: Apache-2.0
metadata:
  short-description: Create a proportionate implementation plan
---

# Create Plan

At task start or resume, run [`project-readiness`](../project-readiness/SKILL.md) before planning or execution. It is read-only and quick when the project is ready.

Apply the [task-framing method](references/task-framing.md) when a new feature,
project or plan starts in everyday words, when the domain is unfamiliar,
when intent, source mode or approval is unclear, or on an explicit grilling request.
Reuse accepted framing. Do not restart prompt approval during authorized execution.

Produce one actionable plan that another capable implementer can use without
reconstructing the conversation. Reuse an existing approved plan and its task
IDs rather than creating a competing plan, board, or execution workflow.

Before drafting or replacing a plan, check [existing task handoffs](../workflow-orchestrator/references/task-handoff-discovery.md).
Reuse their settled decisions and accepted task IDs after reconciling current
source and authority; briefly communicate what continuity record was loaded.

## Match the depth to the work

- For an obvious, reversible change, skip formal planning unless requested. A
  short statement of the change and its check is enough.
- For a bounded change, use a short outcome, scope, ordered steps, and acceptance.
  The [concise template](references/concise-plan-template.md) is an optional shape.
- For a new feature, architecture or dependency choice that is still a "should we", run empirical-research (when installed) first, within planning authority: read-only checks now, and any needed experiment as a plan step.
- For multiple dependent increments, a migration, or material operational risk,
  add the relevant parts of the
  [programme template](references/programme-plan-template.md). Complexity or
  risk determines the detail; neither requires a large document by itself.

## Build the plan

1. **Inspect before deciding.** Read applicable instructions, the named issue or
   specification, current changes, relevant source and tests, and the existing
   verification commands. Follow nearby contracts and conventions. Inspect only
   what can change the plan; do not load every installed skill or every document.
2. **Define the outcome and boundary.** State observable success, affected paths
   or systems, non-goals, and locked requirements. Separate verified facts from
   assumptions. Preserve the user's product choices and authorized scope. Check that you can say in your own words what the user wants and what problem it solves.
3. **Resolve consequential uncertainty.** Discover repository and environment
   facts before asking the user. Ask only for an unresolved decision that would
   materially change scope, behavior, authority, risk, or acceptance; include a
   recommendation and its tradeoff. Proceed with a labeled assumption when safe.
   Compare alternatives only when there is a real fork. If an empirical question
   needs an experiment outside planning authority, specify that experiment as a
   step rather than quietly implementing a prototype.
4. **Sequence useful increments.** Prefer the largest coherent slice that has a
   bounded scope and a meaningful check. Name dependencies and the interfaces
   later work relies on. Keep coupled work together; split at an independently
   reviewable outcome, not at every helper or tool call. Identify likely files
   and commands when known without inventing signatures or writing the entire
   implementation into the plan.
5. **Connect acceptance to evidence.** For each important requirement, name the
   behavior that proves it and the focused check that could disprove it. Add
   failure, permission, concurrency, compatibility, runtime, or rollback cases
   where the change makes them relevant. State missing prerequisites and which
   required checks will remain blocked until they are available.
6. **Check coverage and hand off once.** Ensure the sequence covers the agreed
   outcome, has no contradictory contracts or missing dependencies, and states
   the first next action. Where useful, name a specialist and why it is needed.
   An already selected orchestrator keeps coordination; model, tool, and agent
   bindings come from the installed adapter for the active harness. A runtime
   with one model or no delegation can still use this plan.

## End with the start prompt

Every plan you present for approval ends with a ready-to-copy start prompt, before
you ask for approval. Do not wait for approval to show it: work often continues in the same
conversation and the prompt is then never seen.

- In the reply, show it last, just above the approval question, under the line
  "Start prompt: paste this to start the work here or in another assistant.
  Pasting it approves the plan."
- When you write a plan file, also make it the file's last section. Never edit an
  already approved plan file to add it; give it in the reply instead.
- When you revise a plan, show the prompt again with the current path.
- If the owner approves here and asks you to continue here, do not ask them to
  paste it. Mention once that the prompt also resumes the plan elsewhere.
- A plan written inside already authorized work asks for no new approval. Include
  the prompt there only as a way to resume, without the "approves the plan" line.

```text
Use $integrated-workflow to implement the approved plan at <path, or the approved plan in this conversation>.
Harness: <name, or infer>
Delivery to main: [LOCAL ONLY | DIRECT COMMIT AUTHORIZED | BRANCH + PR, STOP BEFORE MERGE | BRANCH + PR + MERGE AUTHORIZED]
```

Leave out skill lists: integrated-workflow picks the Forge and skills per step.
Always show the delivery line with every option in brackets, as above, and
never fill it in or pick one: the owner deletes the options they do not want
before pasting. Under the prompt, say in one plain line what each option does. A line pasted
with more than one option left is an unmade choice: ask which one before
starting. Add another optional control only for a choice the owner already
made in the plan.
If integrated-workflow is not installed, say to follow the plan directly with
the harness's Forge entry, or with the plan alone on a core-only install.
Offering the prompt starts nothing.

## Keep the boundary clear

When planning a suitable dynamic workflow, use the orchestrator's
[bounded method](../workflow-orchestrator/references/dynamic-workflows.md).
State phases, package/reviewer assignments, total attempts versus concurrency,
scope/exclusions, evidence, a measurable progress baseline and stopping rules.
Start unfamiliar execution on one directory. Planning does not start that pilot.

For substantial handoffs, use existing context or input fields to identify the
essential starting sources, why they matter, their candidate/revision and what
would require refreshing them. Carry the outcome and constraints explicitly;
link older detail instead of copying the conversation. Apply the orchestrator's
[context guidance](../workflow-orchestrator/references/context-efficiency.md)
when repeated context is material; routine plans need no additional artifact.

A planning-only request does not authorize implementation, experiments, runtime
setup, external review, commits, or publication. Save a plan artifact when
requested or within the agreed task scope; otherwise deliver it in the response.
When planning is part of already authorized implementation, continue that work
without requesting the same approval again. Pause only the work that depends on
an unresolved owner decision or unmet required prerequisite.

Record capability requirements only when they affect execution. Installed files,
advertised tools, authenticated access, and observed execution are different
states. Do not claim a capability was used or a check passed during planning.

Modified by Rogemar Agent Toolkit on 2026-09-07 for portable, proportionate planning.
