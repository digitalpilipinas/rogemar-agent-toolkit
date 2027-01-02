# Changelog

All notable changes to the toolkit are documented here. Versions follow
Semantic Versioning.

## 1.5.2 — Design craft checks and the start prompt (2027-01-02)

- Five new craft checks inside existing skills, adapted in our own words from Emil Kowalski's MIT-licensed skills: real-world data (`stress-data`) and content that jumps (`layout-stability`) in `visual-qa`, phone web behavior (`mobile-web`) in `interaction-polish`, and `gestures` and `choreography` in `motion-animation-engineer`. No new skills.
- `integrated-workflow` picks the matching checks for visible changes by itself. The agent doing the work must read each file in full, complete it and record the result; a matching check with no result counts as unfinished.
- Emil Kowalski's repository is now a credited, watched upstream source, so the update check lists his new and changed skills.
- Fix the missing start prompt: `create-plan` now shows it with every plan, before asking for approval, and keeps it as the last section of a plan file. Before, it appeared only after approval and was lost when work continued in the same conversation.

## 1.5.1 — Model tables by difficulty (2027-01-02)

- Codex Forge: new version 3 table by difficulty level (lead, hardest, core, routine, chores) for Peak, Balanced, Lean and Economy, using only the current models GPT-6.3 Astra, GPT-6.2 Sol, GPT-6.1 Terra and GPT-6 Luna. Older or unknown models are never assigned, in any mode, Default or setup.
- Codex Forge helpers no longer copy the lead or stay under it, and no longer need two measured passes; research-based defaults are marked provisional. The six judging roles use at least the Hardest row, and a recorded failure moves a job up one row (reported, and kept with the lead, when every row has failed). The four chores with measured Luna passes stay on Luna Low.
- Codex Forge with no mode now uses the Balanced table for every named role. Coding or judging work with no mode must name its role. In the four presets a different lead is mentioned once and never holds work; Default still asks and stays exact.
- Antigravity Forge: new default table (Neon and Helium by difficulty level; chores on Helium Low). Carbon is no longer in any default cell and may be chosen only for Peak hardest-tasks or acceptance. Claude, Carbon and the Orchestrator model are never a fallback.
- Claude Forge setup: documents the owner-approved recommended starting table by difficulty level, with how its levels map to groups and roles. Claude Forge's rules are unchanged.
- `forge-reflect`: a short "where does this lesson belong" test sends each lesson to one place: project note, plan, skill file or to-do.
- Guard the context window: before starting a helper, budget the whole job including retries, give full context up front and cap its scope. Both ideas are credited to poteto's brainmaxxing (MIT) and written in our own words.
- Correction to 1.5.0: `product-design` is in the design pack, not the engineering pack (the catalog was right; the 1.5.0 note was wrong).
- Review: built by Claude and reviewed by another family, Codex GPT-6.2 Sol at XHigh (effort confirmed in each log): seven rounds on the Codex table, a focused review of the no-mode change, and one final review of the whole 1.5.1 change. That final review found four routing bugs (a helper fallback that copied the lead, two reason checks and a shared skill applying Codex rules to other harnesses) plus smaller doc and test gaps; all were fixed and the routing fixes re-reviewed clean.

## 1.5.0 — One way in, owner decisions, three-family build (2026-12-29)

