---
name: forge-ketchup
description: "Give a read-only update when work pauses, the owner returns after a break or the owner asks where things stand. Also use when a batch of agent work ends, such as a slice or review round; list decisions waiting for the owner, and let ask-the-owner put each question."
license: MIT
---
# Catch the owner up

Use the [shared Forge runtime](../workflow-orchestrator/references/forge-runtime.md).
Keep this update read-only. Do not edit files, launch an app, start work, post
a message elsewhere or act on a recommendation.

## Check what changed

Start at the owner's last message before this update. Agent reports and
notifications do not reset that point. If the earlier message is missing, say
how far back the evidence goes. Compare the requests with the work, reviews
and handoff. Check the current state of affected changes, tests and jobs
where access permits. Check numbers against their sources, flag corrections
and mark anything you cannot confirm as unknown.

## Give the update

Open with what needs the owner's attention, or say nothing does. If nothing
changed and nothing is waiting, stop there.

- Explain the effect on people in plain words. Aim for under 100 words before
  the decisions. Give each request a short line saying what finished, failed,
  is running or remains unchecked. Work awaiting approval is still open.
  Leave out hashes, file paths, commands, build numbers and test counts
  unless the owner needs them to act. Never invent labels for pull requests,
  branches or agents. Use names the owner knows. Skip work that changed
  nothing for the owner. Keep decision details out of the summary.
  Put work you can do yourself on a separate line.
- Show existing screenshots or clips inline when useful and safe to share.
  If a visible change lacks a screenshot or clip, describe it and say "No screenshot yet."
  A small diagram can explain a dependency. Use only known facts, never a
  mock screen as evidence. Skip charts of status or decisions.

## Decisions waiting on you

Use this list as the source of questions for the owner. Include every open
choice, approval or access step only they can resolve, even from before the
last message. Exclude settled questions and work you can do yourself. If
there are none, say so once. Never invent a decision to fill the list.

Ask each question once. Give your recommendation, the evidence, what could
go wrong and what must happen first. When waiting costs more than a delay,
explain what it blocks or costs. Flag steps that cannot be undone.
For alternatives, explain what each gains and costs compared with today.
Group items that need the same decision, riskiest first.
Name each item, its effect, risk and supporting evidence, with a link if
available. Never replace a list with a count or an item with a link.
Keep enough detail to decide from the reply alone, even for a long list.
A recommendation grants no approval.
