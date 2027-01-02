# Rogemar Agent Toolkit

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/readme/v13/hero-dark.svg">
  <img src="docs/assets/readme/v13/hero-light.svg" alt="Rogemar Agent Toolkit: one coordinated workflow, the right skills for the work, evidence before done. A central orchestrator connects planning, building, review, verification, design and merge." width="100%">
</picture>

**One coordinated workflow. The right skills for the work. Evidence before done.**

<p>
  <a href="#choose-your-assistant-and-mode"><img src="docs/assets/readme/codex.svg" alt="Codex" height="28"></a>
  <a href="#choose-your-assistant-and-mode"><img src="docs/assets/readme/cursor.svg" alt="Cursor" height="28"></a>
  <a href="#choose-your-assistant-and-mode"><img src="docs/assets/readme/claude.svg" alt="Claude" height="28"></a>
  <a href="#choose-your-assistant-and-mode"><img src="docs/assets/readme/droid.svg" alt="Factory / Droid" height="28"></a>
  <a href="docs/installation.md#native-manifests-for-other-harnesses"><img src="docs/assets/readme/devin.svg" alt="Devin" height="28"></a>
  <a href="docs/installation.md#native-manifests-for-other-harnesses"><img src="docs/assets/readme/gemini.svg" alt="Gemini CLI" height="28"></a>
  <a href="docs/installation.md#native-manifests-for-other-harnesses"><img src="docs/assets/readme/antigravity.svg" alt="Antigravity" height="28"></a>
</p>

