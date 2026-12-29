---
name: forge-reframe
description: "Use once per feature when a new feature, project or plan starts from an everyday-language request, or when planning in an unfamiliar domain. Clarify the request in your reply or an authorized draft plan."
license: MIT
---
# Put the owner's idea into words the team can use

Use the [shared Forge runtime](../workflow-orchestrator/references/forge-runtime.md).
Start with the owner's exact request, examples and available project files.
Reuse the result already in the plan for this feature. Skip routine edits,
standalone definitions and later steps of an agreed plan.

1. If the request could mean different things, name the two or three likely
   problems. Give each a term and a concrete sign that distinguishes it.
   Explain which fits best and why. Keep a choice that would change the
   outcome open for the owner.
2. Rank useful terms by how much they change what the team would build.
   Aim for 8 to 12 without padding. For each, explain it in one plain
   sentence, point to the owner's words it describes and show what they
   can now ask a developer to do. Link a real project, system or paper.
   Open each link and confirm it uses the term that way.
   Respect source and access limits. Omit unverified citations and flag
   gaps when you cannot check a term.
3. Point out any missing constraint or edge case that matters to the owner.
4. Compare two or three other fields that solve a similar problem. Say
   which ideas and words transfer and where each comparison breaks down.
5. Rewrite the request using only the terms that make it clearer. Keep the
   owner's goal, limits and settled choices intact. Put the rewrite,
   useful definitions and open assumptions in the existing plan file
   only when plan writes are authorized and the plan is not already approved.
   Otherwise keep the pass read-only and include them only in your reply.
   New ideas remain suggestions until the owner agrees.
   When invoked from `integrated-workflow` for a new idea without an approved
   plan, continue to `create-plan`, show the concrete plan, ask "Do you
   approve this plan?", and stop without building.
