---
name: project-goals
description: Use to set or change success measures for the whole project or one subsystem, giving each goal an observable measure, how it is checked and its priority. Starts when work needs a bar that nothing states, when the owner says what success looks like, or when two goals compete. Not for principles and preferences (design-principles), the acceptance checks of one task (create-plan) or analytics reports.
---

# Project goals

A goal says how you would know the project, or a part of it, is succeeding. It belongs to the owner.

## 1. Find what already exists
Look before writing: README or AGENTS.md goal sections, product and design docs, decision records, budgets enforced by tests or CI, then `docs/project-goals.md`. Extend the one the project uses. Create `docs/project-goals.md` only when there is no equivalent.
Proof: the file and line, or where you looked.

## 2. Draft measurable goals
Cover the whole project first, then only the subsystems the current work touches.

Each entry has:
- **Goal:** the outcome in one plain sentence.
- **Measure:** something observable, with a target.
- **Check:** the command, test, report or manual step that reads it.
- **Priority:** which goal wins when two compete.
- **Source:** the owner's words and date, or the record.

Never invent a target or a current value. Write "target not set" or "not measured" and leave it visible. A measure nobody can check is not yet a goal.

## 3. The owner approves
Agents propose wording; only the owner adopts, changes or removes a goal, its target or its priority. Ask with ask-the-owner (when installed), one decision at a time with a recommendation. Silence is not approval. Until approved, label the draft proposed.

## 4. Record it
With repository write authority, write the approved wording into the file from step 1. Without it, hand the text to the owner. Pass every approved change, including a goal that is added, tightened, lowered or removed, through decision-follow-through (when installed), so planned work it affects is updated or flagged. Recording a goal grants no authority to add tracking, collect data, deploy or publish.
Proof: the diff, and the owner's approval it rests on.

## When not to use
Rules for how to decide: design-principles. Acceptance for one task: create-plan. Running a check that already exists: just run it (skills used when installed).

## Wrong and right
Wrong: "Goal: the app is fast."
Right: "Goal: search feels immediate. Measure: results in under 300 ms on the oldest supported phone (proposed target). Check: the search timing test, not written yet. Priority: below never losing data. Approve the target?"

Inspired by Lauren Tan's description of a `/project-goals` skill; written independently.
