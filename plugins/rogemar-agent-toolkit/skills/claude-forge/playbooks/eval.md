# Eval

Read [the Claude runtime contract](../references/claude-runtime.md) before any worker, model, tool, or publication action. Resolve companion names through [the companion index](../references/companions.md). The method below is the shared engineering playbook, with links adjusted so they resolve from this package.

**You own the experiment design. Plan, blind, run, synthesize.**

Evals test how a change affects agent behavior before promoting it: a new skill variant, a structural change, a prompt tweak. The failure mode is the observer effect. An agent that knows it's being evaluated behaves differently, so candidates must run blind.

**Non-negotiables for blinding:**

- No `eval`, `test`, `judge`, `experiment`, `rubric`, `score`, `compare`, `benchmark`, `candidate`, or `blinded alternatives` in any directory, file, or prompt the candidate sees.
- The candidate prompt looks like an organic user request. State the goal, not the meta. "build me a small todo cli" not "show me how you follow the principles chain".
- No chain-eliciting cues. Don't ask the candidate to list which skills, principles, or files they applied; that meta-prompt inflates citation behavior. Ask for design notes generally and grade chain-following from code shape, not self-report.
- Sanitize directory and slug names. Use project-shaped names a user might pick, not labels like `candidate-1` or `agent-a`.
- Don't tell the candidate other candidates exist.
- The judge can know it's judging but sees outputs by sanitized label only, never by model name.
- Scoring two variants (not pairwise): one judge scores both sets in a single pass on one scale, blind to which set each came from. Two judge runs with different prompts don't compare, the calibration drifts.

**Steps:**

1. **Frame.** State what variant is under test and what behavior counts as success. Write the rubric (3-6 concrete criteria) for the judge only. Hold it back from candidates. Before any run, freeze the variants, tasks, grading checks, exclusion rule and promote threshold. Compare against an unchanged control on the same task and model. Add a task the edit should not affect when it could over-trigger, and for a multi-part edit drop one part at a time so dead clauses do not ride along. Scale these controls to the change; use only those that can change the decision.
2. **Set up sanitized environments.** Per-candidate working dir with the variant in place. Plant any context an organic task would have: a project skeleton, the skills the candidate would naturally read.
3. **Author one organic prompt.** What a user would type. No leakage of what's being measured. Try the control once first, so a task it always passes or always fails is replaced.
4. **Request bounded independent candidates through the orchestrator** using available profiles qualified under the active routing policy and the blinding rules in this playbook. Each works in its own sanitized dir; same prompt to each.
5. **Unless exact checks already settle the result, request one read-only blinded judge through the orchestrator** with an independent lens using the same blinded comparison. Judge sees outputs by sanitized label and the rubric, never a model name.
6. **Verify behavior from artifacts and available tool evidence.** Use only exact task-specific traces supplied by the runtime or verified through task metadata, scoped to the authorized experiment. Never scan unrelated history. If tool-read evidence is unavailable, report chain-following as unverified; citing a skill does not prove reading or applying it. Do not invent model identity from requested parameters.
   Check in the same traces that each arm got its own variant and the control saw no sibling variants, history or other runs. Run at least two trials per task and model when chance could flip the result, and call a gap inside that spread inconclusive. Report totals over all assigned runs before totals that drop failed or non-adherent ones. Decide with exact checks first and skip the judge when they settle it. For pairwise judging, swap the order in a second pass, count a flipped winner as a tie, and check that winners are not just longer.
7. **Read every candidate output yourself** end to end. Compare to the judge's verdict when a judge ran. Disagreement means a model is biased or the rubric is ambiguous. Synthesize.

**Reply:** variant under test, rubric, per-candidate notes, the exact-check result or judge's verdict, your synthesis, and a recommendation for whether to promote the variant.


## Regression evals

Use this section when an AI feature, prompt, skill or agent behavior is changed
repeatedly, not for a one-off comparison.

- **Keep a lasting set.** Start with 20 to 50 real inputs from logs or past
  tasks, each with a written statement of what a right answer is. Include typos,
  hostile or confused inputs and edge cases, not only happy paths. Every bug a
  user or reviewer finds becomes a new case, so it cannot ship twice.
- **Cheapest check first.** Exact checks in code (valid format, required fields,
  length, forbidden content), then comparison with known-good answers, then a
  judge for what code cannot check.
- **Judge claims, not answers.** Split an output into its claims and ask the
  judge yes or no for each: is this claim supported by the source? Avoid 1 to 10
  scores.
- **Check claims against what ran.** When an output says an action happened,
  such as a refund, a write or a test run, confirm it in the tool calls or logs.
  Text alone is not evidence.
- **Check the judge.** Grade 20 random judge verdicts by hand before trusting
  the rest, and again when the judge prompt or model changes.
- **Report per category.** Give pass counts per category, such as "47 of 50",
  next to the total. A steady total can hide a category that fell.
- **Run it on every change** to the prompt, model, skill, tools or source
  documents, and compare with the last accepted run before promoting the change.

Use [Explain the Number](../../engineering-playbooks/references/principles/explain-the-number.md) before generalizing an evaluation result. Retain failures, actual trial counts and uncertainty.
