# Codex routing policy and preferences

Use `scripts/resolve_profile.py` as the single qualifier. A resolution is not a
worker launch or proof of effective identity. Other harnesses use native routers.

## Modes

| Mode | Lead to launch | Helper pool (efforts) |
| --- | --- | --- |
| Default | Exact user-selected model and effort | Same exact profile for all ordinary roles |
| Peak | GPT-6.3 Astra / xhigh | Astra, Sol, Terra, Luna: low to xhigh |
| Balanced | GPT-6.3 Astra / high | Astra low to high; Sol low to xhigh; Terra, Luna low to high |
| Lean | GPT-6.3 Astra / medium | Astra, Sol low to high; Terra, Luna low to medium |
| Economy | GPT-6.2 Sol / high | Sol low to xhigh; Terra low to high; Luna low to medium |

In a named mode each helper takes its row of the difficulty table in
[role mapping](role-mapping.md): Hardest, Core work, Routine or Chores. The lead
does not cap a helper: Lean's Hardest row (Astra / high) sits above its lead
(Astra / medium), and helpers follow the table whatever lead was launched. A role
default no longer needs paired evidence; research-based defaults report
`research-default-provisional`, and a matching paired record reports
`qualified-for-tested-contract`. The six consequential judging roles use the
Hardest row and cannot go below it. A recorded failure moves the job up one row.
Pools bound explicit candidates and preferences; availability alone is not task fit.

The catalogue owns exact-generation IDs, supported efforts and the support profiles.
GPT-6 Luna supports low through max, not ultra. Only current models are assigned:
GPT-6.3 Astra, GPT-6.2 Sol, GPT-6.1 Terra and GPT-6 Luna. Retired models (GPT-6
Astra, GPT-6.1 Sol, GPT-6 Sol, GPT-5.6 Sol, GPT-5.6 Terra, GPT-5.6 Luna) are
rejected everywhere, including Default, preferences and consultant exceptions;
their records stay as history and are never translated to a successor.
Persistent (GPT-6.3 Astra only) is outside the catalogue.

Without a named mode, named roles use the Balanced table exactly as in Balanced
mode (owner decision, 2 Jan 2027): no lead copying, no lead ceiling and no
paired-evidence rule. Role-less work inherits a current lead or names a Balanced-pool
profile; an older lead such as GPT-6 Astra cannot be inherited. Tier ordering is owner policy, not
a measured intelligence ranking. Default permits any actually supported exact
current user profile, including Ultra, without automatic escalation.

Only `hillclimb` and `hardest-tasks` can use a verified exact consultant exception,
and only for a profile outside the mode pool. Provisional records cannot dispatch
as exceptions. Required quality checks do not change by mode. A parent fallback
does not satisfy an independent review gate.

Aliases: `supreme → peak`, `optimize → balanced`, `budget → lean`, `sprint → economy`.
Existing `budget` keeps its historical meaning. No new Auto mode or automatic
mode choice from the parent is introduced.

## Requests

Provide `parent: {model, effort}`, the live `catalog: [{model, efforts}]`, `role`,
`mode` and a concrete `task_reason`. `target` defaults to `worker`; `parent` returns
only the desired profile and whether it differs. Explicit `mode: null` means the
no-mode route (Balanced table for named roles) and overrides saved preferences; omitted mode may use them.

Optional fields:

- `consequential: true`: route security or architecture judgment within any role to
  at least the mode's Hardest row (Balanced's Hardest row without a mode).
  False cannot relax the catalogue-protected roles.
- `implementation: true`: mark implementation. Paired executable coding evidence
  only labels the route. Catalogue coding roles, including ui-designer, set this automatically. Inspect `qualification_scope`: SQLite evidence does
  not qualify UI implementation, and browser checks do not qualify a native device.
- `evidence_contract`: identify the matching tested contract, currently `notes-store`
  or `note-editor-ui`, after checking the actual task. Fixture-bound evidence qualifies only a request with the same contract;
  evidence with no fixture (such as the measured Luna chores) needs none. Every
  consultant exception requires this match. UI implementation
  roles bind it to `note-editor-ui`; a hard-task label cannot turn database proof
  into UI proof. The dispatcher supplies the field; do not ask the user to memorize
  fixture identifiers. A declared ID alone never establishes broader task fit.

