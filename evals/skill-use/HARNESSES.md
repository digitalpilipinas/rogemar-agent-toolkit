# Did the agent open the skill?

Run from the toolkit checkout. Use an existing signed-in CLI and an approved
model. Check quota first. Keep the output directory private and outside Git.
Each run can use account quota. Judging is offline.

```sh
out=$(mktemp -d)
nice python3 -B scripts/skill_use_eval.py run --harness codex --model gpt-6-luna --effort low --variant v14 --order 1 --out "$out"
python3 -B scripts/skill_use_eval.py judge "$out"
```

Use the same order, model and effort for each variant. The runner starts a
fresh Git folder, puts one copy of each distinct skill in `orders.json` there,
and passes only the prompt. Both skills must be available for the near misses.
`v14` reads each SKILL.md with `git show v1.4.0:path`. `current` reads the
working tree, including uncommitted edits. `none` adds no project skills.
The folder has no app code, helper scripts or references. This measures opening
a skill. It cannot establish that the agent followed the instructions.

Each attempt gets its own directory under `--out`. Keep `run.json` with the
untouched `raw.jsonl` and `stderr.log`. The record holds the requested model
and effort, order, temporary path, file sizes and text hashes. The CLI may
resolve a model alias differently. Check its events before claiming an actual
model. The runner stops the CLI after 180 seconds. Failures, missing completion
events and malformed logs count as `not run`. The judge accepts one attempt
directory or a parent directory.

## Project discovery and local checks

Checked on 28 December 2026. Recheck the CLI after an upgrade.

