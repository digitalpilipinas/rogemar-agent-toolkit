# Imported skill sources and local adaptations

`catalog/imported-sources.json` records exact upstream revisions and original file
hashes. The normal skill lock records adapted, distributable content. These are
separate evidence: an upstream hash is not a claim that the adapted file is identical.
Upstream MIT notices remain with all twelve Swift skills and Codebase Design.
TesterArmy preserves its Apache-2.0 license and NOTICE from the published release.
The twostraws collection repository is a discovery directory, not another skill.
Nested plugin wrappers were excluded; each skill has one discoverable SKILL.md.

## Selection and distribution

The `swift` pack contains four twostraws review/domain methods, AvdLee's SwiftUI
and concurrency methods, and six cooperating Xcode build methods. `ios` and the
full profile include all twelve. The core profile does not include them.
Codebase Design belongs to engineering; TesterArmy belongs to web/mobile.
All methods are portable files. macOS/Xcode/device requirements apply to execution,
not to reading their instructions on Linux or in a cloud environment.
Required resource paths are cataloged and checked in source and release packages.
External recipe entries are included in the generated routing index as discovery
metadata; missing external files remain unavailable, not implicitly installed.

## Compatibility adaptations

- Preserve the project's actual Swift/compiler/SDK targets, UIKit integration,
  persistence architecture and test conventions. New SDK examples require
  availability checks. SwiftData and XCTest migration are never assumed preferences.
- Use AvdLee SwiftUI/concurrency for implementation and diagnostics, and twostraws
  for focused reviews where useful. Loading both needs a concrete coverage reason.
- Xcode remains a specialist under the existing dispatcher. Reuse task approval;
  do not create another delivery owner or mandatory approval/reviewer panel.
- Benchmark builds use run-owned temporary DerivedData. A supplied path is a parent,
  never an erase target. Only supported non-path settings can be forwarded.
  All executed phases leave logs, and failure/timeouts produce nonzero results.
  Existing DerivedData and evidence survive cleanup. Zero-change and edit loops
  remain distinct; missing measurements never become zero-second successes.
- The benchmark implementation has one owner; two compatibility helpers call it.
  Compilation diagnostics preserve failure status and isolated build products.
  Reports require completed runs, omit speculative speedup percentages, and treat
  settings suggestions as hypotheses. Retention requires measured benefit or a
  separately approved non-performance reason.
- Trace capture defaults to 30 seconds, a unique artifact and a run-specific stop
  path. System-wide capture still requires its explicit acknowledgement.
- TesterArmy instructions come from npm e2e 0.17.0, with web 0.12.0 and mobile
  0.9.2. Runtime dependencies are project-scoped. No unattended initializer,
  provider selection, telemetry, upstream feedback or MCP registration is automatic.
  Deterministic tests need no model. Mobile, AI, accessibility and device evidence
  remain separate from a passing browser assertion.
- Codebase Design supplies interface/invariant reasoning when useful. Project
  vocabulary remains authoritative; parallel design agents are optional and routed
  by the existing dispatcher.

Installation inventory proves files and revisions, not that a host has loaded
its discovery cache or authenticated a runtime. Verify actual files inside every
reachable environment; inaccessible cloud environments must remain unverified.

## PStack 0.15.9

The reviewed pin is `e43c7ee26e0038c6c1fa8380dd34ce86ff94cb2a`:
three added and eighteen changed resources, with 140 unchanged. New benchmark and
measurement references are shared by Codex, Cursor and universal Forge. Recurring
error correction extends the existing learning principle rather than adding a
second owner. Architecture guidance reinforces one state owner, generated lists,
private internals and supported caller migration. Existing hypothesis/trace methods
remain in place. Native PStack installation uses the same new pin.

The toolkit retains its draft readiness, review, worker ownership, model qualification,
plan validator and scheduling rules. Upstream ten-lane, hourly-loop, automatic memory
mutation and always-ready-PR defaults were not adopted. The provenance catalog maps
new and changed resources to the maintained local method or an explicit exclusion.

## Swift upstream sync (2026-12-28)

Three Swift skill sources were updated for accuracy fixes while keeping local
compatibility adaptations, `#available` guards, and run-owned trace stop paths.
Commercial RocketTrace recommendations added upstream were excluded.

### AvdLee/SwiftUI-Agent-Skill (`9897311` -> `5d05fea`, `swiftui-expert-skill`)

- `SKILL.md`: **adapt**. Adopted `.toolbar(removing: .title)` navigation-title rule,
  simulator `Time Profiler` lane fix (no Animation Hitches), Xcode 27.2 `xctrace triage`
  hang workflow, and `@Entry` diagnostic topic wording. Kept Toolkit integration and
  run-owned stop-file path; excluded RocketTrace recommendation.
