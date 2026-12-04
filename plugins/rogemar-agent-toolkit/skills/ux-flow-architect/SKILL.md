---
name: ux-flow-architect
description: Use for UX architecture across apps and websites involving user journeys, onboarding, navigation, information architecture, core task flows, permission flows, subscription gates, empty states, recovery paths, and reducing friction across desktop and mobile workflows.
---

# UX Flow Architect

Own the journey and state model within the existing task coordinator. Reuse
the current brief and design contract; if either needs clarification, the
installed `design-brief` or `reference-design-contract` method can supply it.
Do not create a second plan or prescribe a visual style before understanding
the primary task. `frontend-design` implements the settled web interface;
OpenDesign application flows keep their project/run state in the native host.

For affected mobile behavior, read [mobile-navigation.md](references/mobile-navigation.md)
only when relevant. These adapted Appllama methods need no subscription or MCP
and use the existing task owner and evidence record.

## Workflow

1. Start from the user's real goal, context, constraints, and frequency of use.
2. Map the current flow from entry point to success, including auth, permissions, network state, errors, and exit paths.
3. Remove unnecessary steps before adding new UI.
4. Design states for first use, returning use, offline/slow network, empty, failed, queued, completed, and destructive actions.
5. Keep navigation predictable and reversible. Avoid dead ends and hidden dependencies.
6. For subscription gates and paywalls, check price expectation before the
   price row: the hero and benefits state outcomes for the user, with
   quotas as supporting detail; plan order and the default selection are
   deliberate; every trial or offer claim in the app comes from the store's
   current offer, with honest no-trial and unknown fallbacks; and the copy
   reads like an established product, not a placeholder. While waiting on
   work the user cares about, show labelled progress rather than a bare
   spinner, but never as a substitute for a good result.
7. When implementing, follow existing framework, routing, and component patterns.

## Priorities

- Fast path for the primary job.
- Clear feedback after every action.
- Honest unavailable and error states.
- Low-friction recovery.
- Domain-specific language and interaction patterns.

## Output

Produce a flow map, friction list, recommended changes, implementation notes, and verification scenarios.
