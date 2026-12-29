---
name: run-agent-lanes
description: Run several coding agents or sessions as lanes under one lead. Use before writing an order to another agent, when a lane finishes, stalls, is paused or changes agent, and whenever two or more agents (Claude, Codex, Gemini, managed terminals) work on the same project, even if nobody says "lanes". Not for one agent using its own sub-agents on one task (use integrated-workflow or forge-swarm).
---

# Run agent lanes

Agents do not see each other's conversations, skills or tools. Whatever is not in an order, a result or a shared record does not exist for the others. Launching a managed terminal is agent-collaboration-terminal; this is what goes through it.

## 1. Lanes, not agents
Write a lane table once per programme: what the lane makes, usual agent, stand-in, skills, what it hands to whom. Keep at least: lead, build, check, record. Put the table and every STATUS in the existing task record.
The existing lead coordinates the lanes within the roles and permissions already assigned. integrated-workflow (when installed) keeps its lead, writing and merge limits; workflow-orchestrator still decides whether a worker is needed.
A builder's own checks are not the independent review, in a new session either.
Proof: the table exists and every running job names its lane.

## 2. The order (about one page)
Lane, goal, input files and commit, allowed files, skills by name, what proves it is done, what it hands over.
- Copy nothing from an old order without rereading the current decisions.
- A limit or refusal cites the decision it rests on. Your own idea goes under "Proposed, not approved".
- Make sure no standing header switches off a method you expect (for example "no helpers").
- Follow workflow-orchestrator's writer-isolation for worktrees, shared files and exclusive resources. A lane that does not load a shared constraint (one heavy job on the machine) gets it in the order.
Launched through agent-collaboration-terminal: keep its result.md headings and put the STATUS line at the end of `## Summary`.
Proof: the order file.

## 3. The result
Every job ends with: `STATUS: point, done, proof, open`. A new need from another lane's field is `NEW REQUIREMENT: what, evidence, blocking or not`.
The lead looks at the proof itself, then passes STATUS and any new decision to the record lane. The record lane confirms what it took in.
Proof: the record holds every finished job's STATUS.

## 4. Keep lanes moving
At every result and check-in, list independent work that will not go stale before leaving a lane idle. Bundle small corrections into one order: a tiny job costs almost as much as a real one. Send work out before asking a question that blocks you.

## 5. Pausing or swapping a lane
Name who takes over its standing duty (tracker entries, watching a run). Hand over scope, skills, commit, unsaved work, running jobs, holds, next step. Keep any assignment the owner pinned. Ask only when a change goes beyond the authority already given.

## When not to use
One agent with its own helpers on one task: integrated-workflow and writer-isolation are enough. A one-session fan-out for one bounded task: forge-swarm.

## Wrong and right, from what happened
Wrong: a lane was rested to save usage. It was the one that entered job results in the tracker; nobody took over, and 38 jobs had no entry.
Right: "Planning rests until the reset. Its tracker entries move to the record lane from the next job; the lead sends each STATUS there."