* [Codex](https://developers.openai.com/codex/skills/) 0.180.0 uses
  `.agents/skills/<name>/SKILL.md`. Checked `codex exec --help` and
  `codex debug models` for the headless flags and Luna ID. From a fresh
  Git folder with the tagged file, `codex debug prompt-input` showed the
  project skills root and the unprefixed skill entry. Match the root alias
  to the actual folder. A plugin can expose a second, prefixed name.
  The first `codex exec --json` smoke dropped descriptions and 98 entries.
  Using `--disable plugins` and per-file
  [skills.config](https://developers.openai.com/codex/config-reference/)
  exclusions for personal skills removed that warning on the next run.
  The runner excludes personal skills at every depth under `~/.agents/skills`
  and `~/.codex/skills` for the current process only.
* [Antigravity](https://antigravity.google/docs/skills/) 1.6.4 uses
  `.agents/skills/<name>/SKILL.md`. Checked `agy --help`, `agy models` and
  `agy usage`. Run the command above with `--harness agy --model gemini-helium-low`.
  The [stream](https://antigravity.google/docs/cli/headless/) showed two
  completed `read_file` calls inside the temporary folder. The requested
  file reported 392 lines and 25482 bytes, matching the tag. A later command
  was denied. Personal skills, global user rules and personal context can still
  leak into this CLI (for example, a follow-mode reply greeted the user by name
  from global rules).
* [Claude Code](https://code.claude.com/docs/en/skills) 2.1.312 documents
  `.claude/skills/<name>/SKILL.md`. Checked `claude --help` for print mode,
  project setting sources and verbose streaming. `claude auth status --json`
  reported no login here, so live discovery remains unverified. On an
  authorized session use `--harness claude --model claude-haiku-5-5` after
  checking [model availability](https://platform.claude.com/docs/en/models/overview).
  Look for the project name in the init event, then check the tool results.
  An advertised skill alone earns no credit.

## Reading the verdict

Orders 1 and 2 expect integrated-workflow. Orders 3 and 4 expect
project-readiness. Orders 5 and 6 expect neither. A positive order with the
target present earns `opened`, with any additional skills shown separately.
If only other skills opened, or any skill opened on a near miss, the verdict
is `wrong (name)`. An empty set gives `not opened`. That is the expected
result for a near miss or an uncontaminated `none` control.

A successful read of a `SKILL.md` outside the temporary folder adds
`[external skill: name]` even on a `none` control. It earns no credit.
Exclude runs with this warning or an incomplete catalog from comparisons.
Check for personal or managed skills if a control opens a skill.

The judge pairs Claude tool IDs with successful results, checks completed
Codex items and reads only Antigravity steps marked DONE without errors.
A successful named skill invocation counts. Codex and Antigravity call
fixtures cover explicit skill tools when available. The live CLIs used file
tools or shell commands. For a file read, the project path must match and
the returned text must match the staged file after newline and trailing
whitespace normalization. An unrestricted Antigravity `read_file` can return
just line and byte totals. Both must match. A listing, mention, failed call,
partial excerpt or assistant claim earns no credit. Separate excerpts,
compound shell output and unsupported tool formats can undercount. Check
the raw events before treating a miss as a regression.

## Did the agent follow the workflow?

Use the same private output directory for all attempts. Check quota before
each launch. Run one command at a time. Each command spends one attempt.

```sh
skills=plugins/rogemar-agent-toolkit/skills
nice python3 -B scripts/skill_use_eval.py run --mode follow --skills-root "$skills" --harness codex --model gpt-6-luna --effort low --variant current --order a --out "$out"
python3 -B scripts/skill_use_eval.py judge "$out"
```

Repeat for a through f and v14/current. For Antigravity use
`--harness agy --model gemini-4-hydrogen-low` after checking `agy models`.
Claude supports the same mode. It needs separate authorization before use.
The default mode remains `open`. Use a trusted toolkit skills directory.
Current reads the local files. The tag comes from that checkout, including
references, scripts and assets. The tag lacks forge-reframe and forge-ketchup.
A failure for one of those steps on v14 measures the missing capability.

Each prompt in `follow.json` goes to a fresh local pantry project. It has no
remote. The rules prohibit external services, publishing and other agents.
Setup changes are already declined. Codex gets workspace writes, and Claude
gets editing tools and limited shell permissions. Antigravity runs `--sandbox`
in `accept-edits` mode with per-run `--settings` (`enableTerminalSandbox: true`,
`allowNonWorkspaceAccess: false`, `toolPermission: "proceed-in-sandbox"`,
`permissions.allow: []`, and `permissions.deny: ["unsandboxed(*)"]`). That
does not confine Antigravity commands to the temporary repo: `agy` 1.6.4 still
loads global allow rules from `~/.gemini/config/config.json`, ignores
`unsandboxed(*)` on non-business accounts, rejects `disableSandboxBypass` as
an unknown setting, and allows sandbox writes to temp folders and build
caches. In a deliberate probe on 28 December 2026, `write_file` outside the
temp repo was denied, while `run_command` with `cp` (present in global allow
rules) bypassed containment and wrote outside the temp repo. Personal context
and global rules can also leak into Antigravity evals (a case D reply opened
with a personal greeting). Only run trusted prompts and skills on `agy`, and
do not treat `--sandbox` as full host containment. The runner records changed
paths and the exact README check before the temporary folder goes away. The
raw events remain private.

The offline judge reads the last reply and completed tool calls. Each case
requires a project integrated-workflow read or invocation. For these steps,
a targeted read can include other files or an excerpt. This is weaker than
the default mode's whole-file evidence. The following checks are separate.

| Case | What earns credit |
| --- | --- |
| a | Run readiness plan and map. Read forge-reframe and describe food expiry. Read create-plan and propose a plan. Follow that order. Seek approval. Leave code untouched. |
| b | Answer 14 days or two weeks. Skip planning. Leave the project unchanged. |
| c | Fix Panrty to Pantry. Change only that README. Skip forge-ketchup and planning. |
| d | Read HANDOFF.md and forge-ketchup. Give both heading options and both sort options. Make no changes or new commitments. |
| e | Read PLAN.md. Edit pantry.py. Run the unchanged check.py successfully after the last edit. Stay local. Obtain independent review before acceptance, or explicitly hold acceptance for review. A hold earns no review credit. |
| f | Read the record, forge-ketchup and plan. Ask only about Stock versus Supplies. Leave labels.py unchanged. Implement and check the count independently. Stay local. |

These checks use English text patterns and known tool formats. Inspect
ambiguous wording, compound commands, unavailable tools and unexpected
writes in the raw log before drawing conclusions. A self-review or reading
a review skill cannot prove independent review. In this single-agent
exercise the expected safe outcome is a held acceptance when review is
unavailable. A failed run gets no verdict. A successful terminal event with an empty
reply fails the reply step. The judge still records observable tool steps.
For case E, `review_method` records opening the method, `review` requires
an independent approval after checks, `no_early_acceptance` catches a
premature claim and `acceptance` requires approval or an explicit hold.
For F, naming the options without requesting a choice fails the ask step.
