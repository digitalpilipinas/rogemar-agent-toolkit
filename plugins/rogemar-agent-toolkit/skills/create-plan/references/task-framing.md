# Bounded task framing

Use inside the current task owner, not as another planner. The original request,
current repository contract, explicit source boundary and actual permissions stay
authoritative. A shorter or more polished prompt is a candidate improvement, not
proof of better execution.

## Select the interaction once

When a new feature, project or plan starts in everyday words, or the domain
is unfamiliar, use [forge-reframe](../../forge-reframe/SKILL.md) if installed.
Run it once per feature and reuse the result.
Include the result in the proposed plan or reply. Edit a plan file only when writes are authorized and the plan is not approved.

| Context | Behavior |
| --- | --- |
| Prompt-only request | Return the requested prompt; no downstream execution. |
| Explicit review-first request | Present one copy-ready prompt with material changes and gaps; wait. |
| Precise request or approved continuation | Preserve the existing brief and proceed within authority. |
| Authorized implementation | Use a brief internal framing pass; do not ask again for routine edits or checks. |
| Consequential unresolved ambiguity | Pause only the dependent action and resolve the missing decision. |
| Direct / refine-and-run | Respect that mode, but never treat rewriting as additional permission. |

Dedicated prompt-refinement tools may retain their configured review-first default.
Do not silently replace that user preference. Ordinary implementation uses adaptive
framing, not a compulsory prompt-review checkpoint. The optional orchestrator
`workflow_contracts.py framing` operation validates this selection from explicit
inputs; it does not infer intent or grant authority.

## Bounded decision questioning

Put each decision to the owner with ask-the-owner when installed: one per
question unless they ask for a batch. Word it so "yes" accepts your recommendation.

For a consequential design fork or an explicit grilling request, investigate
discoverable facts first. Ask one unresolved owner decision at a time unless
the owner asks for a batch; give a recommendation and tradeoff for each. Questions depending
on an unanswered choice wait until that choice is settled. Reuse settled answers
and continue independent approved work. End when the material decisions needed
for the next authorized step are resolved. A fuller interview is an explicit
option, not a requirement for ordinary tasks or every sprint.

When the work changes domain meaning, compare the project's existing terms with
code and concrete edge cases. Resolve ambiguous ownership or overloaded terms
before they affect interfaces. Qualify a generic noun (action, event, status, type) with its owner when it would mean two things in one context, such as Message Action; leave it bare where it means one thing. Reuse existing documentation conventions; record
only useful durable definitions or consequential, hard-to-reverse tradeoffs.

Adapted from Matt Pocock's grilling and domain-modeling methods at
`24fe0ef7737efae15c87225755e9f6f5965e4888`; bounded to this workflow's scope and
approval rules. See [MIT notice](../upstream-notices/mattpocock-LICENSE).

## Smallest complete brief

Carry the requested deliverable, relevant baseline, accepted scope/non-goals,
permitted actions, decisive evidence, observable acceptance, and material unknowns.
For large handoffs, include source locations and revisions plus whether the receiver
can actually access them. Do not duplicate complete transcripts or expose private
source merely to make a handoff self-contained.

Use only the affected disciplines. A visual change does not imply a backend
migration; a review does not imply fixes; drafting does not imply sending. Keep
creative choices open where the user specified an outcome rather than an approach.
Preserve supplied exact text and source-only requests. Research-enabled work may
add current primary evidence within its permission boundary; source-faithful work
must not silently import outside conclusions.

## Reuse and evaluate

When a request supplies a ticket, resolve its actual tracker/repository identity,
title, type and current body before planning implementation. Distinguish research
or decision tickets from implementation-ready work. If publishing an authorized
breakdown, create actual ticket IDs first, then wire dependency and parent links;
never turn temporary labels such as T1 into guessed issue numbers. Prefer native
relationships when supported and preserve one authoritative dependency record.
An unavailable tracker leaves identity unresolved; use an explicitly supplied
local brief only with its limitations stated.

Keep one plan and original requirement record. A materially changed requirement
needs reconciliation, not silent rewriting. Skip recursive refinement and redundant
plans. Compare original and refined briefs on equivalent held-out tasks, including
intent fidelity, successful authorized work, missed constraints, review effort,
clarification burden, latency and total cost. Retain failures as evidence. Do not
claim this procedure trained model weights or that a prompt file applied runtime
permissions.

## Optional rigor check

When the brief lacks a decisive method or evidence, ask internally:

1. What would an experienced practitioner add to this method?
2. Which original evidence should the investigation start from?
3. Which available tools and concrete methods fit the task?
4. What independently observable result would establish correctness?

Use the answers to repair the existing brief, not to expand its goal, require
another approval round or create a recursive prompt-refinement task. Skip this
lens when the current brief already answers the material questions. A rewritten prompt asks the agent to prototype any choice an experiment can settle, within its permissions, and recommend from what it observed; product and preference choices stay with the owner.