[Get started](#get-started) · [Where to start](#where-to-start) · [Understand the workflow](#how-delivery-works) · [Read the user guide](docs/user-guide.md) · [Browse every skill](#complete-skill-inventory)

Reusable skills that help an AI coding assistant plan work, build features, check
its results and handle code reviews. Describe the outcome you want; the assistant
selects the relevant methods and tools without making you remember every skill.

The toolkit provides installation routes for Codex, Cursor, Claude, Devin,
Factory/Droid and other compatible assistants.
It starts with fourteen core skills. Optional packs add engineering, design, mobile,
data and release work. Installing a pack also copies the pinned third-party
skill repositories that pack uses, on every harness those skills support.
Your assistant still uses its own models, tools and accounts.

New here? The [user guide](docs/user-guide.md) walks through installing, your
first session and a worked example task in plain language.

> **What's new in 1.5**
>
> - **One clear way in.** A plan now ends with a ready-to-copy start prompt; keep one delivery option and paste it into any assistant.
> - **Antigravity has its own Forge** (`agy-forge`), like Claude, Codex, Cursor and Devin.
> - **It asks you better questions** (`ask-the-owner`) and keeps later work in line with what you decided (`decision-follow-through`).
> - **It can decide on your behalf**, from your own rules and real evidence ([see how](#it-can-decide-on-your-behalf)).
> - **Catch up and reframe.** `forge-ketchup` tells you where things stand; `forge-reframe` checks what you meant.
> - **More help for bigger work:** `product-design` for screens, `run-agent-lanes` for several agents at once.
> - **Tidier:** `sora` and `deliver-approved-programme` are gone, and `fsearch` is now part of `agent-map`.

## Where to start

**`integrated-workflow` is the way in.** How to use it:

1. **Plan:** ask `create-plan` for what you want, in plain words, and approve the plan.
2. **Copy** the start prompt the plan ends with.
3. **Paste** it into any assistant. `integrated-workflow` picks the Forge and the skills.

The whole start prompt is three lines:

```text
Use $integrated-workflow to implement the approved plan at <path>.
Harness: <name, or infer>
Delivery to main: [LOCAL ONLY | DIRECT COMMIT AUTHORIZED | BRANCH + PR, STOP BEFORE MERGE | BRANCH + PR + MERGE AUTHORIZED]
```

Before pasting, delete the delivery options you do not want and keep one:

- `LOCAL ONLY`: the work stays on your computer; nothing is pushed.
- `DIRECT COMMIT AUTHORIZED`: commit straight to main, where the repository allows it.
- `BRANCH + PR, STOP BEFORE MERGE`: everything up to the pull request; you give the final yes.
- `BRANCH + PR + MERGE AUTHORIZED`: fully on its own; it merges once every required check passes.

If you paste it with more than one option left, it asks you which one before it starts.

`integrated-workflow` and the Forge entries come with the **engineering pack**
(plugins include it). On a core-only install, follow the approved plan directly.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/readme/v13/how-to-use-dark.svg">
  <img src="docs/assets/readme/v13/how-to-use-light.svg" alt="How to use it, in four steps. 1: plan with create-plan and approve the plan. 2: copy the start prompt it ends with: Use $integrated-workflow to implement the approved plan at a path, then Harness, then a Delivery to main line listing every option in brackets. 3: paste it into any assistant, such as Claude, Codex, Antigravity, Devin or Cursor. 4: integrated-workflow picks the Forge and skills, checks the work, gets an independent review, and merges or stops at the delivery option you kept." width="100%">
</picture>

| Entry | Use it to | Notes |
| --- | --- | --- |
| `integrated-workflow` | Start any task, and carry out an approved plan. | Explicitly invoking it to execute approved work authorizes its [default delivery route](#everyday-use). |
| `create-plan` | Plan a substantial change before building it. | Reads the repository, settles meaningful choices and ends with the start prompt. |
| Your harness's Forge entry (`claude-forge`, `codex-forge`, `cursor-forge`, `devin-forge`, `agy-forge` or `universal-forge`) | Optional: go straight to engineering work. | `integrated-workflow` picks it for you. Use `agy-forge` in Antigravity CLI. Factory/Droid, Gemini CLI and other compatible assistants use `universal-forge`. |

`project-readiness` is not a fourth thing to remember. It runs automatically at
the start or resume of every task: a quick, read-only check that tells you what
the project needs and which skills apply. You can also invoke it directly when you
want to see the situation without starting work: `/rogemar-agent-toolkit:project-readiness`
in Claude, or `$project-readiness` in Codex. Other assistants use their own skill
picker or the skill name.

You do not need to invoke the orchestrator, the model router or any specialist
yourself. The orchestrator picks the methods; the entry skill hands them to
workers when that earns its cost.

## See the workflow

[**Explore the interactive showcase →**](https://digitalpilipinas.github.io/rogemar-agent-toolkit/)
Choose a diagram, switch themes, or step through one task. The gallery works
without JavaScript too; its controls do not start agents or change settings.

<details>
<summary><strong>Watch a short illustrated task loop</strong> — plays once</summary>

![Illustrated workflow: select or reuse methods, check prerequisites, execute, verify, record evidence, and continue. This is not a live agent recording.](docs/assets/readme/workflow-demo.gif)

An illustrated workflow demonstration, not a recording of agent execution.
[View the complete static diagram](docs/assets/readme/task-loop-dark.png) or
[use playback controls in the gallery](https://digitalpilipinas.github.io/rogemar-agent-toolkit/#task-loop).

</details>

| Ownership | Continuous task loop | Receiving environments |
| --- | --- | --- |
| [![Ownership diagram](docs/assets/readme/ownership-light.png)](https://digitalpilipinas.github.io/rogemar-agent-toolkit/#ownership) | [![Task-loop diagram](docs/assets/readme/task-loop-light.png)](https://digitalpilipinas.github.io/rogemar-agent-toolkit/#task-loop) | [![Installation diagram](docs/assets/readme/installation-light.png)](https://digitalpilipinas.github.io/rogemar-agent-toolkit/#installation) |
| One owner, selected methods. | Keep valid evidence and continue. | Install and verify in each environment. |

## Table of contents

- [Where to start](#where-to-start)
- [What it helps you do](#what-it-helps-you-do)
- [It can decide on your behalf](#it-can-decide-on-your-behalf)
- [Get started](#get-started)
- [Everyday use](#everyday-use)
- [What happens on every task](#what-happens-on-every-task)
- [Independent review](#independent-review)
- [Who does what](#who-does-what)
- [How delivery works](#how-delivery-works)
- [Bounded dynamic workflows](#bounded-dynamic-workflows)
- [Choose your assistant and mode](#choose-your-assistant-and-mode)
- [Optional readiness hooks](#optional-readiness-hooks)
- [Formal verification when the property needs it](#formal-verification-when-the-property-needs-it)
- [Design and app testing](#design-and-app-testing)
- [Local and cloud environments](#local-and-cloud-environments)
- [Update an installation](#update-an-installation)
- [Complete skill inventory](#complete-skill-inventory)
- [Credits and upstream sources](#credits-and-upstream-sources)
- [Validation and releases](#validation-and-releases)

More reading: [user guide](docs/user-guide.md) ·
[installation and recovery](docs/installation.md) ·
[everyday workflow](docs/everyday-workflow.md) ·
[compatibility](docs/compatibility.md) · [changelog](CHANGELOG.md)

## What it helps you do

| Plan | Build | Verify | Continue |
| --- | --- | --- | --- |
| Investigate the request, settle meaningful decisions and define success. | Select applicable engineering, design and domain methods. | Exercise affected behavior, record which methods ran and challenge review findings. | Carry decisions and evidence across approved tasks, sprints and PRs. |

A **skill** is a reusable set of instructions. A **pack** groups related skills.
A **harness** means the assistant environment, such as Codex, Cursor or Claude.
A plugin or MCP connection may provide live tools, but copying a skill does not
install that connection or sign in to an account.

Installation copies missing skill files from the pinned third-party repositories
for the packs you select. `--profile all` selects every compatible pack and
therefore every pinned repository that pack is allowed to copy. `--skip-external`
skips that copy for an offline install. Toolkit-managed copies are upgraded when
their pinned commit changes. Conflicting, symlinked and locally edited copies
are left in place.
Native apps, accounts and plugin registration stay separate.
See [installation and recovery](docs/installation.md#automatic-external-skill-provisioning)
and [third-party sources](#credits-and-upstream-sources).

## It can decide on your behalf

Write down your rules once (`design-principles`) and what success looks like
(`project-goals`). When a proposal comes up, `empirical-research` runs a real
check, tries to prove its own answer wrong, and then says **adopt**, **adapt**
or **reject**. It asks you only when the choice is truly yours. All three skills
are in the core. A new rule is added only after you approve it.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/readme/v13/decides-dark.svg">
  <img src="docs/assets/readme/v13/decides-light.svg" alt="Decides on your behalf. design-principles and project-goals feed empirical-research, which answers adopt, adapt, reject, or asks you once. When the rules miss a case it proposes new wording, added to the principles and goals only after you approve it." width="100%">
</picture>

### Start small, add packs

A fresh install is the fourteen-skill core. Add a pack only when the project needs it.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/readme/v13/packs-dark.svg">
  <img src="docs/assets/readme/v13/packs-light.svg" alt="The fourteen-skill core is installed by default: workflow-orchestrator, create-plan, first-time-right-delivery, bug-triage, code-review-and-quality, code-review-tests, project-readiness, ask-the-owner, decision-follow-through, forge-ketchup, forge-reframe, design-principles, project-goals and empirical-research. Optional packs add engineering, design, web, mobile, data and security, release, content and research work." width="100%">
</picture>

## Get started

You need Git, Python 3.9 or later, and an assistant that can load skills. Choose a
reviewed commit or tag from this repository and replace `REVIEWED_COMMIT` below.
Using a specific revision keeps installations repeatable. Pick **one** route per
environment; installing the same toolkit through two routes creates duplicate
skills.

| Route | Best when | Gives you |
| --- | --- | --- |
| [Native plugin](#route-1-native-plugin) | Your assistant has a plugin marketplace and you want the quickest start. | The toolkit's skills, kept current by the plugin system. |
| [Managed installer](#route-2-managed-installer) | You want packs you choose, repeatable upgrades and third-party skills in one step. | Selected skills plus pinned third-party skill files, with backups and rollback. |
| [`npx skills`](#route-3-npx-skills) | You want every skill copied quickly, with no clone or pack selection. | Skill files only. |

### Route 1: native plugin

Add the repository to your assistant's plugin marketplace. The plugin carries the
toolkit's skills; pinned third-party skills still come from the managed installer's
`--external-only` mode (below).

**Claude Code and Claude Desktop.** The plugin carries the whole skill folder,
because claude.ai's update check rejected a filtered entry. Eight adapters for other
assistants (`codex-forge`, `cursor-forge`, `cursor-forge-setup`, `devin-forge`, `agy-forge`,
`forge-setup`, `plan-model-router`, `hatch-pet`) are therefore visible but stop when
run outside their assistant. The managed installer (`--harness claude`) installs the
filtered set.

```text
/plugin marketplace add digitalpilipinas/rogemar-agent-toolkit
/plugin install rogemar-agent-toolkit@rogemar-agent-toolkit
```

Start a fresh session, then try `/rogemar-agent-toolkit:create-plan`. Marketplace
auto-update is off by default for third-party marketplaces; see
[update an installation](#update-an-installation).

**Cursor.** Add the repository URL as a marketplace in Cursor's Customize controls,
or register it with the Cursor Agent CLI:

```text
https://github.com/digitalpilipinas/rogemar-agent-toolkit
```

```bash
agent plugin marketplace add https://github.com/digitalpilipinas/rogemar-agent-toolkit
```

**Devin.** Install the plugin from its subdirectory, not the repository root:

```bash
devin plugins install "digitalpilipinas/rogemar-agent-toolkit#plugins/rogemar-agent-toolkit"
```

<details>
<summary><strong>Native plugin installation: Cursor and Devin details</strong></summary>

For **Cursor's native plugin route**, add the repository URL
`https://github.com/digitalpilipinas/rogemar-agent-toolkit` as a marketplace.
The root Cursor marketplace points to the existing nested plugin; its generated
manifest selects Cursor-compatible skills. Refresh an existing marketplace
instead of adding another copy. See [Cursor plugin setup](docs/installation.md#cursor-native-plugin-and-managed-extras)
for managed third-party extras and verification. Choose this route **or** the
complete managed installation below for toolkit skills.

For **Devin**, choose [native Git plugin + managed extras, or complete managed
installation](docs/installation.md#devin-choose-one-toolkit-owner). The native
source is the plugin subdirectory shown above.

Its generated Devin manifest exposes compatible portable skills through
`/rogemar-agent-toolkit:<skill>`. Install third-party skill files separately with
`--harness agent-skills --profile all --external-only` in each receiving
environment. For complete managed installation, use `--harness agent-skills`
without the native plugin or `--external-only`; add `--profile all` for the full
setup. Avoid installing the same toolkit through both routes.

</details>

**Codex, Factory, Gemini and Antigravity.** Build a selected archive with
`toolkit.py package --harness <name>` and register the extracted directory with
your assistant's own plugin controls. Factory and Gemini read every skill in a
plugin folder and cannot filter, so prefer a selected archive or the managed
installer for them. See [native setup for other harnesses](docs/installation.md#native-manifests-for-other-harnesses).

### Route 2: managed installer

```bash
git clone https://github.com/digitalpilipinas/rogemar-agent-toolkit.git
cd rogemar-agent-toolkit
git checkout --detach REVIEWED_COMMIT
python3 scripts/toolkit.py verify
```

For a first Codex app-development setup, the engineering and design packs include
Forge, the delivery workflow and UI/UX methods. Preview the selection, then install
that same selection into your project. Replace `/path/to/project` with its actual path.

```bash
python3 scripts/toolkit.py select --harness codex --profile core --pack engineering --pack design
python3 scripts/toolkit.py install --harness codex --profile core --pack engineering --pack design --target project --project-root /path/to/project --dry-run
python3 scripts/toolkit.py install --harness codex --profile core --pack engineering --pack design --target project --project-root /path/to/project
```

For Cursor, replace `codex` with `cursor`. For Claude, use `claude`; for Factory/Droid, use `droid`. For another
assistant, see the
[available installation targets](docs/compatibility.md#harness-adapters). Use
`--target user` instead of the project options for a personal installation.

The engineering pack copies pinned Unlazy and Ponytail skills onto every
harness, and pinned PStack skills onto Cursor. CodeRabbit skill files copy
only with the compatibility pack, including `--profile all`, because the
catalog does not record a license for that repository. Start a fresh task
afterward and verify that your assistant can discover the skills.

Want only the basics? Omit both `--pack` options to install the fourteen-skill core.
Forge and Integrated Workflow belong to the optional engineering pack, so the
full path above needs that pack (plugins include it). On an
existing installation, explicit profile/pack options replace its saved selection;
preview changes first. See [installation and recovery](docs/installation.md) for
pack choices, plugin archives, backups and rollback.

**Plugin plus managed third-party skills.** If you use a native plugin for the
toolkit's own skills, install only the pinned third-party skill files with
`--external-only` (see the Devin example above). To switch an existing full
managed installation to that arrangement, preview and then run the conversion:

```bash
python3 scripts/toolkit.py upgrade --harness agent-skills --target project --project-root /path/to/project --convert-external-only --dry-run
python3 scripts/toolkit.py upgrade --harness agent-skills --target project --project-root /path/to/project --convert-external-only
```

`--convert-external-only` backs up and removes the managed toolkit skills and keeps
the managed external ones. It refuses locally edited copies unless you pass
`--backup-conflicts`, and `rollback` restores the previous state. It needs an
existing full managed installation. See
[updating and checking each route](docs/installation.md#updating-and-checking-each-route).

### Route 3: `npx skills`

For a quick install of every toolkit skill into an assistant's skill
directories, without clone, pack selection or managed state, the
[`skills`](https://github.com/vercel-labs/skills) CLI reads this repository
directly:

```bash
npx skills@latest add digitalpilipinas/rogemar-agent-toolkit --skill '*' --agent '*'
```

Add `-g` for a user-level (global) install or `--list` to preview the skill
inventory first, and run `npx skills update` later to pick up new revisions.
This route copies skill files only: it does not select packs, write managed
installation state, generate manifests or provision external dependencies —
use the managed installation above or a native plugin route for those.

Installation does not start agents, authenticate services, install provider apps,
register monitors or spend provider credits. Tool and account prerequisites are checked for the selected task;
static instructions do not require a service login.

## Everyday use

For planning, delivery, review boundaries and recovery examples,
see [Everyday workflow](docs/everyday-workflow.md). The
[alignment specification](docs/alignment/implementation-spec.md) distinguishes
implemented helpers from pending host qualification; it is not a release claim.

Use your assistant's skill picker or mention the skill by name. These examples use
Codex's `$skill-name` notation; other assistants may present skills differently.

| What you want | Start with |
| --- | --- |
| Any task (default) | `integrated-workflow` |
| Build or fix something in Codex | `codex-forge` |
| The same coordinated approach in Cursor | `cursor-forge` |
| The same coordinated approach in Claude | `claude-forge` |
| The same coordinated approach in Devin | `devin-forge` |
| The same coordinated approach in Antigravity CLI | `agy-forge` |
| Engineering in Factory/Droid or another compatible assistant | `universal-forge` |
| Plan a substantial change before building | `create-plan` |
| See what the project needs and which skills apply | `project-readiness` (also runs automatically) |

```text
$codex-forge Fix the login failure. Reproduce it, find the cause,
implement the smallest reliable fix, and verify the affected flow.

$create-plan Plan saved searches using this project's existing patterns.
Include the behavior we need to verify before calling it complete.

Use $integrated-workflow to implement the approved plan at docs/plans/saved-searches.md.
Harness: Codex
Delivery to main: BRANCH + PR + MERGE AUTHORIZED
```

For approved implementation, invoking Integrated Workflow defaults to branch-and-PR
delivery through a safe merge after required gates pass, when you keep
`BRANCH + PR + MERGE AUTHORIZED` in the start prompt's delivery line. Keep
`BRANCH + PR, STOP BEFORE MERGE` when you want the final yes. Local-only and other explicit restrictions always take precedence;
editing or discussing the skill does not itself authorize publication.

Forge now chooses a lower-usage worker when paired tests support the task. This
includes routine coding. Consequential architecture, security and acceptance judgment
retain the parent family; hard-task escalation needs specific evidence and a reason.
When cheaper profiles fail, Forge explains the provisional parent fallback and keeps
required checks. [Routing results and limitations](plugins/rogemar-agent-toolkit/skills/plan-model-router/references/validation-v6.md)
show what was tested; token or quality savings are not guaranteed for every project.

You normally invoke one entry skill. At task start it runs `project-readiness`, which
checks the paths skills will need, shows one setup plan only when something needs your
approval, and maps which skills apply to this project. It then brings in relevant
supporting skills and requests bounded sub-agents when their work is useful. Small tasks can stay with
the main agent. You do not need to invoke the orchestrator or model router yourself.

External review separates status monitoring and feedback organization from
correctness judgment, scope decisions and fixes. The active harness router selects
available, qualified profiles for those jobs; Codex presets use qualified Luna
routes for monitoring and consolidation. Keeping a finding in the summary does not mean accepting it.
[Review handoffs](plugins/rogemar-agent-toolkit/skills/workflow-orchestrator/references/provider-routing.md#review-support-and-decision-roles)
preserve mode limits and the existing local/ready-PR review cadence.

## What happens on every task

The same loop runs whether the task is a one-line fix or a multi-sprint plan; small
tasks simply skip the heavier steps. Nothing here needs you to name a skill.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/readme/v13/task-loop-dark.svg">
  <img src="docs/assets/readme/v13/task-loop-light.svg" alt="The task loop in six steps: readiness, with one approval from you, then plan, build, method receipt, independent review and merge. The loop returns to readiness for the next slice, and one acceptance record carries valid evidence forward." width="100%">
</picture>

1. **Readiness and one approval.** `project-readiness` checks the project
   read-only. If something needs your decision, such as an ignore rule for a path
   skills write or a one-line project instruction, it shows **one** setup plan.
   Nothing is applied until you approve it, and a declined plan is not repeated
   until it changes.
2. **Plan, situation map and announcement.** A substantial change starts from
   `create-plan` or an already approved plan. The agent keeps a short map of which
   skills apply to this project and, at the start of each slice, says in one line
   which playbook and skills it will use and which are unavailable, blocked or not
   applicable, with reasons.
3. **Build with focused tests.** The slice is built as one coherent piece of
   behavior, with tests run as behavior changes rather than a full suite after every edit.
4. **Method receipt.** Before acceptance, each method the changed files call for
   is recorded as **used** (with evidence), **unavailable**, **blocked** or
   **not applicable**, and every state except *used* carries a reason. A skipped
   review is therefore visible, not silent. The check derives required methods from
   the changed paths, exempts small corrections, and a project can opt out in its
   trusted policy; `readiness.py ci` prints an optional pull-request job that runs
   the same check from the protected base branch.
5. **Independent review.** One independent full review of the exact candidate;
   see [Independent review](#independent-review). The review is recorded in the
   receipt only after it has run, and the receipt is checked at acceptance.
6. **Merge.** A safe merge once required gates pass, inside the delivery route you
   chose. The loop then continues with the next approved slice.

## Independent review

Review is provider-neutral: what matters is that someone other than the builder
reviewed the exact candidate in full.

- Every substantive slice needs **one independent, full review** of the exact
  candidate at acceptance.
- **CodeRabbit is preferred** when it is installed and signed in. It is never
  required.
- Otherwise a **fresh-context reviewer**, meaning a separate agent or session that
  did not build the slice, runs `code-review-and-quality` on the candidate. A
  project can instead use another review tool it already relies on.
- **Readiness records the project's review route**, and a project can fix it with
  `review_route` in its readiness record.
- **The method receipt records which reviewer ran**, so you can see what actually
  happened.
- **Skipping review still blocks acceptance.** A review that did not run is never
  recorded as passed, and an owner waiver stays a waiver.
- **Cloud PR reviews are optional, per project.** Where a repository has GitHub
  CodeRabbit and Codex reviews configured, a ready PR also requests them, and
  all due reviews finish before findings are consolidated. Projects that do not use
  them are not blocked.

Small, bounded, reversible corrections take a lighter path with relevant checks.
See the [review routes contract](plugins/rogemar-agent-toolkit/skills/integrated-workflow/references/coderabbit-review.md#review-routes).

## Who does what

One delivery owner carries the outcome. The orchestrator selects methods; the
active Forge adapter applies the receiving assistant's execution and model rules.
Specialists supply relevant methods, and bounded workers receive explicit assignments.
They do not create another delivery workflow.

```mermaid
flowchart TD
    accTitle: Toolkit ownership
    accDescr: Planning defines scope. Integrated Workflow owns delivery. The orchestrator selects a Forge adapter, relevant specialists and justified workers. The main owner accepts the result.
    plan["create-plan<br/>Scope and evidence"] --> delivery["Integrated Workflow<br/>Approved delivery"]
    delivery --> route["workflow-orchestrator<br/>Methods and workers"]
    route --> methods["Appropriate Forge adapter<br/>+ selected specialists"]
    methods --> work["Main agent<br/>+ justified workers"]
    work --> accept["Main owner<br/>Verification and acceptance"]
```

Selection is **agent-directed**, supported by routing metadata and validation
helpers. It is not an independent engine that guarantees every model follows the
instructions. At each task handoff, select or deliberately reuse applicable
methods, check changed prerequisites, and carry the scope and evidence into worker
briefs. Reuse valid preparation instead of auditing every tool on every task.

## How delivery works

Before planning, resuming or switching harnesses, agents discover existing task
handoffs and reconcile them with current source and instructions. Integrated
Workflow keeps indexed records for planned, active and completed tasks, including
decisions, verification, blockers and next actions. Records travel with authorized
Git commits; a local record is not available to another environment until published.
See [durable handoffs](plugins/rogemar-agent-toolkit/skills/integrated-workflow/references/durable-handoffs.md).

A **vertical slice** is one complete piece of user-facing behavior—for example,
creating, saving and reopening a saved search. It can span several sprints and
commits while staying on one branch and optional draft PR.

Planning, Forge and delivery share [context-efficiency guidance](plugins/rogemar-agent-toolkit/skills/workflow-orchestrator/references/context-efficiency.md)
for substantial outputs and handoffs. It preserves decisive evidence and current
constraints while avoiding repeated reads; token savings still require measurement.

```mermaid
flowchart TD
    accTitle: The continuous task loop
    accDescr: Select or reuse methods, check prerequisites, execute, verify and record evidence. Continue until the approved scope is complete. Bounded multi-agent work is conditional.
    task["Next approved, dependency-ready task"] --> select["Select or reuse applicable methods"]
    select --> prepare["Check changed prerequisites"]
    prepare --> execute["Execute within the task grant"]
    execute --> verify["Verify behavior and required reviews"]
    verify --> evidence["Record evidence and remaining gaps"]
    evidence --> done{"Approved scope complete?"}
    done -->|No| task
    done -->|Yes| finish["Finish at the authorized delivery boundary"]
    execute -. "When coordination earns its cost" .-> dynamic["Bounded audit / migration / repair workflow"]
    dynamic -. "Results and uncovered work" .-> verify
```

This loop applies to the main agent and assigned workers. Continue across approved
sprints without requiring another invocation, while keeping one coherent PR per
slice. Host stops, missing authority and unavailable required evidence remain real
boundaries; a skill file does not create a background runner.

<details>
<summary><strong>Full delivery and review sequence</strong></summary>

```mermaid
flowchart TD
    plan["Approved scope and delivery authority"] --> build["Build the complete slice; test as you go"]
    build -. "Visible or interactive changes" .-> ui["Existing design methods; scoped UI evidence"]
    ui -. "Same acceptance record" .-> local
    build --> local["One independent full review of the exact candidate"]
    local --> fixes["Consolidate feedback; fix validated defects"]
    fixes --> receipt["Record the method receipt"]
    receipt --> ready["Mark the PR ready for review"]
    ready --> cloud["Where the project uses them: full initial GitHub CodeRabbit and Codex reviews"]
    cloud --> both["Wait for ALL due cloud reviews to complete"]
    both --> finish["Consolidate, validate findings, fix and check"]
    finish --> due{"Required review coverage needs refresh?"}
    due -->|"Within allowance or explicit extension"| follow["Request due follow-up; wait for all reviews in that wave"]
    follow --> finish
    due -->|"Allowance exhausted"| blocked["Report review gap; do not merge"]
    due -->|"No"| handoff["Hand off, or merge only when authorized"]
    handoff -. "Verified completion; enrolled only" .-> learn["Project Learning checkpoint; optional knowledge upkeep"]
```

For substantive work, Integrated Workflow requires one independent full review of
the complete slice, plus any selected additional reviewers, before the ready-PR
handoff. The review goes through the project's [review route](plugins/rogemar-agent-toolkit/skills/integrated-workflow/references/coderabbit-review.md#review-routes):
local CodeRabbit when installed and signed in, otherwise a fresh-context
reviewer or another tool the project uses. It does not require a full external-review
cycle for every commit.

Cloud PR reviews are optional per project. Where a project uses GitHub CodeRabbit
and Codex, they provide separate full initial reviews of the ready PR, and all due
reviews must finish before findings are consolidated, validated or fixed. Each
cloud provider has an initial review plus at most one justified follow-up by
default; additional runs need an explicit owner extension. Equivalent automatic
reviews count, and commits or resumed sessions do not reset the allowance.
Exhaustion never waives required evidence or permits an unsafe merge. See the
[cloud review contract](plugins/rogemar-agent-toolkit/skills/integrated-workflow/references/coderabbit-review.md#ready-pr-coderabbit-and-codex).

Local review cadence stays unchanged. Whenever CodeRabbit or an explicitly selected
terminal code reviewer runs, it performs its full review of the agreed candidate.
These services need their own working setup; the toolkit cannot manufacture a
missing review result or assume pushes trigger reviews in every repository.

Feedback is collected and checked together. Duplicate comments share one finding;
unsupported suggestions and over-engineering can be rejected; out-of-scope work
can be deferred. Required defects get the smallest reliable fix and relevant
verification. Completion does not require implementing every recommendation or
getting a bot to produce zero comments.

Small bounded corrections take a lighter path with relevant checks; CodeRabbit and
external reviewers are optional unless the project requires them. Sensitive changes
still need appropriate evidence even when the diff is tiny.

Branching is the default. Direct commit and push to the target branch require your
explicit instruction and repository permission. Draft PRs do not start workflow
monitoring, although configured bots or CI may still run. Ready-PR monitoring is
part of active delivery; persistent follow-up needs an explicit scheduling request.

Read the [full delivery contract](plugins/rogemar-agent-toolkit/skills/integrated-workflow/SKILL.md)
for approval boundaries and review handling. The [workflow responsibilities](docs/methods-review.md)
explain how planning, coordination and acceptance fit together. Optional
[Unlazy completion checks](plugins/rogemar-agent-toolkit/skills/first-time-right-delivery/references/unlazy.md)
reuse the same acceptance record rather than starting another process.

</details>

### Bounded dynamic workflows

For suitable broad audits, independent migrations or repeated failing-check work,
use the [shared dynamic-workflow method](docs/dynamic-workflows.md). Each package
has a producer and independent reviewer; audit findings must withstand challenge.
Track confirmed, rejected, unverified and uncovered results separately. Bound
attempts and concurrency, preserve failed assignments, and stop after two
consecutive rounds without evidence-backed progress.

Small or tightly coupled tasks keep the ordinary path. The Claude-specific guide
contains native execution qualification requirements; the live Claude pilot is
**deferred**, so these instructions are not proof of runtime enforcement or gains.

## Choose your assistant and mode

Each assistant has its own Forge entry and model-selection route. Packaging also
differs: some plugin systems can list only compatible skills, others load a whole
folder.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/readme/v13/harness-support-dark.svg">
  <img src="docs/assets/readme/v13/harness-support-light.svg" alt="Seven assistants and what each receives. Antigravity uses its own agy-forge entry. Cursor and Devin native plugins list only compatible skills, the Claude plugin carries the whole folder, and Codex uses a selected marketplace archive. Factory and Gemini load the whole plugin folder and cannot filter, so use a selected archive or the managed installer." width="100%">
</picture>

| Assistant | Engineering entry | Native plugin route | Managed installer | Model selection |
| --- | --- | --- | --- | --- |
| Codex | `codex-forge` | Marketplace archive of selected skills | `--harness codex` | `forge-setup` configures preferences; `plan-model-router` qualifies worker profiles. |
| Cursor | `cursor-forge` | Marketplace lists Cursor-compatible skills | `--harness cursor` | `cursor-forge-setup` supplies native mappings. The universal router is the fallback. Shared `forge-*` skills are the method. Upstream PStack stays installed and unchanged. |
| Claude | `claude-forge` | Plugin carries every skill; the managed installer filters | `--harness claude` | `claude-forge-setup` qualifies the live Claude catalogue. |
| Devin | `devin-forge` | Git plugin from the plugin subdirectory | `--harness agent-skills` (there is no separate `devin` installer harness) | `devin-forge` carries a saved mode→`devin_mode` mapping for `devin_session_create` workers; `universal-plan-model-router` is the fallback. |
| Antigravity CLI | `agy-forge` | Extracted Antigravity plugin archive | `--harness antigravity` | `agy --model` sets the main model at launch. The role table maps helper assignments to `invoke_subagent` model names. |
| Factory/Droid and other compatible assistants | `universal-forge` | Factory loads every skill in the plugin folder and cannot filter | `--harness droid` | `universal-plan-model-router` uses the assistant's available native models and controls, with defaults when selection controls are absent. |
| Gemini CLI | `universal-forge` | Extension loads every skill in its folder and cannot filter | `--harness gemini` | Same as Universal Forge. |

Factory/Droid installs to `.factory/skills`. It uses the portable engineering
route and observed native capabilities, not Codex model IDs. When worker controls
are unavailable, suitable work may stay with the current agent; a sequential pass
does not supply required independent review. For Factory, Gemini and Antigravity,
prefer a selected archive or the managed installer over the raw source plugin, which
exposes every harness's adapters. Installation, discovery and a completed workflow
are separate checks; see [compatibility and evidence](docs/compatibility.md).

<details>
<summary><strong>Model modes, setup and execution limits</strong></summary>

Codex has five modes for choosing how to spend effort and account usage:

| Mode | Intended use |
| --- | --- |
| Default | Use your exact chosen model and reasoning for ordinary parent and worker roles. |
| Peak | Highest frontier ceiling with tested savings on routine work. |
| Balanced | Strong frontier judgment with tested savings on routine work. |
| Lean | General development within a smaller model pool; hard-task escalation needs evidence. |
| Economy | Conserve usage with Luna and minimal unnecessary coordination. |

Codex keeps `sprint` as an alias for Economy and `budget` as an alias for Lean.
Cursor, Claude and Universal Forge retain their native catalogues and mode
definitions. This Codex update does not replace them. See the [current role mappings](plugins/rogemar-agent-toolkit/skills/plan-model-router/references/role-mapping.md)
and [validation report](plugins/rogemar-agent-toolkit/skills/plan-model-router/references/validation-v6.md)
for parent targets, measured results and remaining gaps.

Forge uses the mode in your request, then the established task mode, then a saved
preference. With none available, it asks once and recommends Balanced while safe
inspection continues. It does not infer a mode from the parent model or silently
save your choice. At entry and useful dispatch, a short label shows role, model,
effort and mode; requested profiles stay distinct from runtime-verified identity.

In Codex, use `$forge-setup Use Balanced` to save a preference, or specify a mode in
the current Forge request. Codex presets use a table by difficulty level with only
GPT-6.3 Astra, GPT-6.2 Sol, GPT-6.1 Terra and GPT-6 Luna; helpers follow the table,
not the parent, and without a mode named roles use the Balanced table. Existing
explicit model choices are never silently renamed. Exact profiles are qualified
against the task, runtime, explicit limits and the mode pool. Only exact, evidence-qualified hillclimb and hardest-task exceptions can
exceed the normal model or reasoning limit, for a practical unmet requirement or
justified bounded consultation. A saved preference does
not change an already running parent or worker. Parent switching is applied only
through an available supported control; otherwise the parent choice remains manual.
Modes do not weaken required tests or review gates, and their names are not measured
price or speed guarantees.

The role ledger records the exact model generation, reasoning level, supporting
trials and remaining limits for each assignment. Swarm and Arena choose each
participant by its actual task. A short benchmark pass identifies a candidate;
separate coding, UI and source-tracing checks qualify the tested work. Explaining
QA readiness does not prove browser or device operation, and a database exercise
does not qualify UI building. Historical results remain dated evidence, not proof
that a successor model has the same strengths.

File installation and live execution are different checks. See
[compatibility and evidence](docs/compatibility.md) for tested boundaries and
harness-specific paths; support for every assistant/version is not implied.

</details>

## Optional readiness hooks

Hooks are optional and **opt-in**. They run whether or not the model chooses to open
a skill, which makes them the strongest way to keep routing in front of the
assistant. Nothing installs them without your explicit consent.

| Event | What it does |
| --- | --- |
| Session start | Runs readiness and adds its status and the situation map to the session. |
| Each prompt | Adds only the situation rows the request mentions, 600 characters at most. |
| Finish | Warns, without blocking, when changed files call for methods the receipt has not recorded. A loop guard keeps it from repeating. |

Claude Code is the first supported harness: `claude-forge-setup` prints the settings
snippet, you review it, and it is applied only after you approve. The hooks read
only the project and its Git state and never fail the session. Other harnesses
(Codex, Cursor and others) stay unqualified until their hook formats are verified
against a real session; they rely on the entry skills, the slice-start announcement
and the method receipt. Removing the three entries removes the hooks. See the
[readiness hooks reference](plugins/rogemar-agent-toolkit/skills/claude-forge-setup/references/readiness-hooks.md).

## Formal verification when the property needs it

The engineering pack includes `formal-verification-create`,
`formal-verification-maintain` and `statechart-verification`. Use them selectively
for consequential state, concurrency or retry properties: create a runnable
project check, maintain its correspondence with code, and explain model results
and counterexamples. Model-checker sensitivity, implementation replay and
implementation-level mutation checks provide different evidence. A bounded model
pass does not prove the whole application correct; external TLC and rendering
tools require their own preparation and execution evidence.

For state-heavy work the sequence is: statechart design, then
`formal-verification-create` once code exists, then `formal-verification-maintain`
on any candidate that touches covered code. TLC remains the default engine. Set
`STATECHART_ENGINE=tla-ts` to use the optional `tla-ts` engine (MIT), which needs no
Java, with a local `TLA_TS` executable or an authorized installation. Its results are
labelled unverified until a corpus comparison with TLC is recorded.

## Design and app testing

| Work | Relevant methods | What still needs a runtime |
| --- | --- | --- |
| Swift and Xcode | 12 SwiftUI, concurrency, SwiftData, Swift Testing and Xcode build skills in the `swift` pack and iOS selection. | Compatible compiler/project settings; Xcode and a reachable Mac for Apple build/device evidence. |
| Interface design | Briefs, reference design, journeys, components, accessibility, motion and visual QA. | The actual rendered interface and applicable interaction/device checks. |
| Browser and mobile E2E | TesterArmy `e2e` for suitable new journeys when the project pins it or the owner authorizes the dependency; otherwise extend existing tests and project conventions. | Browser/device engines, fixtures and actual assertion artifacts. Model-driven steps additionally need an approved provider. |
| App and backend work | Selected Expo, Argent, Convex, Supabase and other pinned methods. | The corresponding tools and service access when that task requires them. |
| Code-rendered video | `programmatic-video` in the content pack: brief, storyboard, a deterministic timeline, frame rendering, ffmpeg encoding and contact-sheet checks. It prefers an installed video plugin when one fits. | ffmpeg and a renderer in the receiving environment; asset licensing stays your decision. |

The Swift routes use AvdLee guidance for primary SwiftUI/concurrency implementation
and diagnostics, and twostraws methods for focused review when useful. SwiftData and
Swift Testing apply only to matching projects. Respect the project's deployment
target and architecture; installing a pack does not prescribe a migration.

The design pack helps with briefs, reference designs, user journeys, reusable
components, frontend implementation, accessibility, interaction polish and visual
QA. The assistant selects the methods relevant to the affected screen or flow.
A small layout fix should not activate every design skill.
When `integrated-workflow` runs a visible change, it also opens, reads in full and
completes each matching craft check: real-world data, content that jumps, phone
web behavior, gestures, and several movements together.
Selected MIT-licensed Appllama methods extend the existing reference, navigation,
interaction and motion skills. They require no Appllama subscription or MCP;
existing project evidence and legitimately accessible references are sufficient.

Use `opendesign` when you need the actual OpenDesign application's import, create,
export, share, deploy, refine or extend workflows. Ordinary interface work can use
the design pack directly. The optional `opendesign-library` provides pinned
resources separately from the app. See [OpenDesign setup](docs/installation.md#opendesign)
and [design integration](docs/design-integration.md).

Mobile and browser checks need working tools. Argent, Expo, simulators, emulators,
physical devices and browser drivers are separate dependencies. A passing source
test is not proof that the interface worked on a device. Missing required runtime
evidence stays visible as blocked or deferred.

### Supporting methods without another owner

Use architecture and Codebase Design when module/interface reasoning is needed.
Use applicable Unlazy and Ponytail methods for completion and scope discipline.
PStack supplies upstream Cursor methods; the Forge adapters preserve their own
routing rules. Verification maintenance responds to changed behavior, broken
recipes or dependency changes, rather than a full audit on every task.

Project Learning captures candidates only in an enrolled project. Captured lessons
are not automatically approved or promoted into shared policy. These methods all
feed the existing plan and evidence record.

## Local and cloud environments

Install in the environment that will run the agent. Publishing a toolkit revision
or updating this Mac does not establish that an existing cloud worker received it.
Keep the existing project and environment; run the managed installer there or append
it to the environment's existing setup process.

```mermaid
flowchart TD
    accTitle: Install and verify in each receiving environment
    accDescr: A reviewed repository revision is installed locally or inside a cloud environment. Each installation needs file verification, agent discovery and applicable runtime evidence.
    source["Reviewed revision<br/>+ catalog pins"] --> local["This machine<br/>Install / upgrade"]
    source --> cloud["Cloud environment<br/>Install / upgrade"]
    local --> files["Verify files, hashes<br/>and resources"]
    cloud --> files
    files --> discovery["Verify agent discovery"]
    discovery --> runtime["Check needed tools<br/>and service access"]
    runtime --> proof["Run the actual task<br/>and retain evidence"]
```

The same file-verification step applies independently to each installation.
Discovery and runtime checks happen in the corresponding receiving environment.
A local sync indicator, successful repository push or file count cannot substitute
for that evidence. An unreachable environment stays unverified.

For an existing Cursor cloud environment, run the following **inside that
environment**, from its reviewed toolkit checkout. `upgrade` retains the saved pack
selection. On a first installation, use the install commands above with `cursor`
and the intended packs instead.

```bash
python3 scripts/toolkit.py upgrade --harness cursor --target user --dry-run
python3 scripts/toolkit.py upgrade --harness cursor --target user
python3 scripts/toolkit.py doctor --harness cursor --target user --method integrated-workflow --json
```

The doctor example assumes the engineering pack is selected. It verifies files
and resources, not active-session discovery or a completed workflow. Do not add
authentication checks for static skills or replace an environment's unrelated setup.

## Update an installation

First review and check out the toolkit revision you want. Then preview the update:

```bash
python3 scripts/toolkit.py upgrade --harness codex --target user --dry-run
python3 scripts/toolkit.py upgrade --harness codex --target user
```

With no new profile or pack arguments, an upgrade keeps your saved selection.
The installer stops on conflicting local edits instead of overwriting them silently.
See [recovery and duplicate copies](docs/installation.md#updates-and-recovery)
before adopting or replacing existing files. Keep one managed installation per
shared root; avoid loading the same skills from both a plugin and personal copies.

Native plugins update through their own system, not the installer. In Claude Code,
marketplace auto-update is off by default for third-party marketplaces: enable it in
`/plugin` → Marketplaces or update the installed plugin explicitly, then reload
plugins or start a new session. Refreshing a marketplace list alone does not update
an installed plugin. See [updating an installed toolkit](docs/installation.md#updating-an-installed-toolkit)
for each route, and the [user guide](docs/user-guide.md#troubleshooting) for common problems.

## Complete skill inventory

Expand this reference when you need the full list of skills, pack membership,
dependencies, sources and license notes. It describes the repository's contents,
not a promise that every listed service is installed or active. Generated counts
cover different kinds of records and should not be added into one skill total.

<details>
<summary><strong>Complete skill inventory</strong>: all skills, packs, dependencies and runtime records</summary>

<!-- BEGIN GENERATED SKILL INVENTORY -->
<!-- This section is generated by scripts/inventory_readme.py; edit the catalog or SKILL.md instead. -->
Catalog coverage: **140 canonical skills**, **21 packs**, **18 dependency records**, **22 external groups**, **6 runtime records**, and **24 plugin package records**. These counts describe different units and must not be added as a unique skill total.

### Pack membership

Direct members are listed in full; the installer also resolves required skill dependencies and filters native targets. A skill can belong to several packs. Missing catalog-pinned external skill files are installed automatically for selected packs; runtime/plugin activation remains separate.

| Pack | Purpose | Canonical skill members | External dependencies |
| --- | --- | --- | --- |
| `android` | Android build and QA dependencies; local or remotely reachable device runtime required. | `mobile-release-manager` | [argent](#dependency-argent)<br>[android-toolchain](#dependency-android-toolchain) |
| `argent` | The complete pinned Argent skill family; live operations use its supported runtime. | None; dependency-only pack | [argent](#dependency-argent) |
| `codex` | Codex-specific model routing and capability maintenance. | `codex-capability-maintainer`<br>`plan-model-router`<br>`hatch-pet` | None |
| `compatibility` | Legacy entry points and optional project/connector helpers; not default routing owners. | `dream-team`<br>`project-learning`<br>`figma`<br>`linear` | [coderabbit](#dependency-coderabbit) |
| `content` | Writing, documents, media and publishing preparation. | `article-creator-2`<br>`meeting-notes-task-extractor`<br>`pdf`<br>`programmatic-video`<br>`seo-content-strategy`<br>`social-content-factory`<br>`speech`<br>`transcribe` | None |
| `core` | Fourteen shared owners for readiness, planning, execution discipline, diagnosis, review, owner questions, decision follow-through, status catch-ups, plain-language reframing, project principles, success measures and should-we research. | `workflow-orchestrator`<br>`create-plan`<br>`first-time-right-delivery`<br>`bug-triage`<br>`code-review-and-quality`<br>`code-review-tests`<br>`project-readiness`<br>`ask-the-owner`<br>`decision-follow-through`<br>`forge-ketchup`<br>`forge-reframe`<br>`design-principles`<br>`project-goals`<br>`empirical-research` | None |
| `data` | Database and data-analysis helpers. | `supabase`<br>`supabase-guardian`<br>`csv-analytics-reporter` | [supabase](#dependency-supabase)<br>[convex](#dependency-convex) |
| `design` | Design brief, reference fidelity, UI/UX, frontend implementation, Taste, polish, motion and visual verification. | `design-brief`<br>`reference-design-contract`<br>`frontend-design`<br>`ux-flow-architect`<br>`design-system-steward`<br>`interaction-polish`<br>`motion-animation-engineer`<br>`accessibility-auditor`<br>`visual-qa`<br>`vector-asset-pipeline`<br>`product-design` | [diagram-design](#dependency-diagram-design) |
| `engineering` | 23 engineering playbooks, approved delivery, testing and performance, with Codex, Cursor, Claude, Devin, Antigravity and Universal Forge routes. | <details><summary>69 members</summary><code>agent-map</code><br><code>agy-forge</code><br><code>claude-forge</code><br><code>claude-forge-setup</code><br><code>codex-forge</code><br><code>cursor-forge</code><br><code>cursor-forge-setup</code><br><code>devin-forge</code><br><code>engineering-playbooks</code><br><code>forge-architect</code><br><code>forge-arena</code><br><code>forge-automate-me</code><br><code>forge-blast-radius</code><br><code>forge-bro</code><br><code>forge-create-verification-skill</code><br><code>forge-figure-it-out</code><br><code>forge-how</code><br><code>forge-interrogate</code><br><code>forge-ketchup</code><br><code>forge-maintain-verification-skill</code><br><code>forge-make-bot-ui</code><br><code>forge-no-comments</code><br><code>forge-principle-attack-the-premise</code><br><code>forge-principle-boundary-discipline</code><br><code>forge-principle-build-the-lever</code><br><code>forge-principle-encode-lessons-in-structure</code><br><code>forge-principle-exhaust-the-design-space</code><br><code>forge-principle-experience-first</code><br><code>forge-principle-fix-root-causes</code><br><code>forge-principle-foundational-thinking</code><br><code>forge-principle-guard-the-context-window</code><br><code>forge-principle-laziness-protocol</code><br><code>forge-principle-make-operations-idempotent</code><br><code>forge-principle-migrate-callers-then-delete-legacy-apis</code><br><code>forge-principle-minimize-reader-load</code><br><code>forge-principle-model-the-domain</code><br><code>forge-principle-never-block-on-the-human</code><br><code>forge-principle-outcome-oriented-execution</code><br><code>forge-principle-prove-it-works</code><br><code>forge-principle-redesign-from-first-principles</code><br><code>forge-principle-separate-before-serializing-shared-state</code><br><code>forge-principle-sequence-verifiable-units</code><br><code>forge-principle-subtract-before-you-add</code><br><code>forge-principle-test-behavior-not-implementation</code><br><code>forge-principle-type-system-discipline</code><br><code>forge-recall</code><br><code>forge-reflect</code><br><code>forge-reframe</code><br><code>forge-setup</code><br><code>forge-show-me-your-work</code><br><code>forge-swarm</code><br><code>forge-tdd</code><br><code>forge-teach</code><br><code>forge-technical-writing</code><br><code>forge-typescript-best-practices</code><br><code>forge-unslop</code><br><code>forge-why</code><br><code>integrated-workflow</code><br><code>project-learning</code><br><code>performance-profiler</code><br><code>test-architecture-engineer</code><br><code>universal-forge</code><br><code>universal-plan-model-router</code><br><code>codebase-design</code><br><code>codex-capability-maintainer</code><br><code>formal-verification-create</code><br><code>formal-verification-maintain</code><br><code>statechart-verification</code><br><code>run-agent-lanes</code></details> | [pstack](#dependency-pstack)<br>[unlazy](#dependency-unlazy)<br>[ponytail](#dependency-ponytail)<br>[formal-verification-toolchain](#dependency-formal-verification-toolchain) |
| `expo` | Expo skills including routing, builds, deployment, native UI and upgrades. | None; dependency-only pack | [expo](#dependency-expo) |
| `external-agents` | Explicitly authorized external provider coordination. | `agent-collaboration-terminal` | [external-providers](#dependency-external-providers) |
| `ios` | iOS build and QA dependencies; macOS/Xcode are required for local simulators. | `mobile-release-manager`<br>`swiftui-pro`<br>`swift-concurrency-pro`<br>`swiftdata-pro`<br>`swift-testing-pro`<br>`swiftui-expert-skill`<br>`swift-concurrency`<br>`spm-build-analysis`<br>`xcode-build-benchmark`<br>`xcode-build-fixer`<br>`xcode-build-orchestrator`<br>`xcode-compilation-analyzer`<br>`xcode-project-analyzer` | [argent](#dependency-argent)<br>[ios-toolchain](#dependency-ios-toolchain) |
| `mobile` | Cross-platform lifecycle and data compatibility; choose runtime packs for actual device evidence. | `mobile-release-manager`<br>`offline-sync-auditor`<br>`activity-schema-guardian`<br>`e2e` | [argent](#dependency-argent) |
| `opendesign` | Full native OpenDesign workflow adapter with app and lane dependencies. | `opendesign`<br>`design-brief`<br>`reference-design-contract`<br>`frontend-design` | [opendesign-runtime](#dependency-opendesign-runtime) |
| `opendesign-library` | Optional pinned templates, style systems and craft references; imported as resources, not hundreds of global triggers. | None; dependency-only pack | [opendesign-library](#dependency-opendesign-library) |
| `release` | Release planning and host-specific deployment adapters. | `deploy-checklist`<br>`gh-address-comments`<br>`gh-fix-ci`<br>`cloudflare-deploy`<br>`netlify-deploy`<br>`vercel-deploy` | [hosting-clis](#dependency-hosting-clis) |
| `research` | Source-grounded research and knowledge synthesis. | `research-synthesizer`<br>`knowledge-base-answering` | None |
| `security` | Portable security and privacy review, with optional separate Codex Security provider. | `security-best-practices`<br>`privacy-safety-review` | [codex-security](#dependency-codex-security) |
| `shadcn` | Optional shadcn web component adapter; preserves local primitives, tokens and customizations. No automatic CLI installation. | `shadcn` | None |
| `swift` | 12 portable Swift and Xcode specialist skills; runtime builds require a compatible toolchain. | `swiftui-pro`<br>`swift-concurrency-pro`<br>`swiftdata-pro`<br>`swift-testing-pro`<br>`swiftui-expert-skill`<br>`swift-concurrency`<br>`spm-build-analysis`<br>`xcode-build-benchmark`<br>`xcode-build-fixer`<br>`xcode-build-orchestrator`<br>`xcode-compilation-analyzer`<br>`xcode-project-analyzer` | [ios-toolchain](#dependency-ios-toolchain) |
| `web` | Browser verification and web implementation helpers. | `playwright`<br>`screenshot`<br>`develop-web-game`<br>`accessibility-auditor`<br>`visual-qa`<br>`e2e` | [browser-control](#dependency-browser-control) |

### Canonical skills (140)

| Skill | Purpose | Targets | Declared author / provenance | Source and upstream | License / redistribution |
| --- | --- | --- | --- | --- | --- |
| [`accessibility-auditor`](plugins/rogemar-agent-toolkit/skills/accessibility-auditor/SKILL.md) | Use for accessibility reviews or implementation involving semantic structure, keyboard and focus behavior, screen readers, ARIA, live announcements, contrast, touch targets, Dynamic Type, reduced motion, forms, errors, and automated plus manual a11y evidence. | portable | Source author not declared; snapshot maintained by Rogemar | [SKILL.md](plugins/rogemar-agent-toolkit/skills/accessibility-auditor/SKILL.md) | Not declared in snapshot; review before redistribution |
| [`activity-schema-guardian`](plugins/rogemar-agent-toolkit/skills/activity-schema-guardian/SKILL.md) | Use for activity, event, telemetry, logging, or domain schema work involving canonical IDs, category discriminators, sport/activity-specific fields, fixtures, aliases, backward compatibility, JSONB or flexible payload validation, database migrations, and derived insight metrics. | portable | Source author not declared; snapshot maintained by Rogemar | [SKILL.md](plugins/rogemar-agent-toolkit/skills/activity-schema-guardian/SKILL.md) | Not declared in snapshot; review before redistribution |
| [`agent-collaboration-terminal`](plugins/rogemar-agent-toolkit/skills/agent-collaboration-terminal/SKILL.md) | Coordinate native Grok, Antigravity/Gemini, Cursor Agent, Junie, Droid (Factory), and Codex CLI sessions from a terminal-capable harness for bounded external-agent work, with frozen scope, provider artifacts, and independent supervisor validation. | portable | Source author not declared; snapshot maintained by Rogemar | [SKILL.md](plugins/rogemar-agent-toolkit/skills/agent-collaboration-terminal/SKILL.md) | Not declared in snapshot; review before redistribution |
| [`agent-map`](plugins/rogemar-agent-toolkit/skills/agent-map/SKILL.md) | Use a local, on-demand repository map to reduce exploratory file reads and token use during unfamiliar-code, architecture, multi-file refactor, branch, and commit tasks. Build incremental metadata-only indexes, locate likely files/symbols/callers, check freshness, and fall back to direct search when the map is stale or incomplete. Also covers using an already installed noahdunnagan/fsearch CLI on macOS for fuzzy file discovery and indexed content search within a chosen folder, keeping rg and direct reads for exhaustive checks and current-source verification. Do not use for known-file edits or simple one-file tasks. | portable | Source author not declared; snapshot maintained by Rogemar | [SKILL.md](plugins/rogemar-agent-toolkit/skills/agent-map/SKILL.md) | Not declared in snapshot; review before redistribution |
| [`agy-forge`](plugins/rogemar-agent-toolkit/skills/agy-forge/SKILL.md) | Use Antigravity Forge in the agy CLI for implementation, diagnosis, refactoring, review or verification with shared Forge methods and native Gemini helpers. | antigravity | Rogemar (Antigravity adapter); Lauren Tan (upstream PStack methods) | [SKILL.md](plugins/rogemar-agent-toolkit/skills/agy-forge/SKILL.md); [upstream](https://github.com/cursor/plugins/tree/e43c7ee26e0038c6c1fa8380dd34ce86ff94cb2a/pstack) | Evidence: `LICENSE.txt`, `LICENSE.adapter.txt`; Repository license for adapter additions; MIT for upstream PStack methods |
| [`article-creator-2`](plugins/rogemar-agent-toolkit/skills/article-creator-2/SKILL.md) | For publishing work only. Create a standalone SEO brief or outline, research keywords, themes and search intent, compare competitor headings, suggest internal links or plan an article. Also use for researched long-form articles, blog posts, documentation and landing pages, including HTML or Markdown drafts, visual direction, generated images and optional PDF or other exports. | portable | Source author not declared; snapshot maintained by Rogemar | [SKILL.md](plugins/rogemar-agent-toolkit/skills/article-creator-2/SKILL.md) | Not declared in snapshot; review before redistribution |
| [`ask-the-owner`](plugins/rogemar-agent-toolkit/skills/ask-the-owner/SKILL.md) | Use before asking the owner or decider a question, before recommending an option, and before telling them something is done, broken or already decided. Especially when they are not a programmer, and for any approval of a risky change, even a "quick" one. Not for read-only status catch-ups (forge-ketchup) or facts you can verify yourself. | portable | Rogemar | [SKILL.md](plugins/rogemar-agent-toolkit/skills/ask-the-owner/SKILL.md) | Not declared in snapshot; review before redistribution |
| [`bug-triage`](plugins/rogemar-agent-toolkit/skills/bug-triage/SKILL.md) | Use when investigating errors (including compile errors), logs, failed tests, crashes, CI failures, production incidents, bug reports, correlated incoming reports, or confusing runtime behavior that needs hypotheses, reproduction steps, and prioritized fixes. | portable | Source author not declared; snapshot maintained by Rogemar | [SKILL.md](plugins/rogemar-agent-toolkit/skills/bug-triage/SKILL.md) | Not declared in snapshot; review before redistribution |
| [`claude-forge`](plugins/rogemar-agent-toolkit/skills/claude-forge/SKILL.md) | Run Forge engineering methods on Claude with Claude's own models, subagents, and tools. Use for Claude Forge, substantive implementation, diagnosis, refactoring, review, or verification. Preserve Cursor poteto-mode and Codex Forge as separate entries. | claude | Rogemar (Claude adapter); Lauren Tan (upstream PStack methods) | [SKILL.md](plugins/rogemar-agent-toolkit/skills/claude-forge/SKILL.md); [upstream](https://github.com/cursor/plugins/tree/e43c7ee26e0038c6c1fa8380dd34ce86ff94cb2a/pstack) | Evidence: `LICENSE.txt`; review terms before redistribution |
| [`claude-forge-setup`](plugins/rogemar-agent-toolkit/skills/claude-forge-setup/SKILL.md) | Configure and resolve Claude Forge modes, native model profiles, and role assignments. Use for Claude setup, mode changes, mapping inspection, and automatically before Claude Forge worker dispatch. Universal routing is fallback only. | claude | Rogemar (Claude adapter); Lauren Tan (upstream PStack methods) | [SKILL.md](plugins/rogemar-agent-toolkit/skills/claude-forge-setup/SKILL.md); [upstream](https://github.com/cursor/plugins/tree/e43c7ee26e0038c6c1fa8380dd34ce86ff94cb2a/pstack) | Evidence: `LICENSE.txt`; review terms before redistribution |
| [`cloudflare-deploy`](plugins/rogemar-agent-toolkit/skills/cloudflare-deploy/SKILL.md) | Deploy applications and infrastructure to Cloudflare using Workers, Pages, and related platform services. Use when the user asks to deploy, host, publish, or set up a project on Cloudflare. | portable | Source author not declared; snapshot maintained by Rogemar | [SKILL.md](plugins/rogemar-agent-toolkit/skills/cloudflare-deploy/SKILL.md) | Evidence: `LICENSE.txt`; review terms before redistribution |
| [`code-review-and-quality`](plugins/rogemar-agent-toolkit/skills/code-review-and-quality/SKILL.md) | Review a code change across correctness, readability, architecture, security, and performance. Use for an independent review, quality assessment, or reconciliation of reviewer findings; own one evidence-based verdict while native reviewers and CodeRabbit remain optional provider routes. | portable | Source author not declared; snapshot maintained by Rogemar | [SKILL.md](plugins/rogemar-agent-toolkit/skills/code-review-and-quality/SKILL.md) | Not declared in snapshot; review before redistribution |
| [`code-review-tests`](plugins/rogemar-agent-toolkit/skills/code-review-tests/SKILL.md) | Check a change's test evidence, regression coverage, mutation sensitivity, and relevant counterexamples, including optional bounded verification of consequential state or concurrency invariants. Use as the testing lens within one code review or for a focused verification review; contribute findings without starting a duplicate quality review. | portable | Source author not declared; snapshot maintained by Rogemar | [SKILL.md](plugins/rogemar-agent-toolkit/skills/code-review-tests/SKILL.md) | Not declared in snapshot; review before redistribution |
| [`codebase-design`](plugins/rogemar-agent-toolkit/skills/codebase-design/SKILL.md) | Codebase Design moved to forge-architect. Use this name only when explicitly requested. | portable | Source author not declared; snapshot maintained by Rogemar | [SKILL.md](plugins/rogemar-agent-toolkit/skills/codebase-design/SKILL.md); [upstream](https://github.com/mattpocock/skills) | Evidence: `upstream-notices/LICENSE`; review terms before redistribution |
| [`codex-capability-maintainer`](plugins/rogemar-agent-toolkit/skills/codex-capability-maintainer/SKILL.md) | Agent capability maintenance for any coding agent. Use when auditing, adding, updating, or troubleshooting skills, MCP servers, plugins, connectors, automations, hooks, AGENTS.md, global config, or secret-safe local agent capabilities. | portable | Source author not declared; snapshot maintained by Rogemar | [SKILL.md](plugins/rogemar-agent-toolkit/skills/codex-capability-maintainer/SKILL.md) | Not declared in snapshot; review before redistribution |
| [`codex-forge`](plugins/rogemar-agent-toolkit/skills/codex-forge/SKILL.md) | Execute rigorous coding tasks with the full Forge engineering skill and playbook family. Use for Codex Forge, substantive implementation, diagnosis, refactoring, review, verification, or approved programme execution. Integrates with workflow-orchestrator and task-based Codex model routing. | codex | Lauren Tan; Codex adaptation by Rogemar | [SKILL.md](plugins/rogemar-agent-toolkit/skills/codex-forge/SKILL.md); [upstream](https://github.com/cursor/plugins/tree/e43c7ee26e0038c6c1fa8380dd34ce86ff94cb2a/pstack) | Evidence: `LICENSE.txt`; review terms before redistribution |
| [`create-plan`](plugins/rogemar-agent-toolkit/skills/create-plan/SKILL.md) | Plan a software change from repository evidence, clear scope, practical increments, and observable acceptance. Use for an explicit planning request or when non-trivial work needs sequencing; keep routine changes brief and leave model selection to the active harness. | portable | Source author not declared; snapshot maintained by Rogemar | [SKILL.md](plugins/rogemar-agent-toolkit/skills/create-plan/SKILL.md) | Evidence: `LICENSE.txt`; review terms before redistribution |
| [`csv-analytics-reporter`](plugins/rogemar-agent-toolkit/skills/csv-analytics-reporter/SKILL.md) | For tables and exports. Analyze CSV, TSV, spreadsheet exports, product analytics, finance tables, survey responses, event logs or other tabular data. Use for cleaning, aggregation, charts, anomaly checks or plain-language findings. | portable | Source author not declared; snapshot maintained by Rogemar | [SKILL.md](plugins/rogemar-agent-toolkit/skills/csv-analytics-reporter/SKILL.md) | Not declared in snapshot; review before redistribution |
| [`cursor-forge`](plugins/rogemar-agent-toolkit/skills/cursor-forge/SKILL.md) | Adapt native Cursor PStack methods to the shared Forge roles, modes and delivery workflow. Use in Cursor for Forge-style engineering with native models and tools; preserve upstream poteto-mode unchanged. | cursor | Rogemar (Cursor adapter); Lauren Tan (upstream PStack methods) | [SKILL.md](plugins/rogemar-agent-toolkit/skills/cursor-forge/SKILL.md); [upstream](https://github.com/cursor/plugins/tree/e43c7ee26e0038c6c1fa8380dd34ce86ff94cb2a/pstack) | Evidence: `LICENSE.txt`; review terms before redistribution |
| [`cursor-forge-setup`](plugins/rogemar-agent-toolkit/skills/cursor-forge-setup/SKILL.md) | Configure and resolve Cursor Forge modes, native model profiles, role assignments and supporting skills. Use for Cursor setup, mode changes, mapping inspection, and automatically before Cursor Forge worker dispatch; universal routing is fallback only. | cursor | Rogemar (Cursor adapter); Lauren Tan (upstream PStack methods) | [SKILL.md](plugins/rogemar-agent-toolkit/skills/cursor-forge-setup/SKILL.md); [upstream](https://github.com/cursor/plugins/tree/e43c7ee26e0038c6c1fa8380dd34ce86ff94cb2a/pstack) | Evidence: `LICENSE.txt`; review terms before redistribution |
| [`decision-follow-through`](plugins/rogemar-agent-toolkit/skills/decision-follow-through/SKILL.md) | Use when a decision changes, rejects or replaces something, before building or ordering work from an older plan or design, and before joining branches or closing a phase. Stops rejected things living on, recorded decisions that never get built, and finished work left behind. Not for a small fix with no replaced behaviour on one branch. | portable | Rogemar | [SKILL.md](plugins/rogemar-agent-toolkit/skills/decision-follow-through/SKILL.md) | Not declared in snapshot; review before redistribution |
| [`deploy-checklist`](plugins/rogemar-agent-toolkit/skills/deploy-checklist/SKILL.md) | Use when preparing releases, deploys, preview builds, production pushes, branch summaries, release notes, rollback plans, QA checklists, or risk reviews before shipping a web, mobile, backend, or Supabase change. Use mobile-release-manager for mobile builds, signing, and store checks. | portable | Source author not declared; snapshot maintained by Rogemar | [SKILL.md](plugins/rogemar-agent-toolkit/skills/deploy-checklist/SKILL.md) | Not declared in snapshot; review before redistribution |
| [`design-brief`](plugins/rogemar-agent-toolkit/skills/design-brief/SKILL.md) | Turn natural-language or structured design input into a concise buildable brief with audience, visual dimensions, constraints and acceptance evidence. Use before design work when the desired direction is ambiguous; do not restart an already settled product brief. | portable | Rogemar; upstream notices preserved | [SKILL.md](plugins/rogemar-agent-toolkit/skills/design-brief/SKILL.md); [upstream](https://github.com/digitalpilipinas/open-design) | Evidence: `LICENSE.txt`; review terms before redistribution |
| [`design-principles`](plugins/rogemar-agent-toolkit/skills/design-principles/SKILL.md) | Use to set or change project principles, the durable hard constraints and preferences that later decisions rest on. Starts when a project has none and work needs a decision, when the owner states a durable preference (always, never, we prefer), or when the same decision comes up twice. Not for generic engineering advice (forge-principle skills), success measures (project-goals) or a one-off choice. | portable | Rogemar | [SKILL.md](plugins/rogemar-agent-toolkit/skills/design-principles/SKILL.md) | Not declared in snapshot; review before redistribution |
| [`design-system-steward`](plugins/rogemar-agent-toolkit/skills/design-system-steward/SKILL.md) | Use for design-system work involving themes, tokens, components, typography, spacing, icons, dark and light modes, accessibility, reusable UI primitives, visual consistency, and aligning new screens with an existing product language across web or mobile apps. | portable | Source author not declared; snapshot maintained by Rogemar | [SKILL.md](plugins/rogemar-agent-toolkit/skills/design-system-steward/SKILL.md) | Not declared in snapshot; review before redistribution |
| [`develop-web-game`](plugins/rogemar-agent-toolkit/skills/develop-web-game/SKILL.md) | Use when an agent is building or iterating on a web game (HTML/JS) and needs a reliable development + testing loop: implement small changes, run a Playwright-based test script with short input bursts and intentional pauses, inspect screenshots/text, and review console errors with render_game_to_text. | portable | Source author not declared; snapshot maintained by Rogemar | [SKILL.md](plugins/rogemar-agent-toolkit/skills/develop-web-game/SKILL.md) | Evidence: `LICENSE.txt`; review terms before redistribution |
| [`devin-forge`](plugins/rogemar-agent-toolkit/skills/devin-forge/SKILL.md) | Run shared Forge engineering methods natively in Devin using Devin's own agent modes, child sessions, and tools. Use for Devin Forge, substantive implementation, diagnosis, refactoring, review, or verification in Devin. codex-forge, cursor-forge, claude-forge and universal-forge are separate entries. | agent-skills | Rogemar (Devin adapter); Lauren Tan (upstream PStack methods) | [SKILL.md](plugins/rogemar-agent-toolkit/skills/devin-forge/SKILL.md); [upstream](https://github.com/cursor/plugins/tree/e43c7ee26e0038c6c1fa8380dd34ce86ff94cb2a/pstack) | Evidence: `LICENSE.txt`, `LICENSE.adapter.txt`; Repository license for adapter additions; MIT for upstream PStack methods |
| [`dream-team`](plugins/rogemar-agent-toolkit/skills/dream-team/SKILL.md) | Use for Rogemar's optional persona-based routing and explanation layer across coding projects. Trigger when the user asks for Dream Team help, names a Dream Team persona or squad, requests plain-language translation, or wants coordinated planning, design, implementation, review, or release guidance. | portable | Source author not declared; snapshot maintained by Rogemar | [SKILL.md](plugins/rogemar-agent-toolkit/skills/dream-team/SKILL.md) | Not declared in snapshot; review before redistribution |
| [`e2e`](plugins/rogemar-agent-toolkit/skills/e2e/SKILL.md) | Requires Node.js 22.12+ and the npm e2e package (TesterArmy). End-to-end journeys for supported browser, iOS, and Android projects, with deterministic assertions and actual run evidence. Skip for native repos without Node.js and this package. | portable | Source author not declared; snapshot maintained by Rogemar | [SKILL.md](plugins/rogemar-agent-toolkit/skills/e2e/SKILL.md) | Evidence: `upstream-notices/LICENSE`; review terms before redistribution |
| [`empirical-research`](plugins/rogemar-agent-toolkit/skills/empirical-research/SKILL.md) | Use when asked should we build, adopt or change something, such as a new feature ask, an architecture choice or a dependency or tool adoption. Tests it against the project's principles and goals with the cheapest observable check, then says adopt, adapt, reject or ask the owner. Not for trivial edits, one-lookup questions, gathering cited sources (research-synthesizer), comparing competing designs (forge-arena) or planning settled work (create-plan). | portable | Dan McAteer; adapted by Rogemar | [SKILL.md](plugins/rogemar-agent-toolkit/skills/empirical-research/SKILL.md); [upstream](https://github.com/DannyMac180/skills) | Evidence: `upstream-notices/LICENSE`; review terms before redistribution |
| [`engineering-playbooks`](plugins/rogemar-agent-toolkit/skills/engineering-playbooks/SKILL.md) | Apply a reusable engineering playbook for features, bug fixes, investigation, refactoring, performance, experiments, phased delivery, PR stacks, session recovery, or bounded review of completed outcomes across agent harnesses. Select one matching method; keep model and tool routing with the active harness. | portable | Rogemar; upstream notices preserved | [SKILL.md](plugins/rogemar-agent-toolkit/skills/engineering-playbooks/SKILL.md); [upstream](https://github.com/cursor/plugins/tree/e43c7ee26e0038c6c1fa8380dd34ce86ff94cb2a/pstack) | Evidence: `LICENSE.txt`; review terms before redistribution |
| [`figma`](plugins/rogemar-agent-toolkit/skills/figma/SKILL.md) | Prefer the vendor Figma plugin when surfaced. Otherwise use the Figma MCP server to fetch design context, screenshots, variables, and assets from Figma, and to translate Figma nodes into production code. Trigger when a task involves Figma URLs, node IDs, design-to-code implementation, or Figma MCP setup and troubleshooting. | portable | Source author not declared; snapshot maintained by Rogemar | [SKILL.md](plugins/rogemar-agent-toolkit/skills/figma/SKILL.md) | Evidence: `LICENSE.txt`; review terms before redistribution |
| [`first-time-right-delivery`](plugins/rogemar-agent-toolkit/skills/first-time-right-delivery/SKILL.md) | Keep requirements, implementation, and acceptance evidence aligned during a non-trivial software change. Use when missed behavior, compatibility, or premature readiness claims are a material risk; supplement the current plan and review without creating another workflow. | portable | Source author not declared; snapshot maintained by Rogemar | [SKILL.md](plugins/rogemar-agent-toolkit/skills/first-time-right-delivery/SKILL.md) | Not declared in snapshot; review before redistribution |
| [`forge-architect`](plugins/rogemar-agent-toolkit/skills/forge-architect/SKILL.md) | Sketch types, signatures, and deep module boundaries before code, then stay in the loop while implementation fills in. Use for $forge-architect, 'architect this', 'design this', designing or deepening a module's interface and seams, or non-trivial work where jumping to code would lock in the wrong shape. | portable | Lauren Tan; Forge adaptation by Rogemar | [SKILL.md](plugins/rogemar-agent-toolkit/skills/forge-architect/SKILL.md); [upstream](https://github.com/cursor/plugins/tree/e43c7ee26e0038c6c1fa8380dd34ce86ff94cb2a/pstack) | Evidence: `LICENSE.txt`, `upstream-notices/mattpocock-LICENSE`; review terms before redistribution |
| [`forge-arena`](plugins/rogemar-agent-toolkit/skills/forge-arena/SKILL.md) | Compare independent candidates against a rubric, choose a base, graft useful ideas and verify one synthesis. Request bounded collaboration through workflow-orchestrator. | portable | Lauren Tan; Forge adaptation by Rogemar | [SKILL.md](plugins/rogemar-agent-toolkit/skills/forge-arena/SKILL.md); [upstream](https://github.com/cursor/plugins/tree/e43c7ee26e0038c6c1fa8380dd34ce86ff94cb2a/pstack) | Evidence: `LICENSE.txt`; review terms before redistribution |
| [`forge-automate-me`](plugins/rogemar-agent-toolkit/skills/forge-automate-me/SKILL.md) | Explicit invocation only. Use only when explicitly asked for \"automate me\", \"create/update/refresh my -mode skill\", \"turn/capture my preferences or working style into a skill\", or wanting agents to follow how the user works. Drafts or revises a personal -mode skill via create-skill + unslop, optionally pulling fresh evidence from recent transcripts. | portable | Lauren Tan; Forge adaptation by Rogemar | [SKILL.md](plugins/rogemar-agent-toolkit/skills/forge-automate-me/SKILL.md); [upstream](https://github.com/cursor/plugins/tree/e43c7ee26e0038c6c1fa8380dd34ce86ff94cb2a/pstack) | Evidence: `LICENSE.txt`; review terms before redistribution |
| [`forge-blast-radius`](plugins/rogemar-agent-toolkit/skills/forge-blast-radius/SKILL.md) | Find what a change could break somewhere else before it ships, beyond the diff, and prove the one fact it's safe because of by running real code instead of writing it up. Use for 'blast radius of X', 'what could this break', or reviewing a small diff you don't trust. | portable | Lauren Tan; Forge adaptation by Rogemar | [SKILL.md](plugins/rogemar-agent-toolkit/skills/forge-blast-radius/SKILL.md); [upstream](https://github.com/cursor/plugins/tree/e43c7ee26e0038c6c1fa8380dd34ce86ff94cb2a/pstack) | Evidence: `LICENSE.txt`; review terms before redistribution |
| [`forge-bro`](plugins/rogemar-agent-toolkit/skills/forge-bro/SKILL.md) | Forge Bro moved to forge-teach (short restate mode). Use this name only when explicitly requested. | portable | Lauren Tan; Forge adaptation by Rogemar | [SKILL.md](plugins/rogemar-agent-toolkit/skills/forge-bro/SKILL.md); [upstream](https://github.com/cursor/plugins/tree/e43c7ee26e0038c6c1fa8380dd34ce86ff94cb2a/pstack) | Evidence: `LICENSE.txt`; review terms before redistribution |
| [`forge-create-verification-skill`](plugins/rogemar-agent-toolkit/skills/forge-create-verification-skill/SKILL.md) | Generate a project-local verification skill that drives your app the way a user does — any language, framework, or platform. Use for $forge-create-verification-skill, \"make a control skill for this repo\", or when a project has no scripted way to prove UI/CLI/service behavior. | portable | Lauren Tan; Forge adaptation by Rogemar | [SKILL.md](plugins/rogemar-agent-toolkit/skills/forge-create-verification-skill/SKILL.md); [upstream](https://github.com/cursor/plugins/tree/e43c7ee26e0038c6c1fa8380dd34ce86ff94cb2a/pstack) | Evidence: `LICENSE.txt`; review terms before redistribution |
| [`forge-figure-it-out`](plugins/rogemar-agent-toolkit/skills/forge-figure-it-out/SKILL.md) | Design an auditable playbook when no narrower one fits: a large migration, an ambitious multi-part change, or work a human reviews after stepping away. Scales rigor to the task, runs a hypothesis loop, and logs decisions via forge-show-me-your-work. Use for $forge-figure-it-out, 'figure it out', a large migration, or when no narrower playbook applies. | portable | Lauren Tan; Forge adaptation by Rogemar | [SKILL.md](plugins/rogemar-agent-toolkit/skills/forge-figure-it-out/SKILL.md); [upstream](https://github.com/cursor/plugins/tree/e43c7ee26e0038c6c1fa8380dd34ce86ff94cb2a/pstack) | Evidence: `LICENSE.txt`; review terms before redistribution |
| [`forge-how`](plugins/rogemar-agent-toolkit/skills/forge-how/SKILL.md) | Use for \"how does X work\", code walkthroughs before changing something, and placement / ownership / layering questions (\"where should this live\", \"which package owns this\", \"is this the right layer\"). Explains subsystem architecture, runtime flow, onboarding mental models. Routes requested architectural critique to forge-interrogate. Use why for motivation. | portable | Lauren Tan; Forge adaptation by Rogemar | [SKILL.md](plugins/rogemar-agent-toolkit/skills/forge-how/SKILL.md); [upstream](https://github.com/cursor/plugins/tree/e43c7ee26e0038c6c1fa8380dd34ce86ff94cb2a/pstack) | Evidence: `LICENSE.txt`; review terms before redistribution |
| [`forge-interrogate`](plugins/rogemar-agent-toolkit/skills/forge-interrogate/SKILL.md) | Use for \"interrogate\", \"adversarial review\", \"multi-model review\", \"challenge this\", \"stress test this code\", \"find blind spots\", or \"tear this apart\". Multiple LLM reviewers challenge changes from independent angles. | portable | Lauren Tan; Forge adaptation by Rogemar | [SKILL.md](plugins/rogemar-agent-toolkit/skills/forge-interrogate/SKILL.md); [upstream](https://github.com/cursor/plugins/tree/e43c7ee26e0038c6c1fa8380dd34ce86ff94cb2a/pstack) | Evidence: `LICENSE.txt`; review terms before redistribution |
| [`forge-ketchup`](plugins/rogemar-agent-toolkit/skills/forge-ketchup/SKILL.md) | Give a read-only update when work pauses, the owner returns after a break or the owner asks where things stand. Also use when a batch of agent work ends, such as a slice or review round; list decisions waiting for the owner, and let ask-the-owner put each question. | portable | Lauren Tan; Forge adaptation by Rogemar | [SKILL.md](plugins/rogemar-agent-toolkit/skills/forge-ketchup/SKILL.md); [upstream](https://github.com/cursor/plugins/tree/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack) | Evidence: `LICENSE.txt`; review terms before redistribution |
| [`forge-maintain-verification-skill`](plugins/rogemar-agent-toolkit/skills/forge-maintain-verification-skill/SKILL.md) | Focused update or explicitly requested full pass that keeps a project's verification skill and feature map honest: bounded source inspection and a live coverage pass with proven local corrections. Use for $forge-maintain-verification-skill or \"audit the verify skill\". | portable | Lauren Tan; Forge adaptation by Rogemar | [SKILL.md](plugins/rogemar-agent-toolkit/skills/forge-maintain-verification-skill/SKILL.md); [upstream](https://github.com/cursor/plugins/tree/e43c7ee26e0038c6c1fa8380dd34ce86ff94cb2a/pstack) | Evidence: `LICENSE.txt`; review terms before redistribution |
| [`forge-make-bot-ui`](plugins/rogemar-agent-toolkit/skills/forge-make-bot-ui/SKILL.md) | Explicit invocation only. Design and build a page or dashboard that triggers an authorized bot through a verified webhook adapter. Use only when explicitly requested for bot buttons, webhook dashboards, or private network access. Gate execution when the live service or secure credential entry is missing. | portable | Lauren Tan; Forge adaptation by Rogemar | [SKILL.md](plugins/rogemar-agent-toolkit/skills/forge-make-bot-ui/SKILL.md); [upstream](https://github.com/cursor/plugins/tree/e43c7ee26e0038c6c1fa8380dd34ce86ff94cb2a/pstack) | Evidence: `LICENSE.txt`; review terms before redistribution |
| [`forge-no-comments`](plugins/rogemar-agent-toolkit/skills/forge-no-comments/SKILL.md) | Explicit invocation only. Review code comments and suppressions for noise, obsolete explanations, and opportunities to encode constraints. Use only when explicitly asked for comment cleanup or a focused comment review; preserve unresolved safety and compatibility requirements. | portable | Lauren Tan; Forge adaptation by Rogemar | [SKILL.md](plugins/rogemar-agent-toolkit/skills/forge-no-comments/SKILL.md); [upstream](https://github.com/cursor/plugins/tree/e43c7ee26e0038c6c1fa8380dd34ce86ff94cb2a/pstack) | Evidence: `LICENSE.txt`; review terms before redistribution |
| [`forge-principle-attack-the-premise`](plugins/rogemar-agent-toolkit/skills/forge-principle-attack-the-premise/SKILL.md) | Apply after two or more fixes sharing a premise fail the same check. Name the premise and run a discriminating experiment before another fix. | portable | Lauren Tan; Forge adaptation by Rogemar | [SKILL.md](plugins/rogemar-agent-toolkit/skills/forge-principle-attack-the-premise/SKILL.md); [upstream](https://github.com/cursor/plugins/tree/e43c7ee26e0038c6c1fa8380dd34ce86ff94cb2a/pstack) | Evidence: `LICENSE.txt`; review terms before redistribution |
| [`forge-principle-boundary-discipline`](plugins/rogemar-agent-toolkit/skills/forge-principle-boundary-discipline/SKILL.md) | Apply when wiring validation, error handling, or framework adapters. Concentrate guards at system boundaries (CLI, config, network, external APIs); trust internal types and keep business logic in pure functions. | portable | Lauren Tan; Forge adaptation by Rogemar | [SKILL.md](plugins/rogemar-agent-toolkit/skills/forge-principle-boundary-discipline/SKILL.md); [upstream](https://github.com/cursor/plugins/tree/e43c7ee26e0038c6c1fa8380dd34ce86ff94cb2a/pstack) | Evidence: `LICENSE.txt`; review terms before redistribution |
| [`forge-principle-build-the-lever`](plugins/rogemar-agent-toolkit/skills/forge-principle-build-the-lever/SKILL.md) | Use a repeatable tool when repeated operations, observations or a meaningful verification gap justify it. Reuse existing instruments; keep a direct route for simple work. | portable | Lauren Tan; Forge adaptation by Rogemar | [SKILL.md](plugins/rogemar-agent-toolkit/skills/forge-principle-build-the-lever/SKILL.md); [upstream](https://github.com/cursor/plugins/tree/e43c7ee26e0038c6c1fa8380dd34ce86ff94cb2a/pstack) | Evidence: `LICENSE.txt`; review terms before redistribution |
| [`forge-principle-encode-lessons-in-structure`](plugins/rogemar-agent-toolkit/skills/forge-principle-encode-lessons-in-structure/SKILL.md) | Apply when you catch yourself writing the same instruction a second time, notice a recurring correction, or confirm a defect that a small lint or check could have caught. Encode the rule as a lint, metadata flag, runtime check, or script instead of more text. | portable | Lauren Tan; Forge adaptation by Rogemar | [SKILL.md](plugins/rogemar-agent-toolkit/skills/forge-principle-encode-lessons-in-structure/SKILL.md); [upstream](https://github.com/cursor/plugins/tree/e43c7ee26e0038c6c1fa8380dd34ce86ff94cb2a/pstack) | Evidence: `LICENSE.txt`; review terms before redistribution |
| [`forge-principle-exhaust-the-design-space`](plugins/rogemar-agent-toolkit/skills/forge-principle-exhaust-the-design-space/SKILL.md) | Compare credible alternatives for a consequential uncertain design. Prototype only when it resolves a material question; there is no fixed candidate count. | portable | Lauren Tan; Forge adaptation by Rogemar | [SKILL.md](plugins/rogemar-agent-toolkit/skills/forge-principle-exhaust-the-design-space/SKILL.md); [upstream](https://github.com/cursor/plugins/tree/e43c7ee26e0038c6c1fa8380dd34ce86ff94cb2a/pstack) | Evidence: `LICENSE.txt`; review terms before redistribution |
| [`forge-principle-experience-first`](plugins/rogemar-agent-toolkit/skills/forge-principle-experience-first/SKILL.md) | Apply when product, UX, or feature-scope tradeoffs come up. Choose user delight over implementation convenience; ship fewer polished features over more rough ones. | portable | Lauren Tan; Forge adaptation by Rogemar | [SKILL.md](plugins/rogemar-agent-toolkit/skills/forge-principle-experience-first/SKILL.md); [upstream](https://github.com/cursor/plugins/tree/e43c7ee26e0038c6c1fa8380dd34ce86ff94cb2a/pstack) | Evidence: `LICENSE.txt`; review terms before redistribution |
| [`forge-principle-fix-root-causes`](plugins/rogemar-agent-toolkit/skills/forge-principle-fix-root-causes/SKILL.md) | Apply when debugging. Trace each symptom to its root cause and fix it there; reproduce first, ask why until you reach it, resist nil-check guards that silence crashes. | portable | Lauren Tan; Forge adaptation by Rogemar | [SKILL.md](plugins/rogemar-agent-toolkit/skills/forge-principle-fix-root-causes/SKILL.md); [upstream](https://github.com/cursor/plugins/tree/e43c7ee26e0038c6c1fa8380dd34ce86ff94cb2a/pstack) | Evidence: `LICENSE.txt`; review terms before redistribution |
| [`forge-principle-foundational-thinking`](plugins/rogemar-agent-toolkit/skills/forge-principle-foundational-thinking/SKILL.md) | Apply before writing logic: choosing core types and data structures, sequencing scaffold-vs-feature work, asking what concurrent actors share. Get the data structures right so downstream code becomes obvious. | portable | Lauren Tan; Forge adaptation by Rogemar | [SKILL.md](plugins/rogemar-agent-toolkit/skills/forge-principle-foundational-thinking/SKILL.md); [upstream](https://github.com/cursor/plugins/tree/e43c7ee26e0038c6c1fa8380dd34ce86ff94cb2a/pstack) | Evidence: `LICENSE.txt`; review terms before redistribution |
| [`forge-principle-guard-the-context-window`](plugins/rogemar-agent-toolkit/skills/forge-principle-guard-the-context-window/SKILL.md) | Apply when large outputs, long files, repeated reads or delegation make context handling material. Preserve sufficient evidence and reduce repeated work across the complete task. | portable | Lauren Tan; Forge adaptation by Rogemar | [SKILL.md](plugins/rogemar-agent-toolkit/skills/forge-principle-guard-the-context-window/SKILL.md); [upstream](https://github.com/cursor/plugins/tree/e43c7ee26e0038c6c1fa8380dd34ce86ff94cb2a/pstack) | Evidence: `LICENSE.txt`; review terms before redistribution |
| [`forge-principle-laziness-protocol`](plugins/rogemar-agent-toolkit/skills/forge-principle-laziness-protocol/SKILL.md) | Apply when refactoring, evaluating diff size, or tempted to add abstractions, layers, or signal threading. Bias toward deletion and the smallest change that solves the problem. | portable | Lauren Tan; Forge adaptation by Rogemar | [SKILL.md](plugins/rogemar-agent-toolkit/skills/forge-principle-laziness-protocol/SKILL.md); [upstream](https://github.com/cursor/plugins/tree/e43c7ee26e0038c6c1fa8380dd34ce86ff94cb2a/pstack) | Evidence: `LICENSE.txt`; review terms before redistribution |
| [`forge-principle-make-operations-idempotent`](plugins/rogemar-agent-toolkit/skills/forge-principle-make-operations-idempotent/SKILL.md) | Apply when designing commands, lifecycle steps, or processing loops that run amid crashes, restarts, and retries. Converge to the same end state regardless of partial prior runs. | portable | Lauren Tan; Forge adaptation by Rogemar | [SKILL.md](plugins/rogemar-agent-toolkit/skills/forge-principle-make-operations-idempotent/SKILL.md); [upstream](https://github.com/cursor/plugins/tree/e43c7ee26e0038c6c1fa8380dd34ce86ff94cb2a/pstack) | Evidence: `LICENSE.txt`; review terms before redistribution |
| [`forge-principle-migrate-callers-then-delete-legacy-apis`](plugins/rogemar-agent-toolkit/skills/forge-principle-migrate-callers-then-delete-legacy-apis/SKILL.md) | Migrate controlled API callers and remove proven dead paths while preserving supported clients, persisted formats and staged compatibility contracts. | portable | Lauren Tan; Forge adaptation by Rogemar | [SKILL.md](plugins/rogemar-agent-toolkit/skills/forge-principle-migrate-callers-then-delete-legacy-apis/SKILL.md); [upstream](https://github.com/cursor/plugins/tree/e43c7ee26e0038c6c1fa8380dd34ce86ff94cb2a/pstack) | Evidence: `LICENSE.txt`; review terms before redistribution |
| [`forge-principle-minimize-reader-load`](plugins/rogemar-agent-toolkit/skills/forge-principle-minimize-reader-load/SKILL.md) | Apply when reviewing or shaping code that's hard to trace. Count layers between question and answer, and hidden state in the reader's head; collapse one-caller wrappers and shrink mutable scope. | portable | Lauren Tan; Forge adaptation by Rogemar | [SKILL.md](plugins/rogemar-agent-toolkit/skills/forge-principle-minimize-reader-load/SKILL.md); [upstream](https://github.com/cursor/plugins/tree/e43c7ee26e0038c6c1fa8380dd34ce86ff94cb2a/pstack) | Evidence: `LICENSE.txt`; review terms before redistribution |
| [`forge-principle-model-the-domain`](plugins/rogemar-agent-toolkit/skills/forge-principle-model-the-domain/SKILL.md) | Apply when writing stateful logic, or when code branches a lot or repeats a shape assumption across files. Encode the domain in a structure instead of scattered conditionals. | portable | Lauren Tan; Forge adaptation by Rogemar | [SKILL.md](plugins/rogemar-agent-toolkit/skills/forge-principle-model-the-domain/SKILL.md); [upstream](https://github.com/cursor/plugins/tree/e43c7ee26e0038c6c1fa8380dd34ce86ff94cb2a/pstack) | Evidence: `LICENSE.txt`; review terms before redistribution |
| [`forge-principle-never-block-on-the-human`](plugins/rogemar-agent-toolkit/skills/forge-principle-never-block-on-the-human/SKILL.md) | Apply when tempted to ask 'should I do X?' on reversible work. Proceed and present the result. Reversible steps only; never a yes the person has to give. | portable | Lauren Tan; Forge adaptation by Rogemar | [SKILL.md](plugins/rogemar-agent-toolkit/skills/forge-principle-never-block-on-the-human/SKILL.md); [upstream](https://github.com/cursor/plugins/tree/e43c7ee26e0038c6c1fa8380dd34ce86ff94cb2a/pstack) | Evidence: `LICENSE.txt`; review terms before redistribution |
| [`forge-principle-outcome-oriented-execution`](plugins/rogemar-agent-toolkit/skills/forge-principle-outcome-oriented-execution/SKILL.md) | Apply to approved rewrites and migrations. Converge on the target through verifiable units while preserving required compatibility, data and supported callers. | portable | Lauren Tan; Forge adaptation by Rogemar | [SKILL.md](plugins/rogemar-agent-toolkit/skills/forge-principle-outcome-oriented-execution/SKILL.md); [upstream](https://github.com/cursor/plugins/tree/e43c7ee26e0038c6c1fa8380dd34ce86ff94cb2a/pstack) | Evidence: `LICENSE.txt`; review terms before redistribution |
| [`forge-principle-prove-it-works`](plugins/rogemar-agent-toolkit/skills/forge-principle-prove-it-works/SKILL.md) | Apply after completing a task, before declaring done. Verify against the real artifact (run the feature, read the actual value, inspect the diff), not a proxy, self-report, or 'it compiles. | portable | Lauren Tan; Forge adaptation by Rogemar | [SKILL.md](plugins/rogemar-agent-toolkit/skills/forge-principle-prove-it-works/SKILL.md); [upstream](https://github.com/cursor/plugins/tree/e43c7ee26e0038c6c1fa8380dd34ce86ff94cb2a/pstack) | Evidence: `LICENSE.txt`; review terms before redistribution |
| [`forge-principle-redesign-from-first-principles`](plugins/rogemar-agent-toolkit/skills/forge-principle-redesign-from-first-principles/SKILL.md) | Apply when integrating a new requirement into an existing design. Redesign as if the requirement had been a foundational assumption from day one, instead of bolting it on. | portable | Lauren Tan; Forge adaptation by Rogemar | [SKILL.md](plugins/rogemar-agent-toolkit/skills/forge-principle-redesign-from-first-principles/SKILL.md); [upstream](https://github.com/cursor/plugins/tree/e43c7ee26e0038c6c1fa8380dd34ce86ff94cb2a/pstack) | Evidence: `LICENSE.txt`; review terms before redistribution |
| [`forge-principle-separate-before-serializing-shared-state`](plugins/rogemar-agent-toolkit/skills/forge-principle-separate-before-serializing-shared-state/SKILL.md) | Apply when concurrent actors might write to the same file, branch, key, or state object. Eliminate the sharing first; serialize structurally only when one shared writer is a real invariant. | portable | Lauren Tan; Forge adaptation by Rogemar | [SKILL.md](plugins/rogemar-agent-toolkit/skills/forge-principle-separate-before-serializing-shared-state/SKILL.md); [upstream](https://github.com/cursor/plugins/tree/e43c7ee26e0038c6c1fa8380dd34ce86ff94cb2a/pstack) | Evidence: `LICENSE.txt`; review terms before redistribution |
| [`forge-principle-sequence-verifiable-units`](plugins/rogemar-agent-toolkit/skills/forge-principle-sequence-verifiable-units/SKILL.md) | Apply to multi-step work (sweeps, migrations, runs of similar edits) and to how you stack commits and PRs. Break work into small units that each end in a verifiable state, check each before the next, and order delivery so the sequence proves itself to a reviewer. | portable | Lauren Tan; Forge adaptation by Rogemar | [SKILL.md](plugins/rogemar-agent-toolkit/skills/forge-principle-sequence-verifiable-units/SKILL.md); [upstream](https://github.com/cursor/plugins/tree/e43c7ee26e0038c6c1fa8380dd34ce86ff94cb2a/pstack) | Evidence: `LICENSE.txt`; review terms before redistribution |
| [`forge-principle-subtract-before-you-add`](plugins/rogemar-agent-toolkit/skills/forge-principle-subtract-before-you-add/SKILL.md) | Apply when sequencing an addition, refactor, or rewrite. Remove dead weight, redundant validators, and stub references first, then build on the simpler base. | portable | Lauren Tan; Forge adaptation by Rogemar | [SKILL.md](plugins/rogemar-agent-toolkit/skills/forge-principle-subtract-before-you-add/SKILL.md); [upstream](https://github.com/cursor/plugins/tree/e43c7ee26e0038c6c1fa8380dd34ce86ff94cb2a/pstack) | Evidence: `LICENSE.txt`; review terms before redistribution |
| [`forge-principle-test-behavior-not-implementation`](plugins/rogemar-agent-toolkit/skills/forge-principle-test-behavior-not-implementation/SKILL.md) | Apply when adding or reviewing tests. Identify the meaningful defect a test detects and assert a public result or required contract without deleting valid negative or static tests. | portable | Lauren Tan; Forge adaptation by Rogemar | [SKILL.md](plugins/rogemar-agent-toolkit/skills/forge-principle-test-behavior-not-implementation/SKILL.md); [upstream](https://github.com/cursor/plugins/tree/e43c7ee26e0038c6c1fa8380dd34ce86ff94cb2a/pstack) | Evidence: `LICENSE.txt`; review terms before redistribution |
| [`forge-principle-type-system-discipline`](plugins/rogemar-agent-toolkit/skills/forge-principle-type-system-discipline/SKILL.md) | Apply when designing types, reviewing a function signature, or writing code in any statically-typed language. Make illegal states unrepresentable, brand semantic primitives, parse external data at boundaries, refuse to lie to the compiler, exhaust variants, derive from authoritative schemas. | portable | Lauren Tan; Forge adaptation by Rogemar | [SKILL.md](plugins/rogemar-agent-toolkit/skills/forge-principle-type-system-discipline/SKILL.md); [upstream](https://github.com/cursor/plugins/tree/e43c7ee26e0038c6c1fa8380dd34ce86ff94cb2a/pstack) | Evidence: `LICENSE.txt`; review terms before redistribution |
| [`forge-recall`](plugins/rogemar-agent-toolkit/skills/forge-recall/SKILL.md) | Rebuild the agent's working context from authorized task history and handoff records before resuming work. Check prior decisions and progress against the current state. | portable | Lauren Tan; Forge adaptation by Rogemar | [SKILL.md](plugins/rogemar-agent-toolkit/skills/forge-recall/SKILL.md); [upstream](https://github.com/cursor/plugins/tree/e43c7ee26e0038c6c1fa8380dd34ce86ff94cb2a/pstack) | Evidence: `LICENSE.txt`; review terms before redistribution |
| [`forge-reflect`](plugins/rogemar-agent-toolkit/skills/forge-reflect/SKILL.md) | Review the current task for durable lessons using judgment, tooling and divergent lenses. Propose lesson candidates and skill improvements; project-learning writes project lessons; apply skill improvements only when explicitly authorized with cited evidence. | portable | Lauren Tan; Forge adaptation by Rogemar | [SKILL.md](plugins/rogemar-agent-toolkit/skills/forge-reflect/SKILL.md); [upstream](https://github.com/cursor/plugins/tree/e43c7ee26e0038c6c1fa8380dd34ce86ff94cb2a/pstack) | Evidence: `LICENSE.txt`; review terms before redistribution |
| [`forge-reframe`](plugins/rogemar-agent-toolkit/skills/forge-reframe/SKILL.md) | Use once per feature when a new feature, project or plan starts from an everyday-language request, or when planning in an unfamiliar domain. Clarify the request in your reply or an authorized draft plan. | portable | Lauren Tan; Forge adaptation by Rogemar | [SKILL.md](plugins/rogemar-agent-toolkit/skills/forge-reframe/SKILL.md); [upstream](https://github.com/cursor/plugins/tree/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack) | Evidence: `LICENSE.txt`; review terms before redistribution |
| [`forge-setup`](plugins/rogemar-agent-toolkit/skills/forge-setup/SKILL.md) | Codex only. Configure adaptive per-role Codex model preferences for Forge. Use when setting up Codex Forge, switching Default, Peak, Balanced, Lean, or Economy modes, changing preferred worker models or reasoning hints, or checking routing readiness. Let a selected mode govern parent and worker profiles; verify actual runtime switches separately. | codex | Lauren Tan; Codex adaptation by Rogemar | [SKILL.md](plugins/rogemar-agent-toolkit/skills/forge-setup/SKILL.md); [upstream](https://github.com/cursor/plugins/tree/e43c7ee26e0038c6c1fa8380dd34ce86ff94cb2a/pstack) | Evidence: `LICENSE.txt`; review terms before redistribution |
| [`forge-show-me-your-work`](plugins/rogemar-agent-toolkit/skills/forge-show-me-your-work/SKILL.md) | Keep a local evidence-backed decision trail for long or multi-phase work when the task handoff record is not enough. Audit actual results and apply publication authority separately. | portable | Lauren Tan; Forge adaptation by Rogemar | [SKILL.md](plugins/rogemar-agent-toolkit/skills/forge-show-me-your-work/SKILL.md); [upstream](https://github.com/cursor/plugins/tree/e43c7ee26e0038c6c1fa8380dd34ce86ff94cb2a/pstack) | Evidence: `LICENSE.txt`; review terms before redistribution |
| [`forge-swarm`](plugins/rogemar-agent-toolkit/skills/forge-swarm/SKILL.md) | Check that the host and owner allow helpers first; not for one-agent hosts. Fan out N parallel workers, drain them, and return one report. Use for $forge-swarm, 'swarm this', or parallel coverage, races, gauntlets, and exploration. | portable | Lauren Tan; Forge adaptation by Rogemar | [SKILL.md](plugins/rogemar-agent-toolkit/skills/forge-swarm/SKILL.md); [upstream](https://github.com/cursor/plugins/tree/e43c7ee26e0038c6c1fa8380dd34ce86ff94cb2a/pstack) | Evidence: `LICENSE.txt`; review terms before redistribution |
| [`forge-tdd`](plugins/rogemar-agent-toolkit/skills/forge-tdd/SKILL.md) | Use only when the user explicitly asks for TDD, a failing test, or a regression test, OR when the bug has an obvious cheap local test target. Skip when the test path is unclear, expensive, integration-heavy, or not requested. | portable | Lauren Tan; Forge adaptation by Rogemar | [SKILL.md](plugins/rogemar-agent-toolkit/skills/forge-tdd/SKILL.md); [upstream](https://github.com/cursor/plugins/tree/e43c7ee26e0038c6c1fa8380dd34ce86ff94cb2a/pstack) | Evidence: `LICENSE.txt`; review terms before redistribution |
| [`forge-teach`](plugins/rogemar-agent-toolkit/skills/forge-teach/SKILL.md) | Explain a body of work plainly so a person actually understands it, or restate the last message in plain human language with no jargon. Full teaching runs the `forge-how` and `forge-why` skills and weaves what they find into one clear explanation; short restate mode skips them. Use for 'teach me this', 'help me really understand X', 'explain this change or subsystem to me', or 'say that in plain English'. | portable | Lauren Tan; Forge adaptation by Rogemar | [SKILL.md](plugins/rogemar-agent-toolkit/skills/forge-teach/SKILL.md); [upstream](https://github.com/cursor/plugins/tree/e43c7ee26e0038c6c1fa8380dd34ce86ff94cb2a/pstack) | Evidence: `LICENSE.txt`; review terms before redistribution |
| [`forge-technical-writing`](plugins/rogemar-agent-toolkit/skills/forge-technical-writing/SKILL.md) | Layered forge-technical-writing standard: Diátaxis structure, Google developer style sentences, STE instruction rules, Global English syntax. Use for $forge-technical-writing or when writing or reviewing docs, RFCs, readmes, PR descriptions, or commit messages. | portable | Lauren Tan; Forge adaptation by Rogemar | [SKILL.md](plugins/rogemar-agent-toolkit/skills/forge-technical-writing/SKILL.md); [upstream](https://github.com/cursor/plugins/tree/e43c7ee26e0038c6c1fa8380dd34ce86ff94cb2a/pstack) | Evidence: `LICENSE.txt`; review terms before redistribution |
| [`forge-typescript-best-practices`](plugins/rogemar-agent-toolkit/skills/forge-typescript-best-practices/SKILL.md) | TypeScript best practices. Use when reading or editing any .ts or .tsx file. | portable | Lauren Tan; Forge adaptation by Rogemar | [SKILL.md](plugins/rogemar-agent-toolkit/skills/forge-typescript-best-practices/SKILL.md); [upstream](https://github.com/cursor/plugins/tree/e43c7ee26e0038c6c1fa8380dd34ce86ff94cb2a/pstack) | Evidence: `LICENSE.txt`; review terms before redistribution |
| [`forge-unslop`](plugins/rogemar-agent-toolkit/skills/forge-unslop/SKILL.md) | Edit requested prose for clarity, specificity and economy while respecting user voice, technical meaning and repository templates. | portable | Lauren Tan; Forge adaptation by Rogemar | [SKILL.md](plugins/rogemar-agent-toolkit/skills/forge-unslop/SKILL.md); [upstream](https://github.com/cursor/plugins/tree/e43c7ee26e0038c6c1fa8380dd34ce86ff94cb2a/pstack) | Evidence: `LICENSE.txt`; review terms before redistribution |
| [`forge-why`](plugins/rogemar-agent-toolkit/skills/forge-why/SKILL.md) | Investigate design rationale and regression history from authorized source-control, ticket, document, chat, observability, error and analytics evidence. Separate direct evidence, inference and gaps. | portable | Lauren Tan; Forge adaptation by Rogemar | [SKILL.md](plugins/rogemar-agent-toolkit/skills/forge-why/SKILL.md); [upstream](https://github.com/cursor/plugins/tree/e43c7ee26e0038c6c1fa8380dd34ce86ff94cb2a/pstack) | Evidence: `LICENSE.txt`; review terms before redistribution |
| [`formal-verification-create`](plugins/rogemar-agent-toolkit/skills/formal-verification-create/SKILL.md) | Generate a project-local skill that formally verifies the code where a bug costs the most and tests reach the least, in any language, with whichever verification tool fits. Use for $formal-verification-create, "model-check this race", "prove this invariant", or when concurrency, retries, state machines, parsers, or unsafe code need more than tests. | portable | Source author not declared; snapshot maintained by Rogemar | [SKILL.md](plugins/rogemar-agent-toolkit/skills/formal-verification-create/SKILL.md); [upstream](https://github.com/cursor/plugins) | Evidence: `LICENSE.txt`; review terms before redistribution |
| [`formal-verification-maintain`](plugins/rogemar-agent-toolkit/skills/formal-verification-maintain/SKILL.md) | Bring a project's formal verification back in line with the code after the code changes: find the commits that touched verified code, update the model, harness, or properties to describe the code as it is now, rerun, and say whether each failure is drift in the verification or a bug in the code. Use for $formal-verification-maintain, "is the model still true to the code", or after merges and refactors that touched verified code without rechecking it. | portable | Source author not declared; snapshot maintained by Rogemar | [SKILL.md](plugins/rogemar-agent-toolkit/skills/formal-verification-maintain/SKILL.md); [upstream](https://github.com/cursor/plugins) | Evidence: `LICENSE.txt`; review terms before redistribution |
| [`frontend-design`](plugins/rogemar-agent-toolkit/skills/frontend-design/SKILL.md) | Web only. Use the host's own design skill when it has one. Build or redesign working web interfaces with a clear visual direction, usable interaction states, and responsive craft. Use for web artifact or UI implementation after the task and design direction are understood; use the existing product system where one exists. | portable | Rogemar; upstream notices preserved | [SKILL.md](plugins/rogemar-agent-toolkit/skills/frontend-design/SKILL.md); [upstream](https://github.com/digitalpilipinas/open-design) | Evidence: `LICENSE.txt`; review terms before redistribution |
| [`gh-address-comments`](plugins/rogemar-agent-toolkit/skills/gh-address-comments/SKILL.md) | CLI fallback for addressing open GitHub PR comments when the GitHub plugin is unavailable, unauthenticated, or the user explicitly requests gh CLI. Prefer the GitHub-plugin gh-address-comments skill for connected review-thread context. | portable | Source author not declared; snapshot maintained by Rogemar | [SKILL.md](plugins/rogemar-agent-toolkit/skills/gh-address-comments/SKILL.md) | Evidence: `LICENSE.txt`; review terms before redistribution |
| [`gh-fix-ci`](plugins/rogemar-agent-toolkit/skills/gh-fix-ci/SKILL.md) | CLI fallback for debugging GitHub Actions PR checks when the GitHub plugin is unavailable, unauthenticated, or the user explicitly requests gh CLI. Prefer the GitHub-plugin gh-fix-ci skill when its connected PR context is available. | portable | Source author not declared; snapshot maintained by Rogemar | [SKILL.md](plugins/rogemar-agent-toolkit/skills/gh-fix-ci/SKILL.md) | Evidence: `LICENSE.txt`; review terms before redistribution |
| [`hatch-pet`](plugins/rogemar-agent-toolkit/skills/hatch-pet/SKILL.md) | Create, repair, validate, visually QA, and package Codex-compatible v2 animated pets from character art, generated images, company or prospect brand cues, or visual references. Use for any new Codex pet, custom mascot, non-pixel pet style, brand-inspired pet, existing-pet repair, or 8x11 spritesheet workflow requiring all 9 standard animation rows, 16 look directions, deterministic assembly, QA artifacts, and spriteVersionNumber 2 packaging. | codex | Source author not declared; snapshot maintained by Rogemar | [SKILL.md](plugins/rogemar-agent-toolkit/skills/hatch-pet/SKILL.md) | Evidence: `LICENSE.txt`; review terms before redistribution |
| [`integrated-workflow`](plugins/rogemar-agent-toolkit/skills/integrated-workflow/SKILL.md) | Default entry for any task. Reserve light checks for standalone small corrections. For approved work, run each vertical slice through checks, review, fixes and verified delivery within the authorized scope. | portable | Source author not declared; snapshot maintained by Rogemar | [SKILL.md](plugins/rogemar-agent-toolkit/skills/integrated-workflow/SKILL.md) | Not declared in snapshot; review before redistribution |
| [`interaction-polish`](plugins/rogemar-agent-toolkit/skills/interaction-polish/SKILL.md) | Use for interaction polish across apps and websites involving gestures, transitions, haptics, loading states, empty states, error recovery, microcopy, confirmation flows, touch ergonomics, keyboard behavior, perceived performance, and premium product feel. | portable | Original snapshot author not declared; selected methods adapted from Appllama and Emil Kowalski | [SKILL.md](plugins/rogemar-agent-toolkit/skills/interaction-polish/SKILL.md) | Evidence: `LICENSE.appllama.txt`, `LICENSE.opendesign.txt`, `references/LICENSE.emilkowalski.txt`; Appllama adaptation: MIT; Emil Kowalski adaptation: MIT; original snapshot license not declared; other listed notices retain their terms |
| [`knowledge-base-answering`](plugins/rogemar-agent-toolkit/skills/knowledge-base-answering/SKILL.md) | Knowledge Base Answering moved to research-synthesizer. Use this name only when explicitly requested. | portable | Source author not declared; snapshot maintained by Rogemar | [SKILL.md](plugins/rogemar-agent-toolkit/skills/knowledge-base-answering/SKILL.md) | Not declared in snapshot; review before redistribution |
| [`linear`](plugins/rogemar-agent-toolkit/skills/linear/SKILL.md) | Manage issues, projects & team workflows in Linear. Use when the user wants to read, create or updates tickets in Linear. | portable | Source author not declared; snapshot maintained by Rogemar | [SKILL.md](plugins/rogemar-agent-toolkit/skills/linear/SKILL.md) | Evidence: `LICENSE.txt`; review terms before redistribution |
| [`meeting-notes-task-extractor`](plugins/rogemar-agent-toolkit/skills/meeting-notes-task-extractor/SKILL.md) | Use when summarizing meeting transcripts, call notes, voice transcriptions, calendar notes, or raw discussion logs into decisions, action items, owners, due dates, risks, and follow-up messages. | portable | Source author not declared; snapshot maintained by Rogemar | [SKILL.md](plugins/rogemar-agent-toolkit/skills/meeting-notes-task-extractor/SKILL.md) | Not declared in snapshot; review before redistribution |
| [`mobile-release-manager`](plugins/rogemar-agent-toolkit/skills/mobile-release-manager/SKILL.md) | Use for Expo, React Native, iOS, Android, or other mobile release readiness work involving build profiles, app config, env checks, icons, splash screens, permissions, App Store and Play Store checklists, QA plans, release notes, rollback notes, and production deployment preparation. Use deploy-checklist for general release checks across platforms. | portable | Source author not declared; snapshot maintained by Rogemar | [SKILL.md](plugins/rogemar-agent-toolkit/skills/mobile-release-manager/SKILL.md) | Not declared in snapshot; review before redistribution |
| [`motion-animation-engineer`](plugins/rogemar-agent-toolkit/skills/motion-animation-engineer/SKILL.md) | Use for app or web motion implementation and focused review involving transitions, animations, gestures, haptics, shared-element movement, reduced motion, animation performance and motion QA. | portable | Original snapshot author not declared; selected methods adapted from Appllama and Emil Kowalski | [SKILL.md](plugins/rogemar-agent-toolkit/skills/motion-animation-engineer/SKILL.md) | Evidence: `LICENSE.appllama.txt`, `LICENSE.emil.txt`, `references/LICENSE.emilkowalski.txt`; Appllama adaptation: MIT; Emil Kowalski adaptation: MIT; original snapshot license not declared; other listed notices retain their terms |
| [`netlify-deploy`](plugins/rogemar-agent-toolkit/skills/netlify-deploy/SKILL.md) | Deploy web projects to Netlify using the Netlify CLI (`npx netlify`). Use when the user asks to deploy, host, publish, or link a site/repo on Netlify, including preview and production deploys. Use only when the project already uses Netlify or the owner asks for Netlify. | portable | Source author not declared; snapshot maintained by Rogemar | [SKILL.md](plugins/rogemar-agent-toolkit/skills/netlify-deploy/SKILL.md) | Evidence: `LICENSE.txt`; review terms before redistribution |
| [`offline-sync-auditor`](plugins/rogemar-agent-toolkit/skills/offline-sync-auditor/SKILL.md) | Use for any app with offline or poor-network behavior involving local drafts, outbox queues, sync retry logic, conflict handling, user-scoped cache keys, network transitions, foreground/app-start sync, queued UI states, and data integrity across unreliable connectivity. | portable | Source author not declared; snapshot maintained by Rogemar | [SKILL.md](plugins/rogemar-agent-toolkit/skills/offline-sync-auditor/SKILL.md) | Not declared in snapshot; review before redistribution |
| [`opendesign`](plugins/rogemar-agent-toolkit/skills/opendesign/SKILL.md) | Needs the OpenDesign app running. Use OpenDesign's full application workflows for importing, creating, exporting, sharing, deploying, refining, or extending design artifacts. Discover the native runtime and its dependencies before using its project, run, scenario, media, or connector tools. | portable | Rogemar; upstream notices preserved | [SKILL.md](plugins/rogemar-agent-toolkit/skills/opendesign/SKILL.md); [upstream](https://github.com/digitalpilipinas/open-design) | Evidence: `LICENSE.txt`; review terms before redistribution |
| [`pdf`](plugins/rogemar-agent-toolkit/skills/pdf/SKILL.md) | Use for lightweight local PDF reading, extraction, or programmatic generation. Prefer the bundled pdf skill when its managed runtime or stricter render-and-verify workflow is available. | portable | Source author not declared; snapshot maintained by Rogemar | [SKILL.md](plugins/rogemar-agent-toolkit/skills/pdf/SKILL.md) | Evidence: `LICENSE.txt`; review terms before redistribution |
| [`performance-profiler`](plugins/rogemar-agent-toolkit/skills/performance-profiler/SKILL.md) | Use for performance profiling and optimization. Measure and improve runtime speed and memory use. This includes React renders, Core Web Vitals, interaction latency, bundle size, images, virtualization, memory leaks, React Native frame drops, startup time, and database/API latency. Exclude build speed. | portable | Source author not declared; snapshot maintained by Rogemar | [SKILL.md](plugins/rogemar-agent-toolkit/skills/performance-profiler/SKILL.md) | Not declared in snapshot; review before redistribution |
| [`plan-model-router`](plugins/rogemar-agent-toolkit/skills/plan-model-router/SKILL.md) | Resolve Codex task and worker profiles automatically within Forge through workflow-orchestrator. Use Default, Peak, Balanced, Lean, or Economy role mappings with exact-generation model availability, task-fit checks, and explicit dispatch arguments. Also use for standalone plan routing assessments. | codex | Source author not declared; snapshot maintained by Rogemar | [SKILL.md](plugins/rogemar-agent-toolkit/skills/plan-model-router/SKILL.md) | Not declared in snapshot; review before redistribution |
| [`playwright`](plugins/rogemar-agent-toolkit/skills/playwright/SKILL.md) | Use when the task requires automating a real browser from the terminal (navigation, form filling, snapshots, screenshots, data extraction, UI-flow debugging) via `playwright-cli` or the bundled wrapper script. Use the host's browser tool instead when it can provide the required evidence and the CLI is optional. | portable | Source author not declared; snapshot maintained by Rogemar | [SKILL.md](plugins/rogemar-agent-toolkit/skills/playwright/SKILL.md) | Evidence: `LICENSE.txt`; review terms before redistribution |
| [`privacy-safety-review`](plugins/rogemar-agent-toolkit/skills/privacy-safety-review/SKILL.md) | Use for product privacy, safety, and honesty reviews involving profiles, location, health or wellness signals, social features, leaderboards, badges, community data, media sharing, permissions, sensitive storage, generated insights, and surfaces where missing backend data must not be fabricated. | portable | Source author not declared; snapshot maintained by Rogemar | [SKILL.md](plugins/rogemar-agent-toolkit/skills/privacy-safety-review/SKILL.md) | Not declared in snapshot; review before redistribution |
| [`product-design`](plugins/rogemar-agent-toolkit/skills/product-design/SKILL.md) | Take visible UI from purpose to approved picture to built page, without generic results. Use whenever visible UI (a screen, page, card, modal sheet, icon, cover art, picture, animation or UI state) is being designed, changed, drawn, mocked up, built from a drawing or checked against one, and for "make it look better" or "less generic". Use it for small asks too ("just add an empty state", "fix this spacing"); step 0 sizes them. Not for non-visual code, backend state, spreadsheets or docs. | portable | Rogemar | [SKILL.md](plugins/rogemar-agent-toolkit/skills/product-design/SKILL.md) | Not declared in snapshot; review before redistribution |
| [`programmatic-video`](plugins/rogemar-agent-toolkit/skills/programmatic-video/SKILL.md) | Use when making a short video from code (HTML, Canvas, SVG, three.js, p5 or Remotion) rendered frame by frame, such as a product animation, explainer, launch clip or data story. Covers the brief, storyboard, a deterministic timeline, frame rendering, encoding and frame-level QA. Not for AI text-to-video models. | portable | Source author not declared; snapshot maintained by Rogemar | [SKILL.md](plugins/rogemar-agent-toolkit/skills/programmatic-video/SKILL.md) | Not declared in snapshot; review before redistribution |
| [`project-goals`](plugins/rogemar-agent-toolkit/skills/project-goals/SKILL.md) | Use to set or change success measures for the whole project or one subsystem, giving each goal an observable measure, how it is checked and its priority. Starts when work needs a bar that nothing states, when the owner says what success looks like, or when two goals compete. Not for principles and preferences (design-principles), the acceptance checks of one task (create-plan) or analytics reports. | portable | Rogemar | [SKILL.md](plugins/rogemar-agent-toolkit/skills/project-goals/SKILL.md) | Not declared in snapshot; review before redistribution |
| [`project-learning`](plugins/rogemar-agent-toolkit/skills/project-learning/SKILL.md) | Initialize and maintain project-local continuous learning, review captured lesson candidates, or adapt accepted lessons between repositories. Use for setup and curation, or enrolled workflow completion capture. | portable | Source author not declared; snapshot maintained by Rogemar | [SKILL.md](plugins/rogemar-agent-toolkit/skills/project-learning/SKILL.md) | Not declared in snapshot; review before redistribution |
| [`project-readiness`](plugins/rogemar-agent-toolkit/skills/project-readiness/SKILL.md) | Use at the start or resume of every task in a repository, before planning or execution. Detects the project's technologies, checks the paths toolkit skills will need, and produces one setup plan for a single owner approval plus a situation map of which skills apply. Read-only. | portable | Source author not declared; snapshot maintained by Rogemar | [SKILL.md](plugins/rogemar-agent-toolkit/skills/project-readiness/SKILL.md) | Not declared in snapshot; review before redistribution |
| [`reference-design-contract`](plugins/rogemar-agent-toolkit/skills/reference-design-contract/SKILL.md) | Turn screenshots, URLs, product notes and visual references into an evidence-based reusable design contract and implementation handoff. Use when a prototype, deck or redesign needs a consistent visual direction across artifacts or builders. | portable | Rogemar; upstream notices preserved | [SKILL.md](plugins/rogemar-agent-toolkit/skills/reference-design-contract/SKILL.md); [upstream](https://github.com/digitalpilipinas/open-design) | Evidence: `LICENSE.txt`, `LICENSE.appllama.txt`; Apache-2.0 primary notice; Appllama adaptation: MIT |
| [`research-synthesizer`](plugins/rogemar-agent-toolkit/skills/research-synthesizer/SKILL.md) | Answer questions using only the given documents, files or messages and cite the evidence. Sources include repository docs, Notion, Drive or Slack content, internal notes, product specs, manuals and local files. Also use for deep research, competitive analysis, current facts, cited summaries, decision memos, source extraction or multi-source answers that separate evidence from inference and recommendations. Not for project-fit build or adopt verdicts (empirical-research). | portable | Source author not declared; snapshot maintained by Rogemar | [SKILL.md](plugins/rogemar-agent-toolkit/skills/research-synthesizer/SKILL.md) | Not declared in snapshot; review before redistribution |
| [`run-agent-lanes`](plugins/rogemar-agent-toolkit/skills/run-agent-lanes/SKILL.md) | Run several coding agents or sessions as lanes under one lead. Use before writing an order to another agent, when a lane finishes, stalls, is paused or changes agent, and whenever two or more agents (Claude, Codex, Gemini, managed terminals) work on the same project, even if nobody says "lanes". Not for one agent using its own sub-agents on one task (use integrated-workflow or forge-swarm). | portable | Rogemar | [SKILL.md](plugins/rogemar-agent-toolkit/skills/run-agent-lanes/SKILL.md) | Not declared in snapshot; review before redistribution |
| [`screenshot`](plugins/rogemar-agent-toolkit/skills/screenshot/SKILL.md) | Use when the user explicitly asks for a desktop or system screenshot (full screen, specific app or window, or a pixel region), or when tool-specific capture capabilities are unavailable and an OS-level capture is needed. | portable | Source author not declared; snapshot maintained by Rogemar | [SKILL.md](plugins/rogemar-agent-toolkit/skills/screenshot/SKILL.md) | Evidence: `LICENSE.txt`; review terms before redistribution |
| [`security-best-practices`](plugins/rogemar-agent-toolkit/skills/security-best-practices/SKILL.md) | Perform language and framework specific security best-practice reviews and suggest improvements. Trigger only when the user explicitly requests security best practices guidance, a security review/report, or secure-by-default coding help. Trigger only for supported languages (python, javascript/typescript, go). Do not trigger for general code review, debugging, or non-security tasks. | portable | Source author not declared; snapshot maintained by Rogemar | [SKILL.md](plugins/rogemar-agent-toolkit/skills/security-best-practices/SKILL.md) | Evidence: `LICENSE.txt`; review terms before redistribution |
| [`seo-content-strategy`](plugins/rogemar-agent-toolkit/skills/seo-content-strategy/SKILL.md) | SEO Content Strategy moved to article-creator-2. Use this name only when explicitly requested. | portable | Source author not declared; snapshot maintained by Rogemar | [SKILL.md](plugins/rogemar-agent-toolkit/skills/seo-content-strategy/SKILL.md) | Not declared in snapshot; review before redistribution |
| [`shadcn`](plugins/rogemar-agent-toolkit/skills/shadcn/SKILL.md) | Work with existing shadcn web components or an explicit shadcn setup request, using the project's installed primitives, tokens and customized source. Applies to shadcn configuration and component implementation; not native mobile UI. | portable | shadcn; adapted by Rogemar Agent Toolkit | [SKILL.md](plugins/rogemar-agent-toolkit/skills/shadcn/SKILL.md); [upstream](https://github.com/shadcn-ui/ui) | Evidence: `LICENSE.txt`; review terms before redistribution |
| [`social-content-factory`](plugins/rogemar-agent-toolkit/skills/social-content-factory/SKILL.md) | Use when repurposing long-form content, launch notes, articles, docs, transcripts, or product updates into social posts, LinkedIn copy, tweets, Instagram captions, carousel scripts, or short campaign calendars. | portable | Source author not declared; snapshot maintained by Rogemar | [SKILL.md](plugins/rogemar-agent-toolkit/skills/social-content-factory/SKILL.md) | Not declared in snapshot; review before redistribution |
| [`speech`](plugins/rogemar-agent-toolkit/skills/speech/SKILL.md) | Use when the user asks for text-to-speech narration or voiceover, accessibility reads, audio prompts, or batch speech generation via the OpenAI Audio API; run the bundled CLI (`scripts/text_to_speech.py`) with built-in voices and require `OPENAI_API_KEY` for live calls. Custom voice creation is out of scope. | portable | Source author not declared; snapshot maintained by Rogemar | [SKILL.md](plugins/rogemar-agent-toolkit/skills/speech/SKILL.md) | Evidence: `LICENSE.txt`; review terms before redistribution |
| [`spm-build-analysis`](plugins/rogemar-agent-toolkit/skills/spm-build-analysis/SKILL.md) | Explicit-only specialist entered via xcode-build-orchestrator (or direct request). Analyze Swift Package Manager dependencies, package plugins, module variants, and CI-oriented build overhead that slow Xcode builds. | portable | Source author not declared; snapshot maintained by Rogemar | [SKILL.md](plugins/rogemar-agent-toolkit/skills/spm-build-analysis/SKILL.md); [upstream](https://github.com/AvdLee/Xcode-Build-Optimization-Agent-Skill) | Evidence: `upstream-notices/LICENSE`; review terms before redistribution |
| [`statechart-verification`](plugins/rogemar-agent-toolkit/skills/statechart-verification/SKILL.md) | Draw how any system moves between states, such as a product flow, a protocol, or a service, as a Mermaid statechart from a TLA+ model. Each bug is a numbered path with blue borders to a state that breaks a rule. Use for $statechart-verification, to show a bug as a path through states, or to turn an agreed chart into a TLA+ skeleton. | portable | Source author not declared; snapshot maintained by Rogemar | [SKILL.md](plugins/rogemar-agent-toolkit/skills/statechart-verification/SKILL.md); [upstream](https://github.com/cursor/plugins) | Evidence: `LICENSE.txt`; review terms before redistribution |
| [`supabase`](plugins/rogemar-agent-toolkit/skills/supabase/SKILL.md) | Connector-independent Supabase skill and CLI/documentation fallback. Use when the namespaced Supabase plugin or its live tools are unavailable or unauthenticated, when the user explicitly requests the local skill/CLI route, or when declarative-schema guidance is required. Prefer the installed Supabase plugin when it is healthy. | portable | supabase | [SKILL.md](plugins/rogemar-agent-toolkit/skills/supabase/SKILL.md); [upstream](https://github.com/supabase/agent-skills) | Not declared in snapshot; review before redistribution |
| [`supabase-guardian`](plugins/rogemar-agent-toolkit/skills/supabase-guardian/SKILL.md) | Use for any project with Supabase work involving RLS audits, migrations, SECURITY DEFINER RPCs, storage policies, auth/session handling, database functions, logs, or sensitive state where client-supplied identity, permissions, counters, rewards, tiers, credits, or ownership must not be trusted. | portable | Source author not declared; snapshot maintained by Rogemar | [SKILL.md](plugins/rogemar-agent-toolkit/skills/supabase-guardian/SKILL.md) | Not declared in snapshot; review before redistribution |
| [`swift-concurrency`](plugins/rogemar-agent-toolkit/skills/swift-concurrency/SKILL.md) | Diagnose Swift Concurrency issues, refactor callback-based code to async/await, and guide Swift 6 migration when working with tasks, actors, @MainActor, Sendable, data races, thread safety, or concurrency-related compiler and linter warnings. | portable | Source author not declared; snapshot maintained by Rogemar | [SKILL.md](plugins/rogemar-agent-toolkit/skills/swift-concurrency/SKILL.md); [upstream](https://github.com/AvdLee/Swift-Concurrency-Agent-Skill) | Evidence: `upstream-notices/LICENSE`; review terms before redistribution |
| [`swift-concurrency-pro`](plugins/rogemar-agent-toolkit/skills/swift-concurrency-pro/SKILL.md) | Review only. Reviews Swift code for concurrency correctness, modern API usage, and common async/await pitfalls. Use when reviewing Swift concurrency code; use swift-concurrency for implementation, migration, or diagnostics. | portable | Paul Hudson | [SKILL.md](plugins/rogemar-agent-toolkit/skills/swift-concurrency-pro/SKILL.md); [upstream](https://github.com/twostraws/Swift-Concurrency-Agent-Skill) | Evidence: `upstream-notices/LICENSE`; review terms before redistribution |
| [`swift-testing-pro`](plugins/rogemar-agent-toolkit/skills/swift-testing-pro/SKILL.md) | Writes, reviews, and improves Swift Testing code using modern APIs and best practices. Use when reading, writing, or reviewing projects that use Swift Testing. | portable | Paul Hudson | [SKILL.md](plugins/rogemar-agent-toolkit/skills/swift-testing-pro/SKILL.md); [upstream](https://github.com/twostraws/Swift-Testing-Agent-Skill) | Evidence: `upstream-notices/LICENSE`; review terms before redistribution |
| [`swiftdata-pro`](plugins/rogemar-agent-toolkit/skills/swiftdata-pro/SKILL.md) | Writes, reviews, and improves SwiftData code using modern APIs and best practices. Use when reading, writing, or reviewing projects that use SwiftData. | portable | Paul Hudson | [SKILL.md](plugins/rogemar-agent-toolkit/skills/swiftdata-pro/SKILL.md); [upstream](https://github.com/twostraws/SwiftData-Agent-Skill) | Evidence: `upstream-notices/LICENSE`; review terms before redistribution |
| [`swiftui-expert-skill`](plugins/rogemar-agent-toolkit/skills/swiftui-expert-skill/SKILL.md) | Use when writing, reviewing, or refactoring SwiftUI code for iOS or macOS, including state and `@Observable` data flow, view composition, resizable layouts, safe areas, display scale, performance, lists, environment, localization, animation, Liquid Glass, and API migration. Also use for iPhone Duo, foldable, or large-display layouts (`NavigationSplitView` on large displays, iPhone tab sidebar, two-column reflow, foldable grids, `ArrangementView`, `ReservedRegion`), hinge effects, vertical bars, `@State` initialization or synthesized-property diagnostics, `@ContentBuilder` ambiguity, `reorderable` drag/drop, custom `AsyncImage` `URLSession`, swipe actions outside List, item-bound `alert`/`confirmationDialog`, `ToolbarOverflowMenu`, `AnimatableValues`, Document APIs (`Document`/`DocumentReader`), and Instruments `.trace` capture or analysis. | portable | Source author not declared; snapshot maintained by Rogemar | [SKILL.md](plugins/rogemar-agent-toolkit/skills/swiftui-expert-skill/SKILL.md); [upstream](https://github.com/AvdLee/SwiftUI-Agent-Skill) | Evidence: `upstream-notices/LICENSE`; review terms before redistribution |
| [`swiftui-pro`](plugins/rogemar-agent-toolkit/skills/swiftui-pro/SKILL.md) | Comprehensively reviews SwiftUI code for best practices on modern APIs, maintainability, and performance. Use when reading, writing, or reviewing SwiftUI projects. | portable | Paul Hudson | [SKILL.md](plugins/rogemar-agent-toolkit/skills/swiftui-pro/SKILL.md); [upstream](https://github.com/twostraws/SwiftUI-Agent-Skill) | Evidence: `upstream-notices/LICENSE`; review terms before redistribution |
| [`test-architecture-engineer`](plugins/rogemar-agent-toolkit/skills/test-architecture-engineer/SKILL.md) | Use when designing or reviewing a test strategy for a feature, PR, sprint, bug fix, migration, or release. Routes work between unit, integration, contract, E2E, visual regression, accessibility, native emulator/device, smoke, and flaky-test diagnosis based on risk. | portable | Source author not declared; snapshot maintained by Rogemar | [SKILL.md](plugins/rogemar-agent-toolkit/skills/test-architecture-engineer/SKILL.md) | Not declared in snapshot; review before redistribution |
| [`transcribe`](plugins/rogemar-agent-toolkit/skills/transcribe/SKILL.md) | Transcribe audio files to text with optional diarization and known-speaker hints. Use when a user asks to transcribe speech from audio/video, extract text from recordings, or label speakers in interviews or meetings. | portable | Source author not declared; snapshot maintained by Rogemar | [SKILL.md](plugins/rogemar-agent-toolkit/skills/transcribe/SKILL.md) | Evidence: `LICENSE.txt`; review terms before redistribution |
| [`universal-forge`](plugins/rogemar-agent-toolkit/skills/universal-forge/SKILL.md) | Apply shared Forge engineering methods across agent harnesses using their own models, skills, tools, and sub-agents. Use for substantive engineering outside a specialized Codex, Cursor, or Claude route, or when Universal Forge is explicitly requested. | portable | Source author not declared; snapshot maintained by Rogemar | [SKILL.md](plugins/rogemar-agent-toolkit/skills/universal-forge/SKILL.md) | Evidence: `LICENSE.txt`; review terms before redistribution |
| [`universal-plan-model-router`](plugins/rogemar-agent-toolkit/skills/universal-plan-model-router/SKILL.md) | Qualify task and role profiles using the current harness's native models and controls. Use internally with Universal Forge, or as the Cursor Forge and Claude Forge fallback, or for portable plan routing. Keep native defaults when model selection is unavailable. | portable | Source author not declared; snapshot maintained by Rogemar | [SKILL.md](plugins/rogemar-agent-toolkit/skills/universal-plan-model-router/SKILL.md) | Not declared in snapshot; review before redistribution |
| [`ux-flow-architect`](plugins/rogemar-agent-toolkit/skills/ux-flow-architect/SKILL.md) | Use for UX architecture across apps and websites involving user journeys, onboarding, navigation, information architecture, core task flows, permission flows, subscription gates, empty states, recovery paths, and reducing friction across desktop and mobile workflows. | portable | Original snapshot author not declared; selected methods adapted from Appllama | [SKILL.md](plugins/rogemar-agent-toolkit/skills/ux-flow-architect/SKILL.md) | Evidence: `LICENSE.appllama.txt`; Appllama adaptation: MIT; original snapshot license not declared; other listed notices retain their terms |
| [`vector-asset-pipeline`](plugins/rogemar-agent-toolkit/skills/vector-asset-pipeline/SKILL.md) | Use for SVG, icon, logo, vector illustration, symbol, map marker, app icon source, themable vector asset, density variant, export pipeline, optimization, accessibility, provenance, and render verification work. | portable | Source author not declared; snapshot maintained by Rogemar | [SKILL.md](plugins/rogemar-agent-toolkit/skills/vector-asset-pipeline/SKILL.md) | Not declared in snapshot; review before redistribution |
| [`vercel-deploy`](plugins/rogemar-agent-toolkit/skills/vercel-deploy/SKILL.md) | Deploy applications and websites to Vercel using the bundled `scripts/deploy.sh` claimable-preview flow. Use for deployments and previews only when the project already uses Vercel or the owner asks for Vercel. | portable | Vercel | [SKILL.md](plugins/rogemar-agent-toolkit/skills/vercel-deploy/SKILL.md); [upstream](https://github.com/vercel-labs/agent-skills) | Evidence: `LICENSE.txt`; review terms before redistribution |
| [`visual-qa`](plugins/rogemar-agent-toolkit/skills/visual-qa/SKILL.md) | Use for visual QA of web or mobile interfaces, screenshot review, small-screen checks, safe areas, responsive layouts, dark and light theme validation, export/share-card framing, typography readability, spacing, touch targets, visual hierarchy, and product-specific polish. | portable | Original snapshot author not declared; selected methods adapted from Emil Kowalski | [SKILL.md](plugins/rogemar-agent-toolkit/skills/visual-qa/SKILL.md) | Evidence: `references/LICENSE.emilkowalski.txt`; Emil Kowalski adaptation: MIT; original snapshot license not declared |
| [`workflow-orchestrator`](plugins/rogemar-agent-toolkit/skills/workflow-orchestrator/SKILL.md) | Use for non-trivial coding work that spans brainstorming, research, planning, UX or system design, implementation, debugging, review, testing, release, or monitoring and needs the smallest effective capability set, explicit handoffs, risk-based validation, and honest evidence reporting. | portable | Source author not declared; snapshot maintained by Rogemar | [SKILL.md](plugins/rogemar-agent-toolkit/skills/workflow-orchestrator/SKILL.md) | Not declared in snapshot; review before redistribution |
| [`xcode-build-benchmark`](plugins/rogemar-agent-toolkit/skills/xcode-build-benchmark/SKILL.md) | Benchmark Xcode clean and incremental builds with repeatable inputs, timing summaries, and timestamped `.build-benchmark/` artifacts. Use when a developer wants a baseline, wants to compare before and after changes, asks to measure build performance, mentions build times, build duration, how long builds take, or wants to know if builds got faster or slower. | portable | Source author not declared; snapshot maintained by Rogemar | [SKILL.md](plugins/rogemar-agent-toolkit/skills/xcode-build-benchmark/SKILL.md); [upstream](https://github.com/AvdLee/Xcode-Build-Optimization-Agent-Skill) | Evidence: `upstream-notices/LICENSE`; review terms before redistribution |
| [`xcode-build-fixer`](plugins/rogemar-agent-toolkit/skills/xcode-build-fixer/SKILL.md) | Apply approved Xcode build speed optimizations, then re-benchmark to verify improvement. Use after an approved optimization plan from xcode-build-orchestrator or a directly requested build analysis skill (xcode-compilation-analyzer, xcode-project-analyzer, or spm-build-analysis) for build setting changes, script phase guards, source-level compile-time optimizations, or SPM restructuring. Not for ordinary compile errors; compile errors: bug-triage. | portable | Source author not declared; snapshot maintained by Rogemar | [SKILL.md](plugins/rogemar-agent-toolkit/skills/xcode-build-fixer/SKILL.md); [upstream](https://github.com/AvdLee/Xcode-Build-Optimization-Agent-Skill) | Evidence: `upstream-notices/LICENSE`; review terms before redistribution |
| [`xcode-build-orchestrator`](plugins/rogemar-agent-toolkit/skills/xcode-build-orchestrator/SKILL.md) | Coordinate evidence-based Xcode build speed analysis as a specialist under the existing workflow owner, reusing approved scope and dispatch. Single entry for slow Xcode clean or incremental builds, slow Swift file compilation, type-checking warnings or errors, warn-long-function-bodies output, long CompileSwiftSources or SwiftEmitModule tasks, project build settings, schemes, target dependencies, run script phases, parallelization, module maps and DEFINES_MODULE, Swift Package Manager (SPM) slowness, package resolution time, build plugin overhead, duplicate module builds, circular or oversized modules, and modularization best practices. Ordinary compile errors use bug-triage; Swift type-checking errors stay with compile analysis. | portable | Source author not declared; snapshot maintained by Rogemar | [SKILL.md](plugins/rogemar-agent-toolkit/skills/xcode-build-orchestrator/SKILL.md); [upstream](https://github.com/AvdLee/Xcode-Build-Optimization-Agent-Skill) | Evidence: `upstream-notices/LICENSE`; review terms before redistribution |
| [`xcode-compilation-analyzer`](plugins/rogemar-agent-toolkit/skills/xcode-compilation-analyzer/SKILL.md) | Explicit-only specialist entered via xcode-build-orchestrator (or direct request). Analyze Swift and mixed-language compile hotspots using build timing summaries and Swift frontend diagnostics, then produce a recommend-first source-level optimization plan. | portable | Source author not declared; snapshot maintained by Rogemar | [SKILL.md](plugins/rogemar-agent-toolkit/skills/xcode-compilation-analyzer/SKILL.md); [upstream](https://github.com/AvdLee/Xcode-Build-Optimization-Agent-Skill) | Evidence: `upstream-notices/LICENSE`; review terms before redistribution |
| [`xcode-project-analyzer`](plugins/rogemar-agent-toolkit/skills/xcode-project-analyzer/SKILL.md) | Explicit-only specialist entered via xcode-build-orchestrator (or direct request). Audit Xcode project configuration, build settings, scheme behavior, and script phases to find build-time improvements with explicit approval gates. | portable | Source author not declared; snapshot maintained by Rogemar | [SKILL.md](plugins/rogemar-agent-toolkit/skills/xcode-project-analyzer/SKILL.md); [upstream](https://github.com/AvdLee/Xcode-Build-Optimization-Agent-Skill) | Evidence: `upstream-notices/LICENSE`; review terms before redistribution |

### Pack dependencies

These are the external skills, providers, runtimes and resource libraries referenced by pack selection. Names and installation routes describe the catalog; they do not prove availability in a fresh environment. The external groups below retain separately observed runtime inventories.

| Dependency | Kind / declared targets | Purpose and members or resources | Source, install and activation |
| --- | --- | --- | --- |
| <a id="dependency-android-toolchain"></a>**`android-toolchain`** | toolchain<br>All declared harnesses | JDK/Android SDK plus device or accelerated emulator for runtime checks. | —<br>Install: `Use the project-supported JDK and Android SDK; provision a device or compatible emulator.`<br>Declared dependency; verify installed, exposed and authenticated only when the task needs it. |
| <a id="dependency-argent"></a>**`argent`** | skills-and-runtime<br>All declared harnesses | The pinned skill family supplies workflow methods; live device operations require Argent and platform tools.<br>`argent-create-e2e`<br>`argent-lens`<br>`argent-metro-debugger`<br>`argent-profiler`<br>`argent-targets`<br>`argent-ui-testing` | [Repository](https://github.com/software-mansion/argent)<br>Install: `npx @swmansion/argent@latest init -y`<br>Declared dependency; verify installed, exposed and authenticated only when the task needs it. |
| <a id="dependency-browser-control"></a>**`browser-control`** | runtime<br>All declared harnesses | An exposed browser driver or project-native browser test runner. | —<br>Install: `Use the existing harness browser control or repository-supported Playwright. Argent is optional for its supported runtimes.`<br>Declared dependency; verify installed, exposed and authenticated only when the task needs it. |
| <a id="dependency-coderabbit"></a>**`coderabbit`** | review-provider<br>All declared harnesses | Independent provider review; do not replace or rename its own workflow.<br>Members: [coderabbit-skills](#external-coderabbit-skills) | [Repository](https://github.com/coderabbitai/skills)<br>Install: `Install the CodeRabbit integration supported by the active harness.`<br>Declared dependency; verify installed, exposed and authenticated only when the task needs it. |
| <a id="dependency-codex-security"></a>**`codex-security`** | review-provider<br>codex | Optional Codex Security app; distinct from portable security review. | —<br>Install: `Install Codex Security from the active Codex marketplace.`<br>Declared dependency; verify installed, exposed and authenticated only when the task needs it. |
| <a id="dependency-convex"></a>**`convex`** | native-plugin<br>All declared harnesses | Choose one maintained Convex family; cached versions are not separate workflow owners.<br>Members: [convex-personal-skills](#external-convex-personal-skills) | —<br>Install: `Install the current official Convex integration for the active harness.`<br>Declared dependency; verify installed, exposed and authenticated only when the task needs it. |
| <a id="dependency-diagram-design"></a>**`diagram-design`** | native-plugin<br>agent-skills, codex, cursor, claude, droid, gemini | Optional upstream-owned specialist for polished explanatory diagrams and source-faithful redraws; not vendored in the toolkit.<br>[Integration contract](plugins/rogemar-agent-toolkit/skills/vector-asset-pipeline/references/diagram-design.md) | [Repository](https://github.com/cathrynlavery/diagram-design)<br>Install: `Prefer the upstream native plugin where supported; otherwise install its unmodified Agent Skill through the upstream standalone route. See docs/installation.md#diagram-design.`<br>Conditional. Verify a single upstream installation in the receiving environment; toolkit installation does not register or update its native plugin.<br>2.6.292 reviewed source |
| <a id="dependency-expo"></a>**`expo`** | skills<br>All declared harnesses | Expo methods do not inherently require an MCP; native runs need the matching build/device toolchain.<br><details><summary>24 members</summary><code>expo-migrate-module</code><br><code>eas-app-stores</code><br><code>eas-hosting</code><br><code>eas-observe</code><br><code>eas-simulator</code><br><code>eas-update-insights</code><br><code>eas-update</code><br><code>eas-workflows</code><br><code>expo-animation</code><br><code>expo-app-clip</code><br><code>expo-brownfield</code><br><code>expo-data-fetching</code><br><code>expo-design-system</code><br><code>expo-dev-client</code><br><code>expo-dom</code><br><code>expo-examples</code><br><code>expo-module</code><br><code>expo-native-ui</code><br><code>expo-overview</code><br><code>expo-project-structure</code><br><code>expo-router</code><br><code>expo-ui</code><br><code>expo-upgrade</code><br><code>expo-web-to-native</code></details><br>codex-expo-run-actions remains owned by the Codex Expo plugin | [Repository](https://github.com/expo/skills)<br>Install: `npx skills@latest add expo/skills --skill expo-migrate-module eas-app-stores eas-hosting eas-observe eas-simulator eas-update-insights eas-update eas-workflows expo-animation expo-app-clip expo-brownfield expo-data-fetching expo-design-system expo-dev-client expo-dom expo-examples expo-module expo-native-ui expo-overview expo-project-structure expo-router expo-ui expo-upgrade expo-web-to-native`<br>codex: `codex plugin add expo@openai-curated`<br>claude: `claude plugin install expo@claude-plugins-official`<br>Declared dependency; verify installed, exposed and authenticated only when the task needs it. Feedback or transcript submission requires an explicit owner request and authorized data scope.<br>Skill membership verified from the pinned Git source on 2026-12-29. |
| <a id="dependency-external-providers"></a>**`external-providers`** | runtime<br>codex | Optional independent execution within supplied scope; provider identity/credits stay native. | —<br>Install: `Configure only explicitly requested provider CLIs.`<br>Declared dependency; verify installed, exposed and authenticated only when the task needs it. |
| <a id="dependency-formal-verification-toolchain"></a>**`formal-verification-toolchain`** | runtime<br>All declared harnesses | Optional Java/TLC checking and Pele/resvg rendering; no runtime binaries are vendored. | [Repository](https://github.com/tlaplus/tlaplus)<br>Install: `Use existing dependencies or authorized preparation in statechart-verification/references/dependencies.md.`<br>Only for selected checking/rendering; no automatic installation by default. |
| <a id="dependency-hosting-clis"></a>**`hosting-clis`** | runtime<br>All declared harnesses | Deploy only to the requested provider with explicit task authority and credentials. | —<br>Install: `Use the selected provider official CLI or surfaced connector; do not install all hosts.`<br>Declared dependency; verify installed, exposed and authenticated only when the task needs it. |
| <a id="dependency-ios-toolchain"></a>**`ios-toolchain`** | toolchain<br>All declared harnesses | Xcode, SDK and simulator/device capability. Linux/cloud can use source analysis or an explicitly configured remote Mac. | —<br>Install: `Install and configure the project-supported Xcode and iOS runtime on macOS.`<br>Declared dependency; verify installed, exposed and authenticated only when the task needs it. |
| <a id="dependency-opendesign-library"></a>**`opendesign-library`** | resources<br>All declared harnesses | Preserve complete template/style/craft directories as optional on-demand resources.<br>Resource paths: `design-templates`<br>`design-systems`<br>`craft`<br>`LICENSE`<br>Pinned resource counts: templates: 114, design_systems: 152, craft: 11 | [Repository](https://github.com/digitalpilipinas/open-design)<br>Pinned commit: `ff2cc80f336f94786128113eddbbb9e3719fecc8`<br>Install: `python3 scripts/toolkit.py resources --source <pinned-open-design-checkout> --destination <library-directory>`<br>Declared dependency; verify installed, exposed and authenticated only when the task needs it. |
| <a id="dependency-opendesign-runtime"></a>**`opendesign-runtime`** | application<br>All declared harnesses | Full Import/Create/Export/Share/Deploy/Refine/Extend workflow; native application remains the execution owner.<br>source: Node.js 24+, pnpm and native build tools; run the pinned source build before its CLI<br>native_modules: better-sqlite3, node-pty<br>media: FFmpeg, hyperframes 0.8.1<br>generation: supported agent CLI/provider, configured by operator<br>desktop_exports: Electron renderer required for PDF/image/PPTX; bare daemon returns unsupported<br>headless: HTML/project CLI support; MCP bridge is only its published tool subset<br>cloud: No agent CLI or credentials are included by the Docker image; mount optional templates separately. | [Repository](https://github.com/digitalpilipinas/open-design)<br>Pinned commit: `ff2cc80f336f94786128113eddbbb9e3719fecc8`<br>Install: `Install OpenDesign or build the pinned source according to its README; configure the opendesign adapter.`<br>Declared dependency; verify installed, exposed and authenticated only when the task needs it. |
| <a id="dependency-ponytail"></a>**`ponytail`** | skills<br>All declared harnesses | Optional minimality methods for Integrated Workflow: challenge speculative work and review for unnecessary complexity. Not a correctness, security or merge gate.<br>Members: [ponytail](#external-ponytail)<br>[Integration contract](plugins/rogemar-agent-toolkit/skills/integrated-workflow/references/supporting-methods.md) | [Repository](https://github.com/DietrichGebert/ponytail)<br>Install: `npx skills add DietrichGebert/ponytail --skill ponytail ponytail-review ponytail-audit ponytail-debt ponytail-gain ponytail-help`<br>Optional; use only when installed and useful through the current minimality owner. No mode persists across tasks and no hook is installed by the toolkit.<br>5.4.0 at the pinned upstream commit |
| <a id="dependency-pstack"></a>**`pstack`** | native-plugin<br>cursor | Complete Cursor-native engineering workflow.<br>Members: [pstack](#external-pstack) | [Repository](https://github.com/cursor/plugins/tree/main/pstack)<br>Install: `/add-plugin pstack`<br>Declared dependency; verify installed, exposed and authenticated only when the task needs it. |
| <a id="dependency-supabase"></a>**`supabase`** | skills-and-runtime<br>All declared harnesses | Portable SQL methods; CLI/MCP and account access only for requested live actions. | [Repository](https://github.com/supabase/agent-skills)<br>Install: `npx skills add supabase/agent-skills`<br>Declared dependency; verify installed, exposed and authenticated only when the task needs it. |
| <a id="dependency-unlazy"></a>**`unlazy`** | skills<br>All declared harnesses | Optional runnable completion gates through First-Time-Right Delivery; reuse the programme acceptance record.<br>Members: [unlazy](#external-unlazy)<br>[Integration contract](plugins/rogemar-agent-toolkit/skills/first-time-right-delivery/references/unlazy.md) | [Repository](https://github.com/Leonxlnx/unlazy)<br>Install: `npx skills add Leonxlnx/unlazy`<br>Optional; use only when selected and installed. Node 16+ for the checker; no MCP required. No automatic hook installation.<br>2.0.0 local installation<br>2.1 source documentation checked 2026-09-07; no upgrade performed or tagged release asserted. |

### External and runtime-managed skill groups

These are audited skill names and runtime families, not additional toolkit installs or a certification of harness support. Families can overlap; cached versions, source-only descriptors and credentials are not copied by the portable installer.

| Skill group and members | Purpose | Author / status | License / redistribution | Canonical source and latest install |
| --- | --- | --- | --- | --- |
| <a id="external-antigravity-builtins"></a>**`antigravity-builtins`**<br>`agy-customizations`<br>`antigravity-guide`<br>`generative_ui`<br>`migrate-workflows`<br>`permissioned-github` | Antigravity first-party guidance, customization, workflow migration, generative UI, and permissioned GitHub skills. | Google Antigravity<br>audit-observed; duplicated across CLI and IDE surfaces | Runtime-owned; verify Google terms<br>Runtime-managed; not vendored | No public repository declared; `Install the Antigravity CLI or IDE runtime`<br>Catalog observation covers the CLI, IDE, and built-in Antigravity surfaces without copying provider files. |
| <a id="external-argent-skills"></a>**`argent-skills`**<br>`argent-create-e2e`<br>`argent-lens`<br>`argent-metro-debugger`<br>`argent-profiler`<br>`argent-targets`<br>`argent-ui-testing` | Mobile, TV, browser, flow, profiling, screenshot, and debugging workflows from Argent. | Software Mansion<br>external-plugin | Not declared locally; verify Software Mansion terms<br>External install; not vendored | [repository](https://github.com/software-mansion/argent); `npx @swmansion/argent@latest init --local` |
| <a id="external-coderabbit-skills"></a>**`coderabbit-skills`**<br>`coderabbit-autofix`<br>`coderabbit-config`<br>`coderabbit-review`<br>`coderabbit-secure` | CodeRabbit review, guarded fixes, setup and security triage. | CodeRabbit<br>external-plugin | Not declared locally; verify CodeRabbit terms<br>External install; not vendored | [repository](https://github.com/coderabbitai/skills); `npx skills add coderabbitai/skills --skill coderabbit-review coderabbit-autofix`<br>Only coderabbit-review and coderabbit-autofix are in the install plan. Configuration and security triage require separate selection. |
| <a id="external-codex-plugin-skill-members"></a>**`codex-plugin-skill-members`**<br><details><summary>67 members</summary><code>agent-collaboration-for-codex:agent-collaboration</code><br><code>app-69ea4ed2cf7c8191b742ef3622479ddd:Search</code><br><code>app-6a330a7730c081919892632d5baaec58:build-checklist</code><br><code>app-6a330a7730c081919892632d5baaec58:build-onboard</code><br><code>app-6a330a7730c081919892632d5baaec58:build-prd</code><br><code>app-6a330a7730c081919892632d5baaec58:build-project</code><br><code>app-6a330a7730c081919892632d5baaec58:build-scope</code><br><code>app-6a330a7730c081919892632d5baaec58:build-spec</code><br><code>app-6a330a7730c081919892632d5baaec58:find-hackathon</code><br><code>app-6a330a7730c081919892632d5baaec58:hackathon-map</code><br><code>app-6a330a7730c081919892632d5baaec58:prepare-submission</code><br><code>app-6a330a7730c081919892632d5baaec58:resources</code><br><code>app-6a330a7730c081919892632d5baaec58:review-hackathon-rules</code><br><code>app-6a330a7730c081919892632d5baaec58:start-hackathon</code><br><code>app-6a330a7730c081919892632d5baaec58:submit-project</code><br><code>build-mcp-apps:build-mcp-apps</code><br><code>build-mcp-apps:use-alpic</code><br><code>coderabbit:coderabbit-review</code><br><code>convex:add</code><br><code>convex:agent</code><br><code>convex:auth</code><br><code>convex:billing</code><br><code>convex:check-updates</code><br><code>convex:convex-authz</code><br><code>convex:convex-expert</code><br><code>convex:convex-reviewer</code><br><code>convex:crons</code><br><code>convex:domains</code><br><code>convex:env</code><br><code>convex:improve-convex-plugin</code><br><code>convex:labs-quickstart</code><br><code>convex:migrate</code><br><code>convex:quickstart</code><br><code>convex:quickstart-improve</code><br><code>convex:seed</code><br><code>convex:test</code><br><code>convex:workflow</code><br><code>deep-research-work:deep-research</code><br><code>documents:documents</code><br><code>google-drive:google-docs</code><br><code>google-drive:google-drive</code><br><code>google-drive:google-drive-comments</code><br><code>google-drive:google-sheets</code><br><code>google-drive:google-slides</code><br><code>grok-supervisor-for-codex:grok-supervisor</code><br><code>junie-supervisor-for-codex:junie-supervisor</code><br><code>pdf:pdf</code><br><code>plugin-management:plugin-management</code><br><code>ponytail:ponytail</code><br><code>ponytail:ponytail-audit</code><br><code>ponytail:ponytail-debt</code><br><code>ponytail:ponytail-gain</code><br><code>ponytail:ponytail-help</code><br><code>ponytail:ponytail-review</code><br><code>presentations:Presentations</code><br><code>sites:sites-building</code><br><code>sites:sites-hosting</code><br><code>spreadsheets:Spreadsheets</code><br><code>spreadsheets:excel-live-control</code><br><code>supabase:supabase</code><br><code>supabase:supabase-postgres-best-practices</code><br><code>template-creator:template-creator</code><br><code>visualize:visualize</code><br><code>webmcp-enable:webmcp-enable</code><br><code>webmcp-kit:implement</code><br><code>webmcp-kit:verify</code><br><code>webmcp:webmcp-site-author</code></details> | Namespaced skills exposed in the audited Codex plugin catalog, including Convex, documents, research, design, Ponytail, WebMCP and provider supervisors. | Mixed plugin publishers<br>audit-observed; execution-unverified | Mixed or not declared locally; verify each owner<br>Names only; skill payloads remain owner-managed | No public repository declared; `Use the owning integration and its supported installation; not copied by this toolkit`<br>Startup-catalog snapshot 2026-09-07; same qualified names across cached versions are collapsed. Names are inventory evidence, not a claim of current authentication or runtime execution. CodeRabbit entries use the current upstream names. Check the installed version before invoking them. |
| <a id="external-codex-router-skills"></a>**`codex-router-skills`**<br>`codex-app-threads`<br>`codex-computer-use`<br>`codex-in-app-browser`<br>`codex-router`<br>`codex-router-media` | Model routing, Codex app threads, computer use, in-app browser, and media integration skills. | duolahypercho<br>audit-observed; external integration<br>version 0.4.0-beta.3 | Not declared in local package metadata; verify upstream<br>Not vendored; follow upstream terms | [repository](https://github.com/duolahypercho/codex-router); `Follow the codex-router repository's documented installation` |
| <a id="external-codex-system-skills"></a>**`codex-system-skills`**<br>`imagegen`<br>`openai-docs`<br>`plugin-creator`<br>`review-agent`<br>`skill-creator`<br>`skill-installer` | Codex-provided system skills and capability-maintenance helpers; availability is controlled by the Codex runtime. | OpenAI<br>runtime-system | Runtime-owned; verify OpenAI terms<br>Runtime-managed; not vendored | [repository](https://github.com/openai/plugins); `Use the current Codex built-in marketplace` |
| <a id="external-codex-with-chatgpt"></a>**`codex-with-chatgpt`**<br>`codex-with-chatgpt` | Separately installed Codex with ChatGPT workspace pairing and planning/review handoff. | External bridge maintainer; source not declared in the local skill descriptor<br>audit-observed; execution-unverified | Mixed or not declared locally; verify each owner<br>Names only; skill payloads remain owner-managed | No public repository declared; `Use the owning integration and its supported installation; not copied by this toolkit`<br>Installed descriptor observed 2026-09-07; requires its native bridge and explicit pairing authority. |
| <a id="external-command-code-runtime"></a>**`command-code-runtime`**<br>`argent-create-e2e`<br>`argent-lens`<br>`argent-metro-debugger`<br>`argent-profiler`<br>`argent-targets`<br>`argent-ui-testing`<br>`code-review-and-quality` | Command Code model/provider routing and shared skill discovery; not an independent portable skill source. | Command Code<br>audit-observed; runtime integration only<br>version 1.38.2 label; package runtime unverified | UNLICENSED (package metadata)<br>Excluded; no redistribution authority | [repository](https://commandcode.ai/docs); `Install Command Code from its supported distribution`<br>The audit found 17 shared skill links (16 Argent skills plus code-review-and-quality). The list maps those Argent links to the six current skill names. The package declares UNLICENSED and no public source repository. |
| <a id="external-convex-personal-skills"></a>**`convex-personal-skills`**<br><details><summary>33 members</summary><code>convex</code><br><code>convex-add</code><br><code>convex-advisor</code><br><code>convex-agent</code><br><code>convex-auth</code><br><code>convex-authz</code><br><code>convex-backup</code><br><code>convex-billing</code><br><code>convex-cost</code><br><code>convex-create-component</code><br><code>convex-crons</code><br><code>convex-deploy-guard</code><br><code>convex-design</code><br><code>convex-docs</code><br><code>convex-domains</code><br><code>convex-env</code><br><code>convex-expert</code><br><code>convex-explain-app</code><br><code>convex-improve-convex-plugin</code><br><code>convex-insights</code><br><code>convex-launch-readiness</code><br><code>convex-migrate</code><br><code>convex-migrate-rehearse</code><br><code>convex-monitor</code><br><code>convex-optimize</code><br><code>convex-quickstart</code><br><code>convex-reviewer</code><br><code>convex-seed</code><br><code>convex-self-heal</code><br><code>convex-sentinel</code><br><code>convex-suggest</code><br><code>convex-test</code><br><code>convex-verify</code></details> | Separately installed Convex operational skill family, including authoring, migration, permissions, testing, cost, deployment and recovery. | Convex integration maintainers; verify each installed source<br>audit-observed; execution-unverified | Mixed or not declared locally; verify each owner<br>Names only; skill payloads remain owner-managed | No public repository declared; `Use the owning integration and its supported installation; not copied by this toolkit`<br>Exact personal-directory names observed 2026-09-07. Do not treat this family and multiple Convex plugin versions as simultaneous owners. |
| <a id="external-cursor-builtins"></a>**`cursor-builtins`**<br><details><summary>25 members</summary><code>automate</code><br><code>autopilot</code><br><code>canvas</code><br><code>create-hook</code><br><code>create-rule</code><br><code>create-skill</code><br><code>create-subagent</code><br><code>deploy-with-vercel</code><br><code>goal</code><br><code>loop</code><br><code>migrate-to-skills</code><br><code>new-repo</code><br><code>onboard</code><br><code>origin</code><br><code>rename-chat</code><br><code>review</code><br><code>review-bugbot</code><br><code>review-security</code><br><code>sdk</code><br><code>share</code><br><code>shell</code><br><code>split-to-prs</code><br><code>statusline</code><br><code>update-cli-config</code><br><code>update-cursor-settings</code></details> | Cursor first-party skills synchronized by the harness, including project setup, review, automation, shell, SDK, and chat workflows. | Cursor<br>audit-observed; activation managed by Cursor | Runtime-owned; verify Cursor terms<br>Runtime-managed; not vendored | [repository](https://github.com/cursor/plugins); `Use the Cursor runtime; built-ins sync through Cursor`<br>Catalog observation captured from a Cursor-managed built-in manifest; runtime-managed and not vendored. |
| <a id="external-cursor-cached-plugins"></a>**`cursor-cached-plugins`**<br><details><summary>31 members</summary><code>appwrite-plugin</code><br><code>browse</code><br><code>browser-use</code><br><code>buildkite</code><br><code>canva</code><br><code>cli-for-agent</code><br><code>cloudflare</code><br><code>coderabbit</code><br><code>context-dev</code><br><code>convex</code><br><code>create-plugin</code><br><code>cursor-sdk</code><br><code>firebase</code><br><code>github</code><br><code>gmail</code><br><code>google-calendar</code><br><code>google-drive</code><br><code>granola</code><br><code>hostinger-connector</code><br><code>link</code><br><code>merge-agent-handler</code><br><code>mobbin</code><br><code>playwright</code><br><code>pr-review-canvas</code><br><code>resend</code><br><code>revenuecat</code><br><code>revenuecat-play-billing</code><br><code>stripe</code><br><code>supabase</code><br><code>webflow</code><br><code>x</code></details> | Additional Cursor marketplace plugin families recorded by the audit; skill payloads remain provider-managed. | Mixed publishers<br>audit-observed; cache present; activation-unverified | Mixed; verify each publisher's terms<br>Not vendored; provider-managed cache | [repository](https://github.com/cursor/plugins); `Use the Cursor plugin marketplace; activation must be verified in Cursor`<br>Cache presence is not proof of enabled or authenticated capability. pstack and cursor-team-kit are listed separately. |
| <a id="external-cursor-team-kit"></a>**`cursor-team-kit`**<br>`check-compiler-errors`<br>`control-cli`<br>`control-ui`<br>`deslop`<br>`fix-ci`<br>`fix-merge-conflicts`<br>`get-pr-comments`<br>`loop-on-ci`<br>`make-pr-easy-to-review`<br>`new-branch-and-pr`<br>`pr-review-canvas`<br>`review-and-ship`<br>`run-smoke-tests`<br>`thermo-nuclear-code-quality-review`<br>`verify-this`<br>`weekly-review`<br>`what-did-i-get-done`<br>`workflow-from-chats` | Cursor team workflows for CI, code review, shipping, control-cli, control-ui, cleanup, reliability, and work summaries. | Cursor<br>audit-observed; cache present; activation-unverified<br>version 1.2.0 | MIT (upstream manifest)<br>Not vendored; Cursor-managed install | [repository](https://github.com/cursor/plugins); `Use the Cursor plugin marketplace and add cursor-team-kit`<br>pstack references this plugin for deslop, control-cli, and control-ui. |
| <a id="external-gemini-config-extras"></a>**`gemini-config-extras`**<br><details><summary>32 members</summary><code>accidental-data-loss-prevention</code><br><code>coderabbit-autofix</code><br><code>bigquery-ai-ml</code><br><code>bigquery-bigframes</code><br><code>bigquery-data-transfer-service</code><br><code>bigquery-graph</code><br><code>bigquery-sql</code><br><code>building-data-apps</code><br><code>coderabbit-review</code><br><code>data-autocleaning</code><br><code>dataform-bigquery</code><br><code>dbt-bigquery</code><br><code>discovering-gcp-data-assets</code><br><code>enforcing-resource-attribution</code><br><code>federate-lakehouse-catalog</code><br><code>gcloud-auth-verification</code><br><code>gcp-composer-troubleshooting</code><br><code>gcp-data-pipelines</code><br><code>gcp-dataflow</code><br><code>gcp-managed-airflow-dag-authoring</code><br><code>gcp-managed-airflow-migrations</code><br><code>gcp-managed-airflow-recommendations</code><br><code>gcp-pipeline-orchestration</code><br><code>gcp-pipeline-resource-provisioning</code><br><code>gcp-spark</code><br><code>gcs-security-assessment</code><br><code>google-cloud-storage-basics</code><br><code>managing-python-dependencies</code><br><code>ml-best-practices</code><br><code>notebook-guidance</code><br><code>skill-repair</code><br><code>codex-primary-runtime</code></details> | Additional Gemini-configured data, GCP, ML, and skill-maintenance workflows not present in the portable tree. | Mixed local and extension authors<br>audit-observed; activation-unverified | Mixed or not declared locally; verify each owner<br>Runtime-managed; not vendored | No public repository declared; `Enable through the Antigravity/Gemini runtime`<br>The audit counted 82 configured directories: 47 overlap the vendored tree and 32 additional runtime names are listed here; three project-local overlays remain excluded. CodeRabbit entries use the current upstream names. Check the installed version before invoking them. |
| <a id="external-gemini-plugin-families"></a>**`gemini-plugin-families`**<br>`android-cli-plugin`<br>`chrome-devtools-plugin`<br>`project-local-extension-family`<br>`firebase`<br>`flutter`<br>`google-antigravity-sdk`<br>`google_maps_platform`<br>`googlecloudtools.datacloud_telemetry`<br>`modern-web-guidance-plugin`<br>`science`<br>`superpowers` | Google, Android, Firebase, Flutter, science, maps, web-guidance, and extension families that supply additional skills. | Mixed publishers; see upstream repository table<br>audit-observed; activation-unverified | Mixed; some manifests have no local license metadata<br>Runtime-managed; not vendored | No public repository declared; `Install and authenticate each plugin through the target Gemini-compatible runtime`<br>The audit counted 11 plugin families and approximately 95 skill files. Unattributed manifests remain provenance-unknown. |
| <a id="external-grok-bundled"></a>**`grok-bundled`**<br><details><summary>22 members</summary><code>build-with-ai</code><br><code>code-review</code><br><code>create-skill</code><br><code>create-workflow</code><br><code>design</code><br><code>docx</code><br><code>execute-plan</code><br><code>game-animation-frames</code><br><code>game-asset-core</code><br><code>game-character-consistency</code><br><code>game-tilesets</code><br><code>game-ui-icons</code><br><code>imagine</code><br><code>implement</code><br><code>pdf</code><br><code>pptx</code><br><code>pr-babysit</code><br><code>resume-claude</code><br><code>resume-codex</code><br><code>resume-cursor</code><br><code>review</code><br><code>skill-design-principles</code></details> | Grok Build's bundled planning, implementation, review, design, document, presentation, and game-asset workflows. | xAI / Grok Build<br>audit-observed; activation-unverified<br>version public-2026-08-20-r2 | Runtime-owned; verify xAI terms<br>Runtime-managed; not vendored | No public repository declared; `Install Grok Build and use its bundled skill runtime`<br>The audit counted 22 bundled skills; only pdf overlaps the portable toolkit. |
| <a id="external-grok-installed-plugin-families"></a>**`grok-installed-plugin-families`**<br>`exa-grok-plugin`<br>`firecrawl-grok-plugin`<br>`plugin-grok`<br>`chrome-devtools-mcp`<br>`cloudflare`<br>`superpowers`<br>`vercel-plugin` | Search, crawling, observability, browser debugging, Cloudflare, Superpowers, and Vercel workflows exposed to Grok Build. | Mixed publishers; see upstream repository table<br>audit-observed; activation-unverified | Mixed; verify each publisher's terms<br>Runtime-managed; not vendored | No public repository declared; `Install each plugin through Grok Build using its author-supported source`<br>The audit counted seven plugin families with 86 direct skill entries and 97 skill files including nested upstream/support files. |
| <a id="external-junie-native"></a>**`junie-native`**<br>`demo-setup`<br>`junie-cli-docs`<br>`junie-native-project-skills` | Junie-native project and CLI guidance skills that remain owned by the Junie runtime. | JetBrains<br>audit-observed; native skill activation-unverified<br>version 2929.5 label; runtime executable unverified | Runtime-owned; verify JetBrains terms<br>Runtime-managed; not vendored | [repository](https://github.com/JetBrains/junie); `Install Junie through JetBrains and verify its CLI skill runtime`<br>The audit recorded shared and project-local Junie skill surfaces; project-specific overlays remain with their owning repositories. |
| <a id="external-ponytail"></a>**`ponytail`**<br>`ponytail`<br>`ponytail-review`<br>`ponytail-audit`<br>`ponytail-debt`<br>`ponytail-gain`<br>`ponytail-help` | Minimality methods: challenge speculative work and review for unnecessary complexity. | DietrichGebert<br>external-git-skill<br>version 5.4.0 | MIT (installed LICENSE and upstream repository)<br>External install; not vendored | [repository](https://github.com/DietrichGebert/ponytail); `npx skills add DietrichGebert/ponytail --skill ponytail ponytail-review ponytail-audit ponytail-debt ponytail-gain ponytail-help`<br>Optional Integrated Workflow minimality methods through the current owner. Not a correctness, security or merge gate. No mode persists across tasks; the toolkit installs no hook. |
| <a id="external-project-local-overlays"></a>**`project-local-overlays`**<br>`project-local-verification-overlays` | Repository-specific Cursor skills that must remain with their owning project policy and validation context. | Project maintainers<br>project-owned; not portable | Owned by each project; verify locally<br>Excluded from this repository | No public repository declared; `Copy or link from the owning project only`<br>Project-specific names, policy, hooks, and validation context stay with their owning repositories and are not copied into this catalog. |
| <a id="external-pstack"></a>**`pstack`**<br><details><summary>50 members</summary><code>architect</code><br><code>arena</code><br><code>automate-me</code><br><code>benchmark-checklist</code><br><code>blast-radius</code><br><code>bro</code><br><code>correct</code><br><code>create-verification-skill</code><br><code>figure-it-out</code><br><code>how</code><br><code>interrogate</code><br><code>maintain-verification-skill</code><br><code>make-bot-ui</code><br><code>no-comments</code><br><code>poteto-mode</code><br><code>principle-attack-the-premise</code><br><code>principle-boundary-discipline</code><br><code>principle-build-the-lever</code><br><code>principle-encode-lessons-in-structure</code><br><code>principle-exhaust-the-design-space</code><br><code>principle-experience-first</code><br><code>principle-explain-the-number</code><br><code>principle-fix-root-causes</code><br><code>principle-foundational-thinking</code><br><code>principle-guard-the-context-window</code><br><code>principle-laziness-protocol</code><br><code>principle-make-operations-idempotent</code><br><code>principle-migrate-callers-then-delete-legacy-apis</code><br><code>principle-minimize-reader-load</code><br><code>principle-model-the-domain</code><br><code>principle-never-block-on-the-human</code><br><code>principle-outcome-oriented-execution</code><br><code>principle-prove-it-works</code><br><code>principle-redesign-from-first-principles</code><br><code>principle-separate-before-serializing-shared-state</code><br><code>principle-sequence-verifiable-units</code><br><code>principle-subtract-before-you-add</code><br><code>principle-test-behavior-not-implementation</code><br><code>principle-type-system-discipline</code><br><code>recall</code><br><code>reflect</code><br><code>setup-pstack</code><br><code>show-me-your-work</code><br><code>swarm</code><br><code>tdd</code><br><code>teach</code><br><code>technical-writing</code><br><code>typescript-best-practices</code><br><code>unslop</code><br><code>why</code></details> | Cursor-native /poteto-mode and /setup-pstack playbooks, principles, quality practices, and companion skills. | Lauren Tan (poteto persona)<br>pinned-source; runtime-unverified<br>version 0.15.9 | MIT (upstream manifest)<br>Not vendored; Cursor-managed install | [repository](https://github.com/cursor/plugins/tree/main/pstack); `/add-plugin pstack`<br>Native Cursor skill sources are installed at the pinned revision. Plugin registration, model controls and tool access require separate runtime evidence. |
| <a id="external-unlazy"></a>**`unlazy`**<br>`unlazy` | Depth-tree execution discipline and gate-based completion checks. | Leonxlnx<br>external-git-skill<br>version 2.0.0 | MIT (installed LICENSE and upstream repository)<br>External install; not vendored | [repository](https://github.com/Leonxlnx/unlazy); `npx skills add Leonxlnx/unlazy`<br>Optional First-Time-Right Delivery completion adapter; Integrated Workflow reuses the same gates. Local 2.0 and upstream 2.1 source commands differ; inspect the installed version. Hooks are never installed automatically. |
| <a id="external-zcode-bundled-skills"></a>**`zcode-bundled-skills`**<br>`android-dev`<br>`computer-use`<br>`control-browser`<br>`diagnosing-commands`<br>`diagnosing-hooks`<br>`diagnosing-mcp`<br>`diagnosing-plugins`<br>`diagnosing-skills`<br>`docx`<br>`ios-dev`<br>`pdf`<br>`pptx`<br>`restore-legacy-sessions`<br>`skill-creator`<br>`web-gui-tester`<br>`xlsx`<br>`zcode-configuration-guide` | ZCode bundled document, device, browser, configuration and diagnostic skill descriptors. | ZCode runtime owner<br>audit-observed; execution-unverified | Mixed or not declared locally; verify each owner<br>Names only; skill payloads remain owner-managed | No public repository declared; `Use the owning integration and its supported installation; not copied by this toolkit`<br>On-disk bundled-source snapshot 2026-09-07; native parser/tool contracts remain ZCode-specific and activation was not tested. |

### Harness and provider runtimes

These runtimes are catalog-audited and remain outside the portable skill archive. Their status is evidence captured during a bounded audit, not a live probe or a promise that a fresh VM or cloud worker has the same installation.

| Runtime | Version / catalog status | Purpose and safe boundary | Author / license | Discovery surface | Documentation |
| --- | --- | --- | --- | --- | --- |
| **`Antigravity / Gemini`** | runtime-managed; version unverified<br>audit-observed; CLI/IDE activation unverified | Gemini-compatible harness with built-in skills, configured skills, and extension plugins. | Google / Antigravity<br>Mixed; verify Google and extension terms | `Antigravity CLI built-ins`<br>`Antigravity IDE built-ins`<br>`Gemini configured skills`<br>`Gemini extension plugins` | No public documentation declared |
| **`Codex Router`** | 0.4.0-beta.3<br>audit-observed; external skill activation unverified | Model-router application and companion skills for Codex threads, browser, computer use, and media. | duolahypercho<br>Not declared in local package metadata; verify upstream | `Codex Router companion-skill repository`<br>`Codex user-skill installation target` | [documentation](https://github.com/duolahypercho/codex-router) |
| **`Command Code`** | 1.38.2 label; runtime version unverified<br>audit-observed; provider integration only | Model/provider routing and shared skill links; no independent redistributable Command Code skill payload was found. | Command Code<br>UNLICENSED (package metadata) | `Command Code provider runtime`<br>`Shared Agent Skills directory` | [documentation](https://commandcode.ai/docs) |
| **`Cursor`** | runtime-managed<br>audit-observed; fresh activation unverified | First-class Cursor harness for project-local Agent Skills, native skills, and marketplace plugins. | Cursor<br>Mixed; verify each runtime/plugin publisher | `Cursor project .agents/skills`<br>`Cursor native skill store`<br>`Cursor plugin marketplace` | [documentation](https://github.com/cursor/plugins) |
| **`Grok Build`** | 1.0.5<br>audit-observed; bundle and plugin activation unverified | Grok's native bundled skills and installed plugin families; credentials and sessions remain provider-owned. | xAI / Grok Build<br>Mixed; verify xAI and plugin publisher terms | `Grok bundled skill runtime`<br>`Grok installed plugin runtime` | No public documentation declared |
| **`JetBrains Junie`** | 2929.5 label; runtime executable unverified<br>audit-observed; native skill activation unverified | Junie CLI/IDE runtime and its native project skill family; the Codex supervisor remains a separate package. | JetBrains<br>Runtime-owned; verify JetBrains terms | `Junie CLI/IDE runtime`<br>`Junie native project skills` | [documentation](https://github.com/JetBrains/junie) |

### Runtime plugin packages

These pinned package references record the capability audit and provenance. The toolkit does not install, authenticate, or copy them.

| Package (pinned version) | Purpose | Author / source | Latest path |
| --- | --- | --- | --- |
| `agent-collaboration-for-codex@agent-collaboration-local` (0.5.3+codex.20260816000000) | Provides the `agent-collaboration-for-codex` runtime skill/tool family. | Rogemar / local runtime<br>Private/local dependency; no public repository declared | `Use the approved local plugin installation` |
| `browser@openai-bundled` (26.825.32147) | Provides the `browser` runtime skill/tool family. | OpenAI runtime<br>[OpenAI Plugins](https://github.com/openai/plugins) | `Enable through the target harness marketplace` |
| `build-web-apps@openai-curated` (11c74d6b) | Provides the `build-web-apps` runtime skill/tool family. | OpenAI runtime<br>[OpenAI Plugins](https://github.com/openai/plugins) | `Enable through the target harness marketplace` |
| `build-web-data-visualization@openai-curated` (11c74d6b) | Provides the `build-web-data-visualization` runtime skill/tool family. | OpenAI runtime<br>[OpenAI Plugins](https://github.com/openai/plugins) | `Enable through the target harness marketplace` |
| `chrome@openai-bundled` (26.825.32147) | Provides the `chrome` runtime skill/tool family. | OpenAI runtime<br>[OpenAI Plugins](https://github.com/openai/plugins) | `Enable through the target harness marketplace` |
| `codex-app-tools@openai-bundled` (0.1.3) | Provides the `codex-app-tools` runtime skill/tool family. | OpenAI runtime<br>[OpenAI Plugins](https://github.com/openai/plugins) | `Enable through the target harness marketplace` |
| `codex-security@openai-curated` (11c74d6b) | Provides the `codex-security` runtime skill/tool family. | OpenAI runtime<br>[OpenAI Plugins](https://github.com/openai/plugins) | `Enable through the target harness marketplace` |
| `computer-use@openai-bundled` (1.0.1000901) | Provides the `computer-use` runtime skill/tool family. | OpenAI runtime<br>[OpenAI Plugins](https://github.com/openai/plugins) | `Enable through the target harness marketplace` |
| `documents@openai-primary-runtime` (26.826.12353) | Provides the `documents` runtime skill/tool family. | OpenAI runtime<br>[OpenAI Plugins](https://github.com/openai/plugins) | `Enable through the target harness marketplace` |
| `expo@openai-curated` (11c74d6b) | Provides the `expo` runtime skill/tool family. | OpenAI runtime<br>[OpenAI Plugins](https://github.com/openai/plugins) | `Enable through the target harness marketplace` |
| `figma@openai-curated` (11c74d6b) | Provides the `figma` runtime skill/tool family. | OpenAI runtime<br>[OpenAI Plugins](https://github.com/openai/plugins) | `Enable through the target harness marketplace` |
| `game-studio@openai-curated` (11c74d6b) | Provides the `game-studio` runtime skill/tool family. | OpenAI runtime<br>[OpenAI Plugins](https://github.com/openai/plugins) | `Enable through the target harness marketplace` |
| `github@openai-curated` (11c74d6b) | Provides the `github` runtime skill/tool family. | OpenAI runtime<br>[OpenAI Plugins](https://github.com/openai/plugins) | `Enable through the target harness marketplace` |
| `grok-supervisor-for-codex@grok-supervisor-local` (0.1.2) | Provides the `grok-supervisor-for-codex` runtime skill/tool family.<br>cataloged; installation and activation unverified | Rogemar / local runtime<br>Private/local dependency; no public repository declared | `Use the approved local plugin installation` |
| `junie-supervisor-for-codex@rg-codex-local` (0.1.2) | Provides the `junie-supervisor-for-codex` runtime skill/tool family.<br>cataloged; installation and activation unverified | Rogemar / local runtime<br>Private/local dependency; no public repository declared | `Use the approved local plugin installation` |
| `pdf@openai-primary-runtime` (26.826.12353) | Provides the `pdf` runtime skill/tool family. | OpenAI runtime<br>[OpenAI Plugins](https://github.com/openai/plugins) | `Enable through the target harness marketplace` |
| `presentations@openai-primary-runtime` (26.826.12353) | Provides the `presentations` runtime skill/tool family. | OpenAI runtime<br>[OpenAI Plugins](https://github.com/openai/plugins) | `Enable through the target harness marketplace` |
| `remotion@openai-curated` (11c74d6b) | Provides the `remotion` runtime skill/tool family. | OpenAI runtime<br>[OpenAI Plugins](https://github.com/openai/plugins) | `Enable through the target harness marketplace` |
| `sentry@openai-curated` (11c74d6b) | Provides the `sentry` runtime skill/tool family. | OpenAI runtime<br>[OpenAI Plugins](https://github.com/openai/plugins) | `Enable through the target harness marketplace` |
| `sites@openai-bundled` (0.1.46) | Provides the `sites` runtime skill/tool family. | OpenAI runtime<br>[OpenAI Plugins](https://github.com/openai/plugins) | `Enable through the target harness marketplace` |
| `spreadsheets@openai-primary-runtime` (26.826.12353) | Provides the `spreadsheets` runtime skill/tool family. | OpenAI runtime<br>[OpenAI Plugins](https://github.com/openai/plugins) | `Enable through the target harness marketplace` |
| `template-creator@openai-primary-runtime` (26.826.12353) | Provides the `template-creator` runtime skill/tool family. | OpenAI runtime<br>[OpenAI Plugins](https://github.com/openai/plugins) | `Enable through the target harness marketplace` |
| `test-android-apps@openai-curated` (11c74d6b) | Provides the `test-android-apps` runtime skill/tool family. | OpenAI runtime<br>[OpenAI Plugins](https://github.com/openai/plugins) | `Enable through the target harness marketplace` |
| `visualize@openai-bundled` (1.0.23) | Provides the `visualize` runtime skill/tool family. | OpenAI runtime<br>[OpenAI Plugins](https://github.com/openai/plugins) | `Enable through the target harness marketplace` |
<!-- END GENERATED SKILL INVENTORY -->

</details>

## Credits and upstream sources

Codex, Cursor, Claude, Devin, Antigravity and Universal Forge are inspired by Lauren Tan (poteto)'s
PStack and poteto-mode in the
[Cursor plugins repository](https://github.com/cursor/plugins/tree/e43c7ee26e0038c6c1fa8380dd34ce86ff94cb2a/pstack).
The shared `forge-*` skills are the maintained adaptation. Upstream PStack
remains a separate Cursor plugin. MIT notices are preserved.
`design-principles` and `project-goals` are inspired by Lauren Tan's description
of her skills. `empirical-research` is adapted from Dan McAteer's
[skills](https://github.com/DannyMac180/skills) (MIT). Several playbook and
principle methods are adapted from Matt Pocock's skills; their notices are kept
with the adapted files. The screen stress test, layout stability, phone web,
gesture and choreography checks are adapted from Emil Kowalski's
[skills](https://github.com/emilkowalski/skills) (MIT), which the weekly upstream
check watches for updates.

These third-party skill repositories are copied by `install` and `upgrade`
when you select a pack that uses them and the harness is one of that
dependency's targets. The copy uses the pinned commit. It does not run the
upstream installer, sign in, or register a plugin.

| Repository | What the selected pack copies | License we can name |
| --- | --- | --- |
| [PStack](https://github.com/cursor/plugins/tree/e43c7ee26e0038c6c1fa8380dd34ce86ff94cb2a/pstack) | Cursor engineering pack only | MIT |
| [Ponytail](https://github.com/DietrichGebert/ponytail) | Engineering pack, every harness | MIT |
| [Unlazy](https://github.com/Leonxlnx/unlazy) | Engineering pack, every harness | MIT |
| [CodeRabbit skills](https://github.com/coderabbitai/skills) | Compatibility pack, and therefore `--profile all`. Not the engineering pack. The catalog does not record a license for this copy. | Not recorded locally |
| [Expo skills](https://github.com/expo/skills) | Expo pack, every harness | Verify current upstream terms |
| [Argent](https://github.com/software-mansion/argent) | Argent, mobile and iOS packs, every harness | Verify Software Mansion terms |
| [Supabase agent skills](https://github.com/supabase/agent-skills) | Data pack, every harness | Verify current upstream terms |
| [Convex skills](https://github.com/get-convex/agent-skills) | Data pack, every harness | Verify current upstream terms |

Convex files are copied from the pinned commit recorded in the catalog.
OpenDesign resources use `toolkit.py resources` and are not copied by
`install`. Toolchains, accounts, native plugin registration and
runtime-owned skills are not copied.

These public repositories can be named. Their payloads stay with the owner.
The generated inventory records the install command and the reason they are
not vendored.

<details>
<summary>Named upstream repositories that this toolkit does not copy</summary>

- [OpenAI plugins](https://github.com/openai/plugins)
- [Remotion skills](https://github.com/remotion-dev/skills)
- [Vercel agent skills](https://github.com/vercel-labs/agent-skills)
- [Cursor plugins](https://github.com/cursor/plugins)
- [Chrome DevTools MCP](https://github.com/ChromeDevTools/chrome-devtools-mcp)
- [Modern web guidance](https://github.com/GoogleChrome/modern-web-guidance)
- [Science skills](https://github.com/google-deepmind/science-skills)
- [Exa Grok plugin](https://github.com/exa-labs/exa-grok-plugin)
- [Firecrawl Grok plugin](https://github.com/firecrawl/firecrawl-grok-plugin)
- [Sentry Grok plugin](https://github.com/getsentry/plugin-grok)
- [Superpowers](https://github.com/obra/superpowers)
- [Vercel plugin](https://github.com/vercel/vercel-plugin)
- [Junie](https://github.com/JetBrains/junie)
- [Codex Router](https://github.com/duolahypercho/codex-router)
- [OpenDesign](https://github.com/digitalpilipinas/open-design)

</details>

## Validation and releases

For maintainers, one command runs every repository check. Hosted CI runs the same
command. If required hosted CI cannot start, the gate stays blocked until the
owner accepts eligible local evidence. See [Hosted CI unavailable](plugins/rogemar-agent-toolkit/skills/integrated-workflow/references/execution-loop.md#hosted-ci-unavailable)
for exclusions and the full receipt requirements. This command alone does
not supply the complete fallback receipt.

```bash
python3 -B scripts/ci.py --receipt ci-receipt.json
```

`--fast` skips the packaging tests and archives (for a pre-push hook). The receipt
records the commit, a clean-worktree flag, each step's exit code and the toolchain.
The [CI strategy](docs/quality/ci-strategy.md) explains when hosted CI runs.

The checks cover selection, packaging, content integrity, installation and recovery.
They do not replace a fresh assistant session, authenticated provider review or
real browser/device test. Archives contain checksums and a record of their selected
contents. Follow [the release procedure](docs/releasing.md) for changes to sources,
licenses, versions and publication. The method-compliance runs that gate a release
are described in the [changelog](CHANGELOG.md).

This README describes the revision you are viewing. Local edits and draft work do
not update the GitHub default branch until explicitly published there.
