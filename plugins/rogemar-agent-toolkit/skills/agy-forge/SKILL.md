---
name: agy-forge
description: Use Antigravity Forge in the agy CLI for implementation, diagnosis, refactoring, review or verification with shared Forge methods and native Gemini helpers.
license: See LICENSE.adapter.txt and LICENSE.txt
---
# Antigravity Forge

Use this entry inside the Antigravity CLI. In another host, use its
[compatible entry](../universal-forge/references/runtime-selection.md).
A request to run Forge here grants no authority to launch another provider.

At entry or resume, run [project-readiness](../project-readiness/SKILL.md)
before planning or execution. Follow the [method contract](../workflow-orchestrator/references/method-contract.md)
through handoffs and acceptance. Keep the approved plan and delivery gates.
[Workflow Orchestrator](../workflow-orchestrator/SKILL.md) alone dispatches helpers.

Choose one matching [engineering playbook](../engineering-playbooks/SKILL.md#choose-the-method)
and read it in full. Use the relevant shared `forge-*` methods and
[role contracts](../universal-forge/references/roles.md). Keep coordination,
integration and final decisions with the main agent.

## Choose the mode and model

Follow the [Forge mode and status contract](../workflow-orchestrator/references/forge-mode-status.md)
at entry, resume and dispatch. Use the explicit request, then the established
task mode, then the saved preference. If none applies, ask once and keep
mode-dependent dispatch pending. Offer Default, Peak, Balanced, Lean and Economy.
Normalize `sprint` to `economy` before looking up a column.

Read only `~/.gemini/agy-forge.json` for saved preferences. Version 1 uses
`version`, `active_mode` and optional per-role overrides under
`modes.<mode>.roles.<role>` with an exact agy model ID. Validate the version,
mode, role and ID before use. Report and preserve a malformed file. Never
overwrite it. Writing preferences requires an explicit owner request.
Saving a preference neither launches an agent nor changes a running model.

Default uses the owner's exact model and effort within the limits below.
Ask for the ID if missing.
For the four presets use the [role table](references/role-table.md) and any
valid override for that mode and role. Resolve swarm and arena participants
by the work each will do. Check IDs against `agy models`. Effort is part of the ID.

- Reserve Carbon for rare Peak assignments as `hardest-tasks` or
  `acceptance-auditor` only. Carbon has no XHigh.
- The Antigravity model named Orchestrator (not Workflow Orchestrator) requires explicit owner permission. These limits apply to overrides.
- Never fall back to Carbon, Claude or the Orchestrator model, even through inheritance.

## Reserve

Use Claude Opus 5.5 or Claude Sonnet 5.5 only when the owner names that model
in the request. Launch it with `agy --model <id>` as the main agent only.
No mode, override or fallback may select Claude. On 28 Dec 2026,
`invoke_subagent` offered no Claude models. Keep helpers on Gemini.

Reserve Claude for one hard judgment. Use Gemini for long builds.
When Claude is the main agent, name the Claude model on the status line.

## Helper fallback

If a helper model is unavailable, refused or unsupported by `invoke_subagent`,
never pass that model again this session, even for another role. Record it
in the session handoff.

In any mode, [check the main agent's transcript](#transcript-check) first.
Inherit only from Helium, Hydrogen or Neon. If the main model is known and
allowed by the owner, omit `Model` from `invoke_subagent` to inherit it.
This is the same as passing `Model: "inherit"`. Never step down to another family.
Never use `flash`, `flash_lite` or `pro`. The tool accepts them, but the
approved role table excludes them.

On success, include `model X unavailable, used default` in the status line
in both the reply and receipt. X = the requested model ID or tool label.

If the main model is unknown, inheritance is unsafe or the fallback fails,
keep ordinary work with the main agent.
Name the unavailable model and explain why in both the reply and receipt.
Report any unmet independence requirement even if inheritance succeeds.

## Run and verify

The main model is fixed at startup with `agy --model <id>`. At entry and on
mode changes, compare it with the reserve model the owner named, if any,
or the `parent-coordinator` model. If they differ, show both IDs and ask once
whether to keep the current model or relaunch manually. Offer to keep it
only if permitted.
Wait for the owner's choice before implementation or helper dispatch. Continue
with the accepted model or verify the new ID after relaunch. Carry the decision
through handoffs. A running session cannot switch its main model.

For a useful, authorized helper, give a bounded assignment with scope, checks
and stop conditions. Pass the current `invoke_subagent` `Model` label verified
for the exact selected ID, including Default and overrides outside the preset
table. If the mapping is uncertain or unavailable, use the [helper fallback](#helper-fallback).
For example, `Gemini Helium (Low)` ran as `gemini-helium-low` on agy 1.6.4.

At entry, resume and each dispatch, show one line such as
`how-explorer · gemini-4-neon-high requested · Balanced · source: task · effective model unverified`.
Use the actual mode source (request, task or saved preference). If the current
main model is unknown, use `model unverified`.

After fallback, before checking the helper's transcript, show the rejected label.

`how-explorer · model Gemini Neon (Ultra) unavailable, used default · Balanced · source: request · effective model unverified`

### Transcript check

Match the agent and turn to the correct conversation. Inspect only the
`"model"` field needed in
`~/.gemini/antigravity-cli/brain/<conversation-id>/.system_generated/logs/transcript.jsonl`.
Report the observed ID and `model verified` only with that evidence.
Otherwise keep the helper's `effective model unverified` label.
Neither tool acceptance nor a helper's self-report proves its model.
Report mismatches promptly and stop affected work if the
observed model violates the assignment. Include unresolved differences in the receipt.

After verification, keep the fallback notice and add the observed ID.

`how-explorer · model Gemini Neon (Ultra) unavailable, used default · observed gemini-4-neon-high · Balanced · source: request · model verified`

The shared methods derive from Lauren Tan's PStack and poteto-mode.
See [the MIT notice](LICENSE.txt) and [adapter license](LICENSE.adapter.txt).
