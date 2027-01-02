# Moments and owners

One skill is in charge of each moment. The others add their part and defer the rest.
`tests/test_moments.py` checks that each phrase (one per promised action) appears in
exactly one routing trigger ("Not for ..." sentences are ignored), and that each cited
line names the owner. That proves the wording has one claimant,
not which skill a model will pick. Paths are under
`plugins/rogemar-agent-toolkit/skills/`; line numbers must stay exact.

| Moment | Owner | Trigger phrases | Who defers (file:line) |
| --- | --- | --- | --- |
| A mid-task question, recommendation or risky approval | `ask-the-owner` | asking the owner or decider a question<br>recommending an option<br>approval of a risky change | `create-plan/references/task-framing.md:32` |
| Saying something is done, broken or already decided | `ask-the-owner` | done, broken or already decided | no deferral line needed |
| Status catch-up on pause, return or batch end | `forge-ketchup` | where things stand | `ask-the-owner/SKILL.md:33` |
| Whether to stop and ask, approval, and delivery of approved work | `integrated-workflow` | verified delivery<br>for approved work<br>light checks | `ask-the-owner/SKILL.md:33`<br>`product-design/SKILL.md:17` |
| A decision changes, rejects or replaces earlier work | `decision-follow-through` | a decision changes, rejects or replaces<br>from an older plan or design | `integrated-workflow/references/durable-handoffs.md:100`<br>`project-learning/SKILL.md:18` |
| Before joining branches or closing a phase | `decision-follow-through` | before joining branches<br>closing a phase | `integrated-workflow/references/durable-handoffs.md:100` |
| Writing an order to another agent; a lane stalls, pauses or swaps | `run-agent-lanes` | order to another agent<br>stalls, is paused or changes agent<br>work on the same project<br>lane finishes | `forge-swarm/SKILL.md:22`<br>`agent-collaboration-terminal/SKILL.md:32`<br>`workflow-orchestrator/references/writer-isolation.md:6` |
| One-session fan-out of workers on one bounded task | `forge-swarm` | drain them, and return one report | `run-agent-lanes/SKILL.md:37` |
| Launching an external agent CLI and validating its run | `agent-collaboration-terminal` | CLI sessions from a terminal<br>supervisor validation | `run-agent-lanes/SKILL.md:22` |
| Designing or changing visible UI, up to approval | `product-design` | approved picture<br>designed, changed, drawn, mocked up<br>make it look better | `integrated-workflow/references/ui-ux-implementation.md:13`<br>`frontend-design/SKILL.md:16`<br>`design-brief/SKILL.md:14` |
| Checking the built page against the drawing | `product-design` | built from a drawing<br>checked against one | `integrated-workflow/references/ui-ux-implementation.md:63` |
| Implementing web UI once direction is settled | `frontend-design` | working web interfaces | `product-design/references/record.md:17` |
| Expanding open visual dimensions, or a brief outside a product screen | `design-brief` | visual dimensions<br>desired direction is ambiguous | `product-design/references/record.md:16` |
| Harvesting reusable engineering lessons | `project-learning` | review captured lesson candidates | `decision-follow-through/SKILL.md:32` |
| "Should we build or adopt X?" | `empirical-research` | should we build, adopt or change | `create-plan/SKILL.md:32`<br>`research-synthesizer/SKILL.md:3` |
| Setting or changing project principles | `design-principles` | set or change project principles<br>states a durable preference | `ask-the-owner/SKILL.md:16`<br>`empirical-research/SKILL.md:41` |
| Setting or changing success measures | `project-goals` | set or change success measures | `ask-the-owner/SKILL.md:16`<br>`empirical-research/SKILL.md:41` |
