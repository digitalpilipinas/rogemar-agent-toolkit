---
name: visual-qa
description: Use for visual QA of web or mobile interfaces, screenshot review, small-screen checks, safe areas, responsive layouts, dark and light theme validation, export/share-card framing, typography readability, spacing, touch targets, visual hierarchy, first-impression distinctiveness against competitors (squint and logo-swap tests), and product-specific polish.
---

# Visual QA

## Workflow

1. Run the app or relevant preview when possible.
2. Capture or inspect desktop, tablet if relevant, narrow mobile, and small-height views. Use Playwright/browser screenshots or device previews when available.
3. Check safe areas, clipping, scroll behavior, touch targets, icon clarity, loading/empty/error states, and dark/light theme contrast.
4. For generated/exported images or share cards, verify aspect ratio, crop, text wrapping, theme treatment, and output quality.
5. Compare against the product's intended feel, audience, and domain.
6. For a first screen, onboarding, paywall or launch review, run a
   distinctiveness pass (below).

## Distinctiveness Pass

First impressions form within a fraction of a second, and visual appeal
shapes perceived usability and trust. Check:

- **Squint test:** view the first screen blurred or at thumbnail size beside
  two or three real competitors. Report whether it reads as its own product.
- **Logo swap:** imagine a competitor's name on the screen. If nothing feels
  wrong, the concept has not reached the screen.
- **Signature move:** name the one visual element or interaction a user would
  describe to a friend, or report that there is none.
- **Template tells:** default font and icon set used without a choice, the
  same card repeated for every section, a grid of number tiles, glow or
  gradient text, badge labels everywhere, vague headline copy, and
  leftover template chrome such as an unused upgrade block.
- **Sparse data:** the same screens with no data and with one item.

Report each check as pass, fail or unverified, with the screenshot or the
competitor source used. Banning "generic" tends to produce another template;
recommend a specific change tied to the product's concept instead.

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
