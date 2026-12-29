# Shared Forge runtime

Use this contract from every shared `forge-*` method. `codex-forge` and
`forge-setup` stay Codex-only and keep their own contracts.

`workflow-orchestrator` owns specialist selection and worker dispatch. The
skill that sent you here supplies the method and bounded hints. A role hint is
not a model ID and not a reason to spawn a worker. Do the work in the parent
when a worker would not add independent evidence.

Start every helper assignment with the [worker rules](worker-rules.md) as
specified in [worker handoffs](dispatch-details.md#worker-handoffs).

Read the runtime for the active entry. Do not load a second router.
If a requested model is unavailable or refused, follow the
[helper fallback](forge-mode-status.md#helper-fallback) on the same host.

For selected broad audits, independent migrations or repeated-check work, use
[bounded dynamic workflows](dynamic-workflows.md). All Forge adapters share the
method; only a verified native executor supplies runtime behavior. Keep existing
mode qualification and parent/user limits. A missing Claude runtime does not
prevent another harness from using its own authorized workers, but that fallback
must not be described as a Claude workflow run.

| Active entry | What to read and use |
| --- | --- |
| `codex-forge`, or a Codex session whose entry is Codex Forge | The installed `codex-forge` runtime contract and `plan-model-router` |
| `cursor-forge`, or a Cursor session whose entry is Cursor Forge | `cursor-forge-setup`. Do not send PStack or poteto-mode model slugs |
| `claude-forge`, or a Claude session whose entry is Claude Forge | The installed `claude-forge` runtime contract and `claude-forge-setup` |
| `devin-forge`, or a Devin session whose entry is Devin Forge | The installed `devin-forge` role table and saved `devin_mode` mapping |
| `agy-forge`, or an Antigravity CLI session whose entry is Antigravity Forge | The installed `agy-forge` role table and its saved overrides |
| `universal-forge`, or any other harness | `universal-plan-model-router` |

If that router or setup skill is not installed, keep the work in the parent and
say which control was missing. Do not borrow another harness's model IDs.

`forge-ketchup` and `forge-reframe` adapt PStack at
`3f7f415a493a0d5d42c8a178469f0146e8e7f6a1`. The other shared PStack methods
use `e43c7ee26e0038c6c1fa8380dd34ce86ff94cb2a`. Upstream PStack skills keep Cursor
Task defaults. When both an upstream skill and its `forge-*` skill are
installed, follow `forge-*` and do not also run the upstream model list.
Do not edit upstream PStack files, `/poteto-mode`, or plugin caches.