- One clear way in: `create-plan` now ends every approved plan with a ready-to-copy start prompt for `integrated-workflow`: the plan, the harness, and a `Delivery to main` line listing every option in brackets (`LOCAL ONLY`, `DIRECT COMMIT AUTHORIZED`, `BRANCH + PR, STOP BEFORE MERGE`, `BRANCH + PR + MERGE AUTHORIZED`). The owner keeps one before pasting; a line pasted with more than one option makes the agent ask first. Skills are never listed: `integrated-workflow` picks the Forge and skills per step.
- New core skills (core is now 14):
  - `ask-the-owner`: one owner decision at a time, recommendation first; checks the project's principles and goals before asking.
  - `decision-follow-through`: keeps later work in line with each decision and removes what it replaced.
  - `design-principles` and `project-goals`: the project's durable rules and success measures, written with the owner and changed only with the owner's approval (inspired by Lauren Tan's description of her skills; written independently).
  - `empirical-research`: answers "should we build, adopt or change this?" against those principles and goals with the cheapest check that could rule it out, then adopt, adapt, reject or ask the owner once (adapted from Dan McAteer's MIT-licensed skill, notice kept).
  - `forge-ketchup` (status catch-ups, including decisions waiting for the owner at the end of a batch) and `forge-reframe` (plain-language restatement) join core.
- New engineering-pack skills: `agy-forge` (Antigravity's own Forge entry), `run-agent-lanes` (several agents at once, with writer isolation) and `product-design` (one design skill for screens, from brief to checked build).
- Upstream syncs: PStack and Matt Pocock method updates across the playbooks and principles; new `worker-rules.md` for worker briefs; watch-pr approval and repository matching fixes; worktree audit `-b`/`--base` aliases; dependency maps updated for CodeRabbit (`coderabbit-review`, `coderabbit-autofix`), Argent (six skills), Ponytail and Expo; diagram-design reviewed at 2.6.292. Two upstream changes that loosened protections were kept tight: Ponytail review tools report complexity evidence only, and CodeRabbit autofix still needs approval per change.
- Removed: `sora` (discontinued), `deliver-approved-programme` and `fsearch` (its guide lives on in `agent-map/references/fsearch.md`). GoalBuddy pieces moved to a backup, nothing deleted.
- Lessons into structure: one owner per moment (`docs/MOMENTS.md`, enforced by a test); new automatic checks fail when an automatically started skill calls an explicit-only skill, or when a package is missing a file the tree requires; the routing generator rejects a vendored name that would overwrite a reference.
- Forge skills that start on their own now point to the shared principle files instead of calling the explicit-only `forge-principle-*` skills; the 24,000-byte size check now covers every core skill.
- README and guides: "What's new" box, a three-step "Where to start", the standard start prompt with every delivery option explained, two new pictures ("How to use it" and "Decides on your behalf"), counts and names aligned with the catalog, and the showcase site updated to match.
- Review: every change was reviewed by a different model family than the one that built it (Claude, Codex, Antigravity), and the combined candidate had one final full review by two families.

## 1.4.0 — Lessons as rules, regression evals (2026-11-02)

- Encode lessons on the first finding: `encode-lessons-in-structure` now also applies when review, a test or a user finds a defect that a small lint rule, type, file-name convention or build check could have caught. Add the rule with the fix when the project's existing tools support it, and show it failing on the original defect. Integrated Workflow's remediation step asks that question for each fixed defect.
- Two new engineering principles: context in file paths (name files by the rule their code obeys, such as `*.hot.ts` with no allocation, and lint by path) and budgets in the build (fail the build or CI entrypoint when a measured size or performance budget is exceeded).
- The Eval playbook (Claude, Codex and portable copies) gains regression evals: a lasting set of 20 to 50 real cases that grows with every bug, cheapest check first, yes-or-no judging per claim, claims checked against the tool calls that actually ran, hand-checking 20 judge verdicts, and pass counts per category.
- `formal-verification-create`: when a repo has several independent state machines, plan one verify skill per machine and build them in separate runs.

## 1.3.1 — CI as a backstop, not a blocker (2026-11-01)

- project-learning: git calls allow 30 seconds instead of 5, so setup, validation and capture no longer crash with `TimeoutExpired` when git is slow on a busy machine; a slow-git test covers it.
- Fix two load-sensitive project-learning tests: the store lock's 2-second budget (unchanged default) can be raised with `PROJECT_LEARNING_LOCK_SECONDS`, so the concurrency test checks correctness rather than machine speed; a new test proves a busy store skips capture without writing; the test helper's child-process limits are 60 s, enough to catch a hang without failing on a loaded machine.
- Make CI a backstop, not a blocker: one entrypoint, `scripts/ci.py`, runs every check for hosted CI, any runner vendor and local agents, and writes a receipt (commit, clean worktree, exit codes, toolchain). Validate now calls it, skips draft PRs, cancels superseded PR runs, runs ubuntu only on PRs (macOS on main pushes, tags, nightly and manual runs), times out at 15 minutes, and no longer ignores `docs/` or `CHANGELOG.md`, which the archives package. Integrated Workflow's execution loop adds "Hosted CI unavailable": a slice continues on a script-written local receipt for the exact commit, except for migrations, access rules, auth, unrun backend stacks and release builds, and hosted CI is backfilled on main when it returns. `project-readiness` reports the project's CI entrypoint and recommends one, with an opt-in pre-push hook. The manifest-drift test runs one lock instead of five (23 s to 5 s).

## 1.3.0 — Project readiness, method receipts and per-harness packaging (2026-10-30)

Tagged after release; the method-compliance runs and the pilot project now serve as post-release acceptance.

- Make the review gate provider-neutral: substantive work needs one independent full review through the project's review route — local CodeRabbit when installed, otherwise a fresh-context `code-review-and-quality` review or another tool the project uses. `project-readiness` reports the route (or reads `review_route` from the readiness record). Cloud PR reviews (GitHub CodeRabbit, Codex) are used where configured, not required; the completion barrier waits only for the cloud reviewers a project configures. Skipping review still blocks acceptance.
- Tidy the CHANGELOG: fold the formerly loose "unreleased" sections into the releases that shipped them (1.1.0, and Devin Forge in 1.2.0), using commit ancestry; no content removed.

- Retire managed external skills their upstream no longer ships (for example argent's renamed `argent-create-flow` and `argent-qa-flows`): unedited copies move to the install backup and leave the state; edited copies are preserved and reported.

- Add the method-compliance measurement protocol for 1.3.0 release acceptance: blind, identical task per harness and arm, scored from transcripts and artifacts (used, reasoned or skipped). Runs follow installation, before the 1.3.0 tag.

- Add opt-in readiness hooks (`project-readiness/scripts/hooks.py`): session start adds readiness and the situation map, each prompt adds only the matching rows (600 characters at most), and finish warns without blocking when changed files call for unrecorded methods, with a loop guard. `claude-forge-setup` prints the Claude Code settings snippet for the owner's approval; other harnesses stay unqualified until verified.

- Add `programmatic-video` to the content pack: a method for code-rendered video (brief, storyboard, deterministic `render(t)` timeline, frame rendering, ffmpeg encoding, contact-sheet QA, asset licensing) that prefers an installed video plugin when it fits. Method informed by ClaudeAnimationBase and lemo-opuscar (both MIT); nothing is copied.

- Add tla-ts (`tla-ts@0.0.3`, MIT) as an opt-in statechart engine that needs no Java: `STATECHART_ENGINE=tla-ts` with a local `TLA_TS` executable or authorized installation. TLC stays the default; tla-ts results are labelled unverified until a corpus comparison with TLC is recorded.

- Claude marketplace: a root source with an explicit list of Claude-compatible skills was tried and passed `claude plugin validate`, but Claude Desktop could no longer check for updates, so the entry is back to the plugin-folder source with its version. The Claude plugin therefore shows seven other assistants' adapters, which stop when run outside their assistant; the managed installer still filters. Cursor lists its own set; Factory and Gemini read the whole folder. A test keeps every harness's links inside its own selection.
- Add `install`/`upgrade --convert-external-only`: converts a full managed installation to external-only (native plugin plus managed extras), removing managed toolkit skills with the normal backup, local-edit checks and rollback.

- Move `plan-model-router`'s historical validation evidence (`validation-v3`–`v6.json`, 5.7 MB) to `docs/evidence/plan-model-router/`; the shipped router keeps its runtime catalog and the tested 225-decision ledger, and its docs link the repository copies.

- Make the 23 `forge-principle-*` skills explicit-only again, matching upstream PStack's `disable-model-invocation`: their descriptions no longer load into every session, they stay invocable by name, and agents apply principles from the shared principle index. The Codex Forge 47-skill mapping is unchanged.

- Enforce a method receipt at Integrated Workflow acceptance: `checkpoint.py` derives required methods from changed paths and declared tags through a small set of `receipt_tags`, requires one record per alternative group (used with existing evidence, or unavailable, blocked or not applicable with a reason), exempts small corrections, and honors a trusted-policy `report-only` opt-out. `readiness.py ci` prints a pull-request job that runs it from the protected base branch.

- Add `project-readiness` to the core pack: a read-only start-of-task check that detects technologies, checks declared footprints with Git, prints one setup plan with a stable `plan_id` for a single owner approval, generates a situation map of applicable skills, lists installed but unmanaged skills, and prints acceptance pins. Every entry skill and task-handoff discovery run it at start or resume; `checkpoint.py --phase start` includes its summary. The core pack is now seven skills.

- Declare the project paths skills read or write as catalog `footprint` entries, collected into the routing index with a lint test for undeclared paths; add a pinned `task_tags` vocabulary with detection markers.
- Repin argent to `df57cb1`, where upstream renamed `argent-create-flow` / `argent-qa-flows` to `argent-create-e2e` / `argent-qa-e2e` (upstream's `argent init` removes the old skill folders as legacy; toolkit-managed installs may keep stale copies under the old names until removed). Track Appllama for drift, and name GoalBuddy's standalone `goal-prep` install.

- Compare adapted upstream paths from their own pins and diff Git trees when GitHub's 300-file cap hides them; add `--all`, a `reviewed` adaptation pin and a weekly read-only `Upstream drift` issue workflow.
- Record the statechart-verification fork: upstream PStack replaced its scripts with a TypeScript compiler without the local chart, comparison and image features, so those are kept and the matching formal-verification sentence is not synced.
- Pin the Ubuntu validation runner to 24.04, because `ubuntu-latest` (26.04) has no setup-python 3.9 build.
- Plan portable project readiness and method receipts for 1.3.0, adapted from one project's lessons without project-specific routing.
- State the entry-skill obligation, the statechart → formal-verification sequence, an authorized-dependency rule for `e2e`, a completion checklist, a recorded substitute for unavailable cloud reviewers, trusted-pin provisioning and batched project-learning publication.
- Announce the playbook and selected skills, with reasons for any skipped, at slice start.
- Give each independent ticket a fresh worker (after mattpocock/skills #1341/#1342) and add an opt-in design count against a project's stated tokens (adapted from Appllama), with no universal ban.

## 1.2.2 — Release candidate: findings and evidence handoff

- Package Git-tracked inputs plus explicit new files; require explicit trust for Git-less source trees.
- Surface Appllama and other per-skill notice evidence, and clarify Devin adapter licensing and QA-role routing.
- Add project-local findings tracking with source-linked dispositions and distinct recurrence counts.
- Include accessible evidence links, inspection status and retention disposition in human handoffs.
- Clarify claim-driven capture and keep eligible media cleanup separate from finding history.
- Make Benny recording conditional and E2E exploration examples explicitly disable routine video and traces.
- Add a project-owned retention template and recognize already approved cleanup scope.
- Clarify provider-controlled Devin capture and correct historical publication status.

## 1.2.1 — Focused verification and evidence lifecycle

- Select simulator and UI checks by changed behavior and acceptance boundary, not commit or review-comment count.
- Diagnose repeated unexplained failures before another broad run.
- Choose explicit video/trace settings for routine work and targeted diagnostics; distinguish captured artifacts from inspected evidence.
- Preserve required proof through teardown, with project-owned retention, protected pins and separately approved cleanup.
- Keep all existing review providers, required gates and external runtime dependencies unchanged.

## 1.2.0 — Workflow reliability and verification

- Reconcile current GitHub content with local improvements while preserving existing edits.
- Fix fenced-plan parsing and polling deadlines; retain executable regression evidence.
- Establish one writer-isolation policy, durable task discovery and source/application evidence.
- Add formal-verification creation, maintenance and executable statechart methods, retaining upstream MIT licenses and detailed guidance.
- Strengthen startup, mutation, test-boundary, correlated intake and completed-work methods.
- Refine Claude continuation, worker capability and packaging checks; add standards and ticket-identity discovery.
- Record selective upstream provenance and installation-specific update behavior.
- PR #29 merged as `ea51d8d` after required reviews; native multi-harness qualification and consumer adoption remain separately evidenced.

### Devin Forge

- Add `devin-forge` as the Devin execution entry for the shared Forge methods,
  installed through the `agent-skills` (`.devin-plugin`) manifest only.
- Carry a saved Forge-mode→`devin_mode` mapping (Peak → Fusion parent +
  SWE-2 High→Max workers; Balanced → Normal + SWE-2 Medium→High; Lean →
  SWE-2 High + Lite; Sprint → Lite) plus a per-role assignment table:
  judgment workers at the band's top, implementation workers banded, clerical
  roles on Lite, and Lean/Sprint judgment kept parent-owned.
- Prefer Devin-native routes over child sessions where they fit: in-session
  `testing_agent` for interactive UI QA and `devin_review_manage` for PR-diff
  review. Workers dispatch through `devin_session_create` with bounded briefs
  and structured receipts; parent model stays `unverified`, accepted
  `devin_mode` is reported, underlying model stays `effective model
  unverified`.
- Route Devin explicitly in `integrated-workflow` and the Universal Forge
  runtime-selection table; `universal-forge` remains the fallback for other
  harnesses.

## 1.1.0 — Optional Diagram Design integration

- Add a small routing and verification guide for the separately installed upstream plugin.
- Reuse existing vector and visual-QA methods; keep the upstream library outside the toolkit.
- Document installation ownership, offline output and actual runtime evidence.

Also shipped in 1.1.0 (recorded at the time as unreleased):

### Open the files a task needs

- Integrated Workflow opens each file for a situation that is active now.
  It leaves a file closed only when that situation is absent.

### Forge method selection

- Integrated Workflow names the `forge-*` method for each common situation.
  The owner does not have to invoke it. Only the matching method is opened.
- The parent names the playbook and the skills in the worker brief. The worker
  applies that set and does not start a second selector.
- A missing app recipe uses the create method. A drifted recipe uses the
  maintain method.

### Legitimate learning acceptance

- An enrolled workflow capture accepts a lesson when every evidence item is a
  file, a test file, or a commit in the repository.
- Chat decisions, adaptations, and skill proposals stay pending for review.

### Sprint strategy and supervised writers

- The parent supervises, integrates, and writes. Sub-agents may search, review,
  build, and test, and they may write the files they own.
- `AGILE_FOCUSED` means one vertical slice, or one task inside that slice, is
  active in the sprint.
- `AGILE_CONTROLLED_PARALLEL` means more than one slice or task is active in
  the same sprint when they do not conflict.

### Integrated Workflow selection map

- Tell the agent which single file to open for the current task. Leave review,
  UI, and delivery files closed for a small correction.
- Apply the Forge mode contract on Claude as well as Codex, Cursor, and
  Universal Forge.

### Claude Forge

- Add `claude-forge` and `claude-forge-setup` for the Claude harness. The 23
  playbooks are generated from the shared engineering playbooks, and Claude
  profile setup reads the live Claude model catalogue.
- Share the `forge-*` methods across Codex, Cursor, Claude and Universal Forge.
  `codex-forge` and `forge-setup` stay on Codex. When PStack and a `forge-*`
  skill are both installed, follow the `forge-*` skill.

### Maintained sources and bounded supporting methods

- Refresh pinned CodeRabbit, Argent, Expo, Convex and Ponytail skill instructions
  and resource metadata; preserve separate runtime and authentication boundaries.
- Add selected-source, read-only upstream comparisons with explicit incomplete
  evidence; correct GoalBuddy source identity and pinned family inventories.
- Adapt attributed grilling, retro, writing, domain, diagnosis, testing and handoff
  methods inside existing owners with settled decisions and proportional checks.

### Continuous method selection

- Select or deliberately reuse applicable methods at each approved task and worker
  handoff, carrying changed prerequisites, authority, evidence and the next action
  through the existing workflow, playbooks and templates.
- Correct Forge adversarial-review, profile-setup and personal-style routing;
  align portable fallbacks and retain proportionate testing and writing scope.
- Generate distinct external routes from pinned source descriptions, invocation
  policy and resource inventories. Preserve stricter feedback-submission limits.
- Detect changed external instructions and missing worker runtime prerequisites
  without confusing file integrity, native discovery or execution evidence.

### Toolkit alignment — native host qualification remains scoped

- Add catalog-generated contextual routes for all 110 skills, original-skill fallbacks, and concise entry/resume/acceptance contracts.
- Add bounded workflow/action adapters, scoped qualification (AQ-01), controlled update transitions (UP-01), effectiveness observations (ME-01), and optional protected execution-observation comparison.
- Extend the existing learning writer with root-event provenance, worktree identity, bounded recall, lifecycle states and actual staged proposal application/recovery/rollback; retain approval boundaries.
- Add optional knowledge, security-review and external-collaboration playbooks without new public skill IDs.
- Preserve provider review barriers and allowances, native routing, and the single-owner delivery workflow.
- Correct inspected portability/authority assumptions and project-specific rules in reusable guidance.
- Add regression tests, change-relevant owner-suite selection, an everyday workflow, editable Mermaid sources and explicit qualification limits.
- See docs/alignment/implementation-spec.md for implemented code versus pending integration and host qualification.

### Bounded cloud review and full initial coverage

- Begin a substantive or explicitly required ready-PR cloud review with full CodeRabbit and Codex coverage, and wait for both completed reports before consolidation, finding validation or remediation.
- Limit each cloud provider to the initial review and one justified follow-up by default, preserving counts across pushes/resumes and requiring explicit extensions without weakening merge gates.
- Preserve local invocation cadence while requiring full agreed-candidate review from CodeRabbit and each selected terminal code reviewer.
- Align review handoffs, native and portable Forge monitoring, and PR helper integration; preserve provider-owned packages and repository trigger settings.

### Shared sub-agent naming

- Prefer concise task labels, with readable separators where native free-text names support them and underscore encoding in Codex.

- Name new assignments by role, task, native model and reasoning across Codex, Cursor and Universal Forge; retain mode and runtime evidence in existing status and receipts.
- Share one convention with native naming controls and a handoff fallback, without changing role IDs, profile arguments, routing policy or review gates.

### Trigger and design updates

- Add scoped design craft supplements and an optional shadcn pack on top of the merged mobile design methods.
- Correct portable helper paths and clarify delegated/provider authority without trimming workflow entrypoints.
- Preserve standalone full CodeRabbit reviews and document receiving-harness invocation controls and duplicate selection.
- Align the previously approved capability maintainer policy and refresh inventory/install guidance.

### Workflow, Forge and README updates

- Update Codex Forge to Default, Peak, Balanced, Lean and Economy with GPT-6 Sol/Luna, exact-generation evidence, parent limits and scoped consultant exceptions.
- Include the 225 role/mode decisions, preserved historical qualification records, 714-case benchmark summary and focused paired validation, with provisional limits disclosed.
- Keep monitoring and feedback consolidation separate from validation, minimum-scope decisions and implementation; preserve Cursor and Universal catalogues.

- Adapt free Appllama research, mobile navigation, control and motion methods into four existing design owners; preserve MIT notices and optional runtime boundaries.

- Standardize Forge mode precedence, ask-once reminders, and role/model/effort/mode evidence labels across native and portable entries.
- Integrate capability preflight and automatic isolated execution-strategy selection from the shared workflow updates.
- Carry approved implementation through the default branch/PR/safe-merge route while preserving explicit restrictions and required review gates.

- Share context-efficiency guidance across planning, native/portable Forge, delivery and review; preserve evidence and freshness while avoiding repeated work.
- Add a focused GoalBuddy context handoff within the existing toolkit integration, retaining native board, receipt and preparation boundaries.

- Keep selected release archives testable without optional packs; report absent Forge verification as not applicable.

- Rewrite the README around getting started, everyday prompts and complete-feature delivery; keep the full generated inventory expandable.
- Make preview and installation examples select the same packs and document saved-selection replacement and recovery.
- Update compatibility and engineering-pack descriptions for Codex, Cursor and Universal Forge, including native model-control limits.
- Document completed-slice local review, ready-PR CodeRabbit/Codex review, draft monitoring boundaries and consolidated minimal fixes.

## 1.0.0

- Default to six shared core skills; add explicit packs, harness filtering and hard-dependency resolution.
- Preserve complete Codex Forge and native Cursor PStack boundaries; add 23 portable engineering playbooks.
- Consolidate proportional planning and five-axis independent review with separate CodeRabbit evidence.
- Link optional Unlazy completion checks through one shared delivery evidence contract; preserve installed-version and hook boundaries.
- Generate complete pack/dependency membership and expand the audited external skill inventory; document workflow, installation and OpenDesign diagrams.
- Integrate licensed OpenDesign, frontend/Taste, UI/UX, polish and motion methods; add full native adapter and pinned optional resource import.
- Declare complete Argent, current Expo, iOS/Android/web and security dependencies without automatically installing runtimes.
- Add managed drift checks, exact-copy adoption, recoverable removals/rollback, and selected release artifacts with provenance.
- Installation state schema and default selection change; legacy updates require an explicit harness. Native/cloud readiness is verified separately.

## 0.2.0 - 2026-08-30

### Added

- Expanded runtime inventory for Cursor built-ins, pstack, Cursor Team Kit,
  cached Cursor plugins, Antigravity/Gemini, Grok Build, Junie, Command Code,
  and codex-router.
- Explicit provenance, observed versions, install guidance, compatibility
  status, and non-vendoring boundaries for external runtimes and providers.
- Root README navigation, Mermaid lifecycle map, harness matrix, and agile
  web/mobile workflow-to-skill mapping.
- Grok supervisor package and public upstream records for the observed provider
  plugin families.

### Changed

- Corrected pstack status to reflect the audit-observed local `0.14.2` label and
  recorded the newer cached `0.14.5` separately.
- Expanded pstack's catalog from 24 names to the 44 local skill entries.
- Added runtime integration data to the lockfile and `doctor` output.

## 0.1.0 - 2026-08-30

### Added

- Canonical bundle of 52 vendored, validated Agent Skills.
- Portable Agent Plugin and Codex marketplace manifests.
- Project-local and user-level copied installation, plus development-only links.
- Managed upgrades with collision refusal, recoverable backups, and rollback.
- Deterministic skill hashes, portability and secret-signature checks, doctor,
  release archives, and SHA-256 checksums.
- macOS and Linux CI coverage on Python 3.9 and 3.11.
- Audited attribution, canonical repository links, and author-supported latest
  install commands for represented third-party and upstream skills.
- README-generated inventory for all 52 portable skills, external skill groups,
  runtime integrations, and runtime package dependencies, including GoalBuddy
  and Cursor `pstack` provenance and owner-managed install guidance.

### Evidence limits

- Package structure, macOS installation behavior, rollback, and validators are
  verified locally.
- Fresh Codex discovery, Cursor UI discovery, GitHub workspace import, and a
  Linux/WSL runtime smoke test remain unverified until performed.
- Runtime-owned plugins, connectors, credentials, and system skills are
  cataloged dependencies; they are not redistributed or authenticated here.
