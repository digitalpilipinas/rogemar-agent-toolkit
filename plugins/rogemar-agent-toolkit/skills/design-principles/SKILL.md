---
name: design-principles
description: Use to set or change project principles, the durable hard constraints and preferences that later decisions rest on. Starts when a project has none and work needs a decision, when the owner states a durable preference (always, never, we prefer), or when the same decision comes up twice. Not for generic engineering advice (forge-principle skills), success measures (project-goals) or a one-off choice.
---

# Design principles

A principle settles future decisions, so the agent can decide without asking again. It belongs to the owner.

## 1. Find what already exists
Look for the project's principles before writing any: an AGENTS.md section, decision records, design docs, then `docs/design-principles.md`. Extend the one the project uses. Create `docs/design-principles.md` only when there is no equivalent.
Proof: the file and line, or where you looked.

## 2. Draft from real decisions
Use what the owner said and what was actually decided, quoted with its source. Existing behaviour is a baseline, not a principle, until the owner says so. Start with the few that the work at hand needs.

Each entry has:
- **Kind:** hard constraint (never traded) or preference (gives way to a stated stronger reason).
- **Rule:** one plain sentence that would settle a named future decision.
- **Why:** one short line.
- **Source:** the owner's words and date, or the decision record.

If a rule would not change any decision, drop it. If it conflicts with an existing one, show both and ask which wins.

## 3. The owner approves
Agents propose wording; only the owner adopts, changes or removes a principle. Ask with ask-the-owner (when installed): show the exact sentence and what it will rule out. Silence is not approval. Until approved, label the draft proposed and decide under the current rules.

## 4. Record it
With repository write authority, write the approved wording into the file from step 1. Without it, hand the text to the owner. Pass every approved change through decision-follow-through (when installed), so planned work that the change affects is updated or flagged. Writing a principle grants no authority to change code, deploy or publish.
Proof: the diff, and the owner's approval it rests on.

## When not to use
How success is measured: project-goals. Generic engineering principles: forge-principle-* skills, by name. Reusable lessons from finished work: project-learning. A one-off choice: decide it, or ask with ask-the-owner (skills used when installed).

## Wrong and right
Wrong: the owner says "never send data off the device", and the agent follows it today but writes it nowhere.
Right: "Proposed hard constraint: user data stays on the device. Why: you said so today. It rules out hosted analytics. Add it to docs/design-principles.md?"

Inspired by Lauren Tan's description of a `/design-principles` skill; written independently.
