---
name: xcode-build-fixer
description: "Apply approved Xcode build speed optimizations, then re-benchmark to verify improvement. Use after an approved optimization plan from xcode-build-orchestrator or a directly requested build analysis skill (xcode-compilation-analyzer, xcode-project-analyzer, or spm-build-analysis) for build setting changes, script phase guards, source-level compile-time optimizations, or SPM restructuring. Not for ordinary compile errors; compile errors: bug-triage."
---

# Apply measured Xcode build improvements

Build speed optimizations only. Ordinary compile errors: `bug-triage`.

Use the existing workflow owner and approved scope. Load this method only after a
concrete diagnosis; a settings recommendation alone is not a proven improvement.

- Confirm baseline artifact status `complete`, successful phases and all expected
  repetitions. Record actual scheme, destination, SDK/compiler, configuration and
  cache conditions. Preserve source and build logs.
- Apply the smallest supported change. Reuse existing approval; ask only for an
  unresolved scope or authority decision. Never apply all suggested settings as
  a blanket best-practice rewrite.
- Run `scripts/benchmark_builds.py` with the same settings and representative
  repetitions; alternate baseline/candidate runs where noise warrants it.
  `--derived-data-path` is an existing parent for a temporary child, never a
  directory to delete. Arbitrary output-overriding arguments are rejected.
- Retain a performance change only when the measured benefit justifies it. A
  correctness/compatibility change can be retained for its separately approved
  purpose without inventing a speedup. Revert only this task's unsuccessful changes.
- Report baseline/candidate values, spread, executed work and failures. Zero-change
  builds are different from edit/rebuild loops. Never convert incomplete or failed
  measurements into a successful optimization report.

Use upstream references for applicable diagnostics, subject to the project’s
actual toolchain and conventions. Do not submit telemetry or community benchmark
data without explicit authorization.
