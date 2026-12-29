---
name: forge-principle-attack-the-premise
description: "Apply after two or more fixes sharing a premise fail the same check. Name the premise and run a discriminating experiment before another fix."
disable-model-invocation: true
license: MIT
---
# Attack the Premise

## Forge execution contract

Read [the shared Forge runtime](../workflow-orchestrator/references/forge-runtime.md) before dispatch or a runtime action. This skill supplies the method. The active Forge entry selects the profile router.

When two or more fixes assume the same thing and fail the same check, examine the shared assumption before trying another variation.

1. Write the premise, failed attempts, observed failure and a plausible alternative explanation.
2. Choose the smallest rerunnable check whose possible outcomes distinguish those explanations. State the expected result for each before running it. At least one result must be able to show the premise is false.
3. For an imbalance among actors, measure per actor when that distinction matters. Include relevant workload, timing, sample count and uncertainty. For other bugs, use the measurement appropriate to the mechanism.
4. Compare observation with prediction. Concentration can motivate tracing the assignment of work; it does not establish causation. An even distribution does not conclusively eliminate a cause: a shared fault, short sample or hidden dimension may mask it. If the evidence contradicts the premise, look for what the failures share that it did not predict.
5. Keep the evidence, revise the hypothesis and make the smallest authorized change that the result supports. Verify the original failure again. An unavailable or inconclusive experiment remains a gap.

Example: two load-balancing fixes leave timeouts unchanged. Measure queue wait and service time per worker under the same load before changing the scheduler again. Equal timeout counts alone cannot rule out scheduling if every worker shares the same queue lock. A relevant next check compares lock wait with service time; it does not blindly rotate worker roles.
