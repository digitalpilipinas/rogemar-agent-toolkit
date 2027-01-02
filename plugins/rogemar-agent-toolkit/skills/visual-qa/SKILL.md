---
name: visual-qa
description: Use for visual QA of web or mobile interfaces, screenshot review, small-screen checks, safe areas, responsive layouts, dark and light theme validation, export/share-card framing, typography readability, spacing, touch targets, visual hierarchy, and product-specific polish.
---

# Visual QA

## Workflow

1. Run the app or relevant preview when possible.
2. Capture or inspect desktop, tablet if relevant, narrow mobile, and small-height views. Use Playwright/browser screenshots or device previews when available.
3. Check safe areas, clipping, scroll behavior, touch targets, icon clarity, loading/empty/error states, and dark/light theme contrast.
4. For generated/exported images or share cards, verify aspect ratio, crop, text wrapping, theme treatment, and output quality.
5. Compare against the product's intended feel, audience, and domain.
6. When there is an approved drawing, compare part by part, not by eye alone: same colour space, sampled colour values, the code line and token or opacity behind each difference, every component state, and every theme the product has. A picture that looks alike is not a match.
7. Also check what was approved but is not on the screen. Report each part as match, differs, or not checked.

## Required checks by situation

When a row applies, read its file in full and complete each applicable step:

| The change | Read and do |
| --- | --- |
| Shows names, numbers, lists, images, statuses or translated text | [stress-data.md](references/stress-data.md) |
| Loads content late, changes labels or numbers in place, adds errors, banners or dialogs, or is reported to jump | [layout-stability.md](references/layout-stability.md) |

Skip a row only when it does not apply, and say so in the existing record.

## Review Heuristics

- No text overlap, tiny controls, awkward truncation, accidental horizontal scroll, or decorative clutter.
- Screens should support repeated real-world use, not just polished hero screenshots.
- Visual delight should serve the workflow.

For explanatory diagrams, also inspect label/connector collisions, readable
source relationships, accessible SVG names, and export fidelity. Keep the original
source and report meaningful omissions. An attractive diagram is not proof of
its factual claims. These checks adapt Diagram Design's methods; see the
[vector integration and attribution](../vector-asset-pipeline/references/diagram-design.md).

## Output

Give prioritized UI defects, exact screen/state, suggested fix, and whether a visual re-test is needed. For targeted versus routine capture, see
[verification efficiency](../workflow-orchestrator/references/verification-efficiency.md).

## Optional delegation guidance

The orchestrator may assign a read-only visual reviewer when screenshots,
responsive states, themes, or flows can be inspected independently. Provide
the target states, viewport/device scope, expected behavior, and evidence
format. Pass the parent model and reasoning ceilings; do not allow a visual
worker to exceed them. The main agent owns reconciliation, implementation
authorization, and the final visual re-test.