- `references/state-management.md`: **adapt**. Adopted `@AppStorage`/`@SceneStorage`/`@Query`
  inside `@Observable` guidance (move to `View`, or use `access`/`withMutation`), `@State`
  `private` deferred-init cost, and subview forwarding reads. Locally clarified that
  deferred `@State` initialization requires the Xcode 27 SDK on iOS 17+ / macOS 14+ with
  a `private` or `fileprivate` getter, separated initialization-order diagnostics from
  the inline default winning, and scoped `@MainActor` on `@Observable` to UI-owned state
  while keeping valid isolation on other actors.
- `references/environment-patterns.md`: **adopt**. Added exact `@Entry` closure and
  class-default compiler warning text.
- `references/latest-apis.md`: **adapt**. Adopted `#Preview`, `toolbarTitleDisplayMode`,
  `focusable(_:)`, `alert(_:isPresented:presenting:)`, `background`/`overlay`/`mask`/`frame`
  replacements, `imagePlaygroundOptions(_:)`, and SDK 27 soft-deprecation lookup fixes
  (`PopUpButtonPickerStyle` -> `.pickerStyle(.menu)`, `Font.system(_:design:weight:)`,
  `Slider`/`Stepper`/`SecureField`). Locally reconciled `alert(item:content:)` guidance
  with `swiftui-pro/references/navigation.md` (use `.alert(_:item:actions:message:)` on
  Xcode 27+ for single optional values, keeping Boolean `isPresented:presenting:` for
  earlier toolchains or independent presentation state), corrected SDK minima (`@Previewable`
  iOS 17+, replacement `frame(...)` overloads iOS 13+), added `@FocusState`/`.focused`
  migration guidance for `focusable(_:onFocusChange:)`, aligned `colorScheme(_:)` replacement
  with `swiftui-pro` (`.environment(\.colorScheme, ...)` for view and descendants,
  `preferredColorScheme(_:)` for whole-screen intent), fixed the `isPresented` alert summary,
  and moved the `Title Display Mode` section below the coordinate-space and color notes.
- `references/localization.md`: **adopt**. Clarified that `NSLocalizedString` and
  `String(localized:)`, not `LocalizedStringResource`, resolve eagerly and ignore `\.locale`.
- `references/scroll-patterns.md`: **adapt**. Adopted pre-iOS 18 `.coordinateSpace(name: "scroll")`
  fallback and changed `ScrollOffsetPreferenceKey.defaultValue` to `static let` for Swift 6
  concurrency safety.
- `references/sheet-navigation-patterns.md`, `references/toolbar-patterns.md`: **adopt**.
  Added iOS 18+ `.toolbar(removing: .title)` guidance with `@available` guard and
  `.principal`/`.largeTitle` caveats.
- `references/trace-analysis.md`: **adapt**. Adopted Xcode 27.2 `xctrace triage`/`toc`/`show`
  hang workflow, duration tiers, and loaded-host low-CPU caveat; excluded RocketTrace
  recommendation section.
- `references/trace-recording.md`: **adapt**. Adopted simulator bundle-ID launch note,
  simulator `Time Profiler` lane correction, `hangsThreshold` lowering recipe, and
  process-name attach troubleshooting. Kept local privacy and run-owned stop-file rules;
  isolated the `hangsThreshold` recipe into a fresh `mktemp -d` run directory for both
  options and trace output, verified export success and threshold `33` before recording,
  printed `Trace: $TRACE` before recording with a note to move traces worth keeping, and
  omitted `--no-prompt` unless explicitly approved.
- `references/view-structure.md`: **adopt**. Tightened subview extraction to prefer
  dedicated `View` structs even on single screens.
- `scripts/analyze_trace.py`: **adopt**. Added `PYTHONSAFEPATH`/`python3 -P` import path fix.
- `scripts/instruments_parser/xctrace.py`: **adapt**. Adopted 3-attempt exponential-backoff
  retry for transient `xctrace` crashes, narrowed locally to crash signals (`SIGSEGV`,
  `SIGBUS`, `SIGABRT`) so termination signals (`SIGTERM`, `SIGINT`, `SIGKILL`) stop
  immediately and report the actual attempt count.
- Upstream repo manifests, `AGENTS.md`, `README.md`, `llms.txt`, and `tests/test_analyze_trace.py`:
  **exclude**. Outside the imported skill directory.

### AvdLee/Swift-Concurrency-Agent-Skill (`d577081` -> `73194a0`, `swift-concurrency`)

- `SKILL.md`: **adapt**. Adopted `swiftLanguageModes` (SwiftPM 6.0+), corrected
  `withTaskGroup` / `withThrowingTaskGroup` and `async let` cancellation wording,
  removed the `@concurrent` deadlock-free guarantee while keeping the `async` caller rule,
  and distinguished checked-continuation traps from unsafe-continuation undefined behavior.
  Kept Toolkit integration; excluded RocketTrace recommendation.
