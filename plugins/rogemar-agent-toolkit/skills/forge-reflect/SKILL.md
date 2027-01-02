---
name: forge-reflect
description: "Review the current task for durable lessons using judgment, tooling and divergent lenses. Propose lesson candidates and skill improvements; project-learning writes project lessons; apply skill improvements only when explicitly authorized with cited evidence."
license: MIT
---
# Reflect

## Forge execution contract

Read [the shared Forge runtime](../workflow-orchestrator/references/forge-runtime.md) before dispatch or a runtime action. This skill supplies the method. The active Forge entry selects the profile router.

Extract durable lessons from the current task and propose improvements to the skills or structures that own them. Invoke on an explicit reflection request or when a recurring lesson merits a proposal; ordinary task completion does not authorize global edits. This skill proposes lesson candidates; `project-learning` writes project lessons.

## 1. Ground the reflection

Use the shared [bounded retro method](../engineering-playbooks/references/companion-methods.md#reflect)
for evidenced environment, navigation, tooling and recurring-error friction.

Use the supplied current conversation or a verified task-specific transcript mapping per `forge-recall`. Limit any history access to the authorized workspace and time window. If no transcript is available, create a short in-task digest of observed decisions, corrections and outcomes. Do not scan unrelated conversations.

## 2. Apply independent lenses

Apply the [shared review contract](references/review-contract.md) with the relevant judgment, tooling or divergent lens from `references/judgment-reviewer.md`, `references/tooling-reviewer.md`, and `references/divergent-reviewer.md`. Include that contract and essential assignment limits in any handoff. Ask the orchestrator for read-only reviewers only where independent work helps; it selects a bounded panel and resolves `reflect-judgment` and `reflect-tooling` preferences under the active routing policy. A missing connector is an evidence gap, never a reason to grant write access. Reviewers return cited findings without file edits, messages, or nested delegation.

## 3. Synthesize and route

Use `references/synthesizer.md` to produce Accepted, Rejected, and Backlog findings, including evidence and destination. Here Accepted means a review recommendation, not learning acceptance or edit authority. The parent may synthesize directly. Prefer an existing owner skill. If a lint rule, metadata flag, script or runtime check can enforce the lesson more reliably than prose, route it to structural work. Do not convert one-off preferences into permanent policy or force a finding from an already-covered session. Route project lesson candidates to `project-learning`; do not write project lesson files directly from here.

Where does this lesson belong? Send each accepted lesson to exactly one place:
- **Project note**: a fact or rule about this project (through `project-learning`).
- **Plan**: it changes the current or next piece of work.
- **Skill file**: it would help on other projects too; propose the edit to the owning skill.
- **To-do**: it needs work that is not being done now; record it as a backlog item.
If it fits none, drop it. (Idea credited to poteto's brainmaxxing, MIT; written in our own words.)

## 4. Apply authorized changes

Present the concrete changes before requesting any permission that is actually missing. Honor approval already supplied for the exact scope; do not ask again. Global skill edits and memory writes need explicit user authority. Never edit a skill under `plugins/cache/`; a reinstall overwrites it. Edit an authorized source or personal copy instead. Backlog issues and messages also require authority; otherwise retain local proposals. Use the installed skill-authoring method for substantive skill creation or revision, validate the result, and preserve unrelated edits. Never assume a reflection request also authorizes publication.

## 5. Report

List applied changes and verification, proposed changes awaiting a decision, backlog kept locally or explicitly submitted, and rejected findings with reasons. Preserve uncertainty and never claim a proposed lesson was installed or activated.
