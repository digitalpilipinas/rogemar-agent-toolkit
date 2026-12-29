---
name: forge-show-me-your-work
description: "Keep a local evidence-backed decision trail for long or multi-phase work when the task handoff record is not enough. Audit actual results and apply publication authority separately."
license: MIT
---
# Show me your work

## Forge execution contract

Read [the shared Forge runtime](../workflow-orchestrator/references/forge-runtime.md) before dispatch or a runtime action. This skill supplies the method. The active Forge entry selects the profile router.



For work a human reviews after the fact, a decision trail lets them reconstruct what was decided, why, and on what evidence, without rerunning the work or reading the whole transcript. Reuse the current authoritative task/evidence record so the trail is consistent and a future agent can find it. Do not start a competing log.

When the task handoff record already captures each material decision, its reason, and its evidence link, the handoff record is enough. Do not open a separate decision trail or TSV for ordinary work. Add a separate log only when a long multi-phase run, loop, or post-hoc audit needs row-by-row history or a sortable table export that the handoff record cannot hold cleanly.

## Optional TSV format

Use this format only when no adequate task record exists or a table export is useful. Keep the existing record authoritative. A single TSV file can hold one row per material decision. TSV because GitHub renders it as a sortable table, `column -s$'\t' -t` and spreadsheets read it, and a row appends with one command. Cells stay single-line. Evidence is a pointer, not prose.

For a selected TSV export, copy `references/decision-log-template.tsv` (the header row). Columns:

- **ts.** ISO8601 timestamp. The timeline axis.
- **phase.** The phase or workstream.
- **decision.** What was chosen or done, one line.
- **why.** The reason in plain words. If a principle drove it, say it plainly (`explored options first, this was a one-way door`), not as a jargon tag.
- **evidence.** A link or path that proves it: commit SHA, PR number, `file:line`, or an artifact, trace, or screenshot path. Never a paragraph.
- **result.** The outcome or predicate state: `tests green`, `reverted`, `pixel-diff 0`, `INCONCLUSIVE`, `open`.

An example, plain-spoken so a reviewer reads it at a glance. This is illustration only; don't copy these rows into a real log.

```
ts	phase	decision	why	evidence	result
2026-05-24T09:02:00Z	frame	counted the work first, about 100 components and roughly 75 hours	wanted to know the size before starting a long run	commit 3a9f1c2	found 5 things to sort out before starting
2026-05-24T09:40:00Z	harness	took screenshots of the old version before changing anything	so we can compare old against new and catch any visual change	scripts/snapshot.sh, baseline/	saved 120 reference screenshots
2026-05-24T11:15:00Z	widget	moved the widget styles over without changing how it looks	keep the change small and the result identical	commit 7c21e0a, pixel-diff 0	looks identical, tests pass
2026-05-24T12:30:00Z	widget	threw out a helper's work because its screenshots were blank	checked the real files instead of trusting its summary	worktree reset	reverted, tightened the instructions for next time
```

## Logging a row

Write each entry the way you'd tell a teammate what you did. Plain words, concrete actions, no AI speak or abstract jargon (the **forge-unslop** skill applies to log text too). A reviewer should understand each row without decoding it.

When using TSV, the optional helper keeps rows well-formed: `scripts/log.sh <logfile> <phase> <decision> <why> <evidence> <result>`. It stamps `ts`, writes the header on first use, strips stray tabs/newlines, and prefixes any cell starting with `=`, `+`, `-`, or `@` with a single quote so a reviewer opening the log in a spreadsheet doesn't trigger formula execution. A bare `printf` appending a row works too, but mind those same bytes if cells come from generated or user-supplied text.

Log decision points and checkpoints, not every action: a fork chosen, a unit completed with its verification result, a pivot or revert with its trigger, a blocker surfaced, a gate fixed. For loop runs, one row per iteration. Skip the trivial and self-evident.

## Where it lives

By default the log is a working artifact, not committed. Keep it at `decisions.tsv` in the work dir, or `.audit/<task-slug>.tsv` when several efforts run at once, and leave it out of git. Most work doesn't need a committed trail; the local log still keeps the run honest and can be discarded after.

With explicit commit authority, include it when the work is ambitious enough that a reviewer needs the trail to trust the result: a large cross-language port, a multi-week migration, anything where confidence has to be shown rather than assumed. A committed log renders as a table in the PR.

## Rules

- One row is one decision or checkpoint. If it doesn't fit on one line, the decision isn't crisp yet.
- Append-only. A wrong call gets a new row that supersedes it. Use superseding corrections rather than rewriting the record, except for explicitly required privacy redaction.
- Prefer evidence produced by committed scripts over hand-made one-offs, so a reviewer can re-run it (the [encode-lessons-in-structure](../engineering-playbooks/references/principles/encode-lessons-in-structure.md) principle).

## Audit the log against the transcript

At handoff, compare each row with actual artifacts and the current task record. Use `forge-recall` for any verified, authorized task-specific history. Missing transcript access does not justify scanning unrelated tasks.

- Follow evidence pointers and confirm the stated result.
- Correct invented, inaccurate or superseded claims with a new row.
- Add material missing decisions, pivots and blockers without padding the log.
- Keep secrets and private data out of the log; redact them when required.

## Independent review of the trail

Request a bounded read-only review through the orchestrator when the run's risk or breadth warrants it. The reviewer checks weak evidence, skipped proof, scope drift and unresolved risks. Another profile from the active router is optional under the active routing policy; independent framing does not require another provider or family. Prefer another vendor's model when the router offers one within limits. Report requested and observed model metadata separately and omit an unobserved model claim. Return a concise list of actionable flags or state that none were found in the reviewed scope. Do not invent an extra universal handoff gate.

## Reviewing the trail

Read top to bottom, follow the evidence pointers, spot-check. GitHub renders a committed TSV as a table; `column -s$'\t' -t decisions.tsv` renders it in a terminal. A row whose evidence doesn't resolve, or whose result is unverified, is the audit catching a gap.

## Composing this skill

Other skills may reuse this evidence method within their current authoritative record. Preserve that record's schema; the optional TSV format must not replace a programme board or acceptance ledger.