- `references/observation.md`: **adopt**. Fixed SE-0316 rule: `@MainActor @Observable`
  classes are implicitly `Sendable`, and cross-actor reads use `await`.
- `references/migration.md`: **adopt**. Added single-resume continuation guidance and
  `resume(with:)` example.
- `references/sendable.md`: **adopt**. Added `Mutex` `final class : Sendable` branch
  (macOS 15 / iOS 18+) without `@unchecked`.
- `references/tasks.md`: **adapt**. Adopted `TaskPriority.low` raw-value note (matches
  `.utility`) and narrowed `async let` / `withThrowingTaskGroup` cancellation wording.
- `references/threading.md`: **adapt**. Removed invalid Swift 6 `Thread.current` calls,
  updated Xcode 26 / Swift 6.2 label, fixed Swift 6 compilation and SE-0461 accuracy
  (`async throws` on sleep example, `async` on `updateUI()`, `@concurrent` on
  `backgroundTask()`), and qualified plain `async` and `Task {}` comments for isolation
  settings and nonisolated contexts.
- `references/performance.md`: **exclude**. Upstream diff only added a RocketTrace
  recommendation section; kept local file unchanged.
- Upstream repo manifests (`plugin.json`, `marketplace.json`, root `agents/openai.yaml`):
  **exclude**. Outside the imported skill directory.

### twostraws/SwiftUI-Agent-Skill (`be297ff` -> `f2920b6`, `swiftui-pro`)

- `SKILL.md`: **adapt**. Updated to 2.0.0 review steps, added `resizability.md`,
  `localization.md`, and deep-review-only `performance-plus.md`, added deprecated-API
  scope rule, and fixed VoiceOver and `Binding(get:set:)` example accuracy. Kept Toolkit
  integration and local deployment-target, compiler, UIKit, and authority rules instead
  of adopting upstream's iOS 27 / Swift 6.4 defaults; added `#available` and toolchain
  guardrails for iOS 27 / Xcode 27.1+ / iPhone Duo APIs.
- `references/api.md`, `references/views.md`: **adapt**. Adopted soft-deprecation checks,
  `colorScheme()` -> `.environment(\.colorScheme, ...)`, `@Entry` stability/closure warnings,
  `overlay`/`background`/`mask` builder forms, `@ContentBuilder` (Xcode 27+ with `@ViewBuilder`
  preserved for older toolchains), `ForEach(items.enumerated())` iOS 26+ note, iOS 27
  `ToolbarOverflowMenu` and toolbar controls, single-child `Group` removal, `@Animatable`
  updates, and iOS 27+ `reorderable()`/`ReorderDifference`/`swipeActionsContainer()`.
  Added explicit `#available` fallbacks, guarded `extension ReorderDifference` with
  `@available(iOS 27.0, *)` so examples type-check on earlier targets, and added iOS 18+
  (`toolbarVisibility`, `toolbarBackgroundVisibility`) and iOS 17+ (`.coordinateSpace(.named(...))`,
  `color.resolve(in:)`) minimum versions with keep-older-form guidance.
- `references/data.md`: **adapt**. Adopted `@Observable` `Equatable` and dependency-granularity
  rules, `@State` `private` deferred-init and single-init rules, multi-scene state separation,
  and stable `ForEach` identity. Locally scoped `@MainActor` on `@Observable` to UI-owned
  mutable state (preserving valid isolation on other global actors), aligned `@State` macro
  deferred-init conditions (Xcode 27 SDK, iOS 17+ / macOS 14+, `private` or `fileprivate`
  getter), and separated initialization-order errors from the inline default winning.
- `references/accessibility.md`, `references/design.md`,
  `references/hygiene.md`, `references/navigation.md`, `references/performance.md`,
  `references/swift.md`: **adopt**. Adopted `@Environment(\.dynamicTypeSize)`,
  `UIScreen.main` / `displayScale` / `ViewThatFits` / `ConcentricRectangle` guidance, iOS 27
  `UILaunchScreen` and `UIRequiresFullScreen` checks, `ToolbarOverflowMenu` dialog caveat
  and `alert(_:item:)`, `View.if()` ban, `AnyShapeStyle`, unary `List` row identity,
  `AsyncImage` HTTP caching, and `try Date(_:strategy:)` / `DateFormatter` / `formatted()` /
  `String(localized:)` fixes.
- `references/localization.md`: **adapt**. Added upstream localization reference and
  qualified `#bundle` for Xcode 26+ and iOS 15+, retaining `Bundle.module` or
  `Bundle(for: ...)` on older toolchains and targets.
- `references/performance-plus.md`, `references/resizability.md`:
  **adopt**. Added the two remaining upstream references (with `#available` fallbacks intact).
- Upstream root `.claude-plugin/*`, `README.md`, and removed `swiftui-pro/skills/swiftui-pro/`
  nested wrapper: **exclude**. Outside imported skill tree (nested wrapper was already excluded).
