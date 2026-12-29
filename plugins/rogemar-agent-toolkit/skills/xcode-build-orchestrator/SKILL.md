---
name: xcode-build-orchestrator
description: "Coordinate evidence-based Xcode build speed analysis as a specialist under the existing workflow owner, reusing approved scope and dispatch. Single entry for slow Xcode clean or incremental builds, slow Swift file compilation, type-checking warnings or errors, warn-long-function-bodies output, long CompileSwiftSources or SwiftEmitModule tasks, project build settings, schemes, target dependencies, run script phases, parallelization, module maps and DEFINES_MODULE, Swift Package Manager (SPM) slowness, package resolution time, build plugin overhead, duplicate module builds, circular or oversized modules, and modularization best practices. Ordinary compile errors use bug-triage; Swift type-checking errors stay with compile analysis."
---

# Xcode build analysis coordination

This is a specialist method under `workflow-orchestrator`, which owns dispatch,
worker scope and delivery. Use only for an actual build-performance question.
For ordinary compile errors, use `bug-triage`; Swift type-checking errors (such
as `"unable to type-check this expression"`) stay with compile analysis.
Reuse the approved task and acceptance record; do not create a separate programme
or mandatory panel. Do not import harness model names or spawn workers by default.

1. Identify the actual workspace/project, scheme, configuration, compiler/SDK,
   destination and resolved build settings. Verify Xcode is available on this
   Mac or an explicitly configured remote Mac. Source-only analysis on Linux
   remains source analysis; no build pass may be claimed.
2. When measuring build times or comparing before and after changes, use
   `xcode-build-benchmark` for a baseline with representative repetitions.
   `--derived-data-path` is an existing **parent** for a run-owned child. Evidence
   stays in a separate unique run directory. A failed phase blocks comparisons.
   For a focused diagnosis (such as a single slow file) using existing build
   logs, timing summaries, or source files, or when build execution is not
   authorized, skip the fresh benchmark and proceed to Step 3.
3. Read only the explicit-only analyzer that matches a supported hypothesis.
   Task-time sums overlap in parallel builds; they do not identify a critical
   path without trace evidence.
   - Slow Swift or mixed-language file compilation, long `CompileSwiftSources`
     or `SwiftEmitModule` tasks, or slow type-checking and type-check timeout
     errors (`warn-long-function-bodies`, `warn-long-expression-type-checking`,
     `"unable to type-check this expression"`): read
     [`xcode-compilation-analyzer`](../xcode-compilation-analyzer/SKILL.md).
   - Project configuration, Debug or Release build settings, scheme build order,
     target dependencies, run script phases, parallelization, zero-change rebuild
     overhead, or `DEFINES_MODULE` and module maps: read
     [`xcode-project-analyzer`](../xcode-project-analyzer/SKILL.md).
   - Swift Package Manager dependencies, package resolution time, build plugin
     overhead, duplicate module builds, circular or oversized modules,
     modularization, or macro rebuild cascading: read
     [`spm-build-analysis`](../spm-build-analysis/SKILL.md).
4. When a benchmark artifact exists, use
   `scripts/generate_optimization_report.py --benchmark <artifact>` to summarize
   completed data. Raw project settings are hypotheses; inspect resolved
   configuration values before proposing changes. Do not promise generic percentages.
5. Pass justified changes to the existing implementation owner using
   `xcode-build-fixer`. Retest under comparable conditions. Preserve logs and
   retain improvements only with measured benefit or an approved separate purpose.

Baseline failure is a prerequisite defect to diagnose within scope. Do not
cherry-pick unrelated commits, alter dependency repositories, create ignored
package scaffolds or submit community feedback automatically. New authority is
needed only for actions outside the approved task. Refer to the cooperating
skills' references for the selected diagnostic, not a compulsory full audit.