- `preferences`: validated saved schema below.
- `default_profile: {model, effort}`: explicit task Default profile; otherwise use
  its saved profile or the explicitly selected, verified current parent.
- `parent_fallback: {mode, desired, actual, accepted: true}`: the existing affirmative
  task-local decision, bound to exact profiles. A changed profile invalidates it.
- `candidates: [{model, effort, reason}]`: explicit task-fit candidates. They still
  obey the mode pool, the consequential Hardest floor, retired-model rejection, role
  pins and explicit limits (without a mode: the Balanced pool).
- `limits: {model?, effort?}`: explicit owner or host hard limits, including on exceptions.
- `role_config: {model?, effort?}`: observed native pins, never invented hints.
- `difficult_task: true`, `exception_evidence_id`, `exception_reason`: request the
  exact verified exception for a justified assignment. Naming a role is insufficient.

Model IDs are exact, including generation; GPT-6.1 Sol is not interchangeable
with GPT-6.2 Sol.

Hardest-tasks/hillclimb take the Hardest row; a different running lead never
expands a mode worker pool. A blocked hard worker may remain direct parent work,
with its limitation disclosed.

Only `status: ready`, `target: worker` can dispatch. Copy `requested` settings exactly
into supported native controls and pass
`task_requirements` in the bounded handoff. `parent-choice-required` (Default only) means
reuse or obtain the shared decision once. `blocked` means requalify within policy, keep
ordinary work with the parent, or report missing required independent evidence.
Unknown metadata stays unverified; do not simulate a parent switch with a worker.

## Preferences and migration

Schema 3 retains `policy: adaptive`, `parent_policy`, `roles`, `active_mode` and adds
`default_profile` (null unless selected/configured). The legacy `parent_policy`
string `mode-adaptive` remains a compatibility field; it does not authorize an
unbounded worker pool. Use `suggest-at-phase-boundaries` when active_mode is null.

Each role preference retains `preferred_models` and optional normalized
`effort_hint`. Inheritance aliases inherit both model and effort and cannot be
combined with an effort hint. Default rejects conflicting role preferences;
other presets reject out-of-policy preferences rather than silently ignoring them.

Read versions 1/2 without changing their files. On an authorized write, migrate
spaced role IDs, aliases and schema; preserve choices; back up exact prior bytes;
write atomically and validate readback. Refuse malformed/colliding preferences,
symlink replacements and detected concurrent changes. Setup never changes global
Codex defaults or native agent configuration.

Examples (supply the actual preference path):

```sh
python3 scripts/resolve_profile.py --set-mode economy --preferences FORGE_JSON
python3 scripts/resolve_profile.py --set-mode default --default-model gpt-6.2-sol --default-effort xhigh --preferences FORGE_JSON
python3 scripts/resolve_profile.py --validate-preferences FORGE_JSON
python3 scripts/resolve_profile.py --role-map
```

The role map marks Swarm/Arena as `assignment_role_required`, rather than showing
a blanket worker model. Their participant still resolves through the actual role.

## Evidence and fallback

`role-evidence.json` preserves 215 historical role/mode decisions and their
snapshot parent targets. The active catalogue and role map supersede those defaults. The historical record
supports candidate selection, not general intelligence or parent coordination
claims. Main-owned roles lack comparable isolated measurements.
New focused validation is separate; two successful repetitions label a profile
as qualified for that contract, but defaults no longer wait for them. Verify output quality independently from runtime model identity.

Economy reduces unnecessary context, workers and duplicated evidence. Estimate
account credits from actual usage telemetry and dated rates; report raw tokens,
API-equivalent dollars and duration separately. Never infer current quota or a
bill from a mode name. Missing required checks remain blocked, regardless of cost.

`known_quality_failures` must remain visible in the handoff. A recorded failure moves the default up one row; the
higher row may repair the defect, but that selection never marks the defect resolved.
