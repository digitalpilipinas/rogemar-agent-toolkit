---
name: decision-follow-through
description: Use when a decision changes, rejects or replaces something, before building or ordering work from an older plan or design, and before joining branches or closing a phase. Stops rejected things living on, recorded decisions that never get built, and finished work left behind. Not for a small fix with no replaced behaviour on one branch.
---

# Decision follow-through

Logged is not planned. Planned is not done. Done on a branch is not delivered.

## 1. Before building or ordering
Search the decision record and the tracker for the subject, newest first, including unmerged branches. Cite the line you are building from. If the input (plan, design, old order) is older than a decision on the same subject, the decision wins: flag it.
Proof: the order or commit names the decision.

## 2. When a decision arrives
Record it with date and the owner's words, then answer three things:
1. What does it replace or reject?
2. Who removes that, and where in the plan?
3. Who builds the new one, and where in the plan?
A decision with no task and no place in the plan is listed to the owner as unplanned, not as handled.
Proof: record entry pointing at task ids.

## 3. Remove what was replaced
Find every use of the old thing, in code and in drawings, orders and test expectations. Remove it, or record why it stays. While the removal is open, nobody spreads the old thing further.
Proof: a search for the old name returns nothing, or only the listed exceptions. Code APIs: read the migrate-callers-then-delete-legacy-apis principle from the engineering-playbooks principle index (`references/principles.md`, when installed).

## 4. Before joining or closing
List branches and worktrees with commits or changes not in the target. For each: join, keep with a reason, or propose dropping to the owner. Never delete on your own.
For each decision of the phase: built (commit still contains it), seen, or named as open.
Proof: the list, in the existing gate record.

## When not to use
A small fix with no replaced behaviour and one branch. Session or harness resume state: integrated-workflow durable handoffs; write this skill's decision list into that record, not a second file. Reusable engineering lessons for future tasks: project-learning. Why something was built this way: forge-why. Recovering where work stopped: forge-recall (each when installed).

## Wrong and right, from what happened
Wrong: an animated background was rejected. The rejection was written down with no removal task; three weeks later a new job copied it onto more screens.
Right: "Rejected: animated background. Task: remove from the four places that use it, before any screen that reuses them. Until then, do not add it anywhere."
