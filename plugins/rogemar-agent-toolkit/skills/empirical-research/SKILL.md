---
name: empirical-research
description: Use when asked should we build, adopt or change something, such as a new feature ask, an architecture choice or a dependency or tool adoption. Tests it against the project's principles and goals with the cheapest observable check, then says adopt, adapt, reject or ask the owner. Not for trivial edits, one-lookup questions, gathering cited sources (research-synthesizer), comparing competing designs (forge-arena) or planning settled work (create-plan).
---

# Empirical research

Take the proposed change from the request or discussion. Compare it with keeping the current behavior. A verdict grants no authority to implement, deploy or change policy.

## 1. Find the decision criteria
- Read the project's principles and goals where design-principles and project-goals keep them (default `docs/design-principles.md` and `docs/project-goals.md`, or their equivalents). Check project-wide goals and those of the affected subsystem.
- If either is missing or thin, check repo instructions, design docs, accepted decision records and tests. Cite file and line for each criterion. Separate explicit commitments from inferred conventions. Existing behavior is a baseline; never promote it to a requirement without support.
- Separate hard constraints from preferences and use documented priorities. With no usable criteria, test the outcome stated in the request. Mark other assumptions provisional, leave missing targets and conflicts visible, and continue with checks that hold across plausible readings.

## 2. Decide what would settle it
Before testing, write down the choice, who it affects and the observable difference that would justify changing course. Name a result that would rule the proposal out.
Set a small budget in checks, time or cost, keeping one check to challenge the provisional result. Stop after that challenge when the criteria settle the choice, or at the budget limit. Running out of budget is evidence for neither side.

## 3. Try to rule it out cheaply
Run the least expensive authorized check that could disprove the key claim.
- Behavior: a failing case or disposable prototype, baseline and proposal on identical inputs.
- Performance: representative workloads under the same conditions; repeat noisy runs and report the spread.
- Compatibility: the version from the lockfile or runtime, then its primary docs, release notes or source; test if doubt remains.
- Precedent: the diff, tests and reason for a change or revert, and whether those conditions still hold.

Record each command and input, commit and path, or source URL and version with what you observed. Keep inferences separate. A failed lookup is **unknown**. Report absence only within a scope you actually checked.

## 4. Challenge the provisional verdict
Name the strongest case for reversing it and actually try it, even if the first result looked decisive: replay an edge case, remove a benchmark confounder, or test the smallest fix for a rejected proposal. If you recommend a fix, test the new failure it could introduce; an unverified fix stays a follow-up. Record what changed, including conflicting results. If blocked, report the untested claim and how it limits the decision. Never report a planned check as evidence.

## 5. Make the call
For each relevant principle and goal give its citation, **supports / violates / untouched / unknown** and a reason tied to evidence. **Untouched** needs a demonstrated lack of impact. A tally cannot override a hard constraint.

- **Adopt** when the proposal meets the bar and respects the constraints.
- **Adapt** when a specific tested revision meets the bar. Say exactly what changes.
- **Reject** when evidence rules it out or shows it misses a required benefit.
- **Ask the owner** when a material tradeoff, missing authority or unresolved fact could change the choice and no permitted check within budget can settle it. Use ask-the-owner (when installed): one question, recommendation first, and how the answer changes the call.

Decide without asking when the same verdict holds across the remaining uncertainty. If no empirical check succeeded, ask, and name the smallest check needed.

When the rules miss or conflict on a criterion, cite the case that shows it and propose exact wording for design-principles or project-goals. Leave it unapplied until the owner approves, and decide under the current rules.

Return a short record: decision, criteria, checks, strongest counterevidence, unknowns and proposed edits. End with one verdict, confidence (high, medium, low) with a reason, and the observation or policy change that would reverse it.

## Example
"Should we ignore URL fragments when deduplicating bookmarks?" Goal: merge repeat saves. Constraint: keep every saved section. Check: save `/guide#install` twice and `/guide#usage` once. Full URLs give two keys; stripping fragments gives one and loses a section. Challenge: `<h2 id="install"><span id="setup">` gives two anchors for one section; full URLs kept two keys, stripping kept one. How often this happens in real imports is unknown. **Reject** blanket stripping, high confidence. Reverse if the saved unit becomes a page.

## When not to use
Trivial edits and questions one direct lookup answers. Collecting cited facts: research-synthesizer. Comparing several built candidates: forge-arena. Sequencing work already decided: create-plan (each when installed).

Adapted from Dan McAteer's `empirical-research` skill (MIT, see [notice](upstream-notices/LICENSE)); inspired also by Lauren Tan's description of her three skills.
