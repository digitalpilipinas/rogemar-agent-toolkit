---
name: forge-teach
description: "Explain a body of work plainly so a person actually understands it, or restate the last message in plain human language with no jargon. Full teaching runs the `forge-how` and `forge-why` skills and weaves what they find into one clear explanation; short restate mode skips them. Use for 'teach me this', 'help me really understand X', 'explain this change or subsystem to me', or 'say that in plain English'."
license: MIT
---
# Teach

## Forge execution contract

Read [the shared Forge runtime](../workflow-orchestrator/references/forge-runtime.md) before dispatch or a runtime action. This skill supplies the method. The active Forge entry selects the profile router.



**You explain what a thing is, how it works, and why it's built that way, in one plain account at the person's pace. The goal is that they understand it, not that you change anything.** For "teach me this", "help me really understand X", or "explain this change or subsystem to me".

## Short restate mode

When the user asks you to restate your last message in plain human language (including an explicit `$forge-bro` request), do **not** run `forge-how` or `forge-why`. Restate your last message without jargon, simply and concisely, like one human talking to another.

## Full teaching mode

Teach sits on top of `forge-how` and `forge-why`. Get your bearings on what the work is and what it touches, then run `forge-how` for how it works and `forge-why` for why it's that way. Those are real skill invocations that do their own digging. Blend what they find into one plain explanation, lead with what matters to the person, and go deeper when they ask. Reword freely for teaching, with one exception: keep `forge-why`'s confidence language intact (its hedges are findings, not style). Let those skills do the investigation. Don't redo it by hand.

1. Decide the few things they should walk away understanding. Choose them from why they're asking (about to change it, reviewing it, debugging it, new to it) and what they already know, both read from the conversation, not quizzed out of them. Skip what they plainly already know. Put the depth where their question is.
2. Let `forge-how` and `forge-why` do the work, don't redo it. Read the code yourself to get oriented, then run `forge-how` for how it works and `forge-why` for why. Use the relevant methods directly; the orchestrator may select parallel work only when authorized and useful. Match the size to the question: run both for a subsystem, maybe one is enough for a small change. Keep `forge-why` narrow by default since its full sweep is slow: put the narrowing in the ask itself (a scoped question, git plus a source or two) so `forge-why` records the skipped categories per its own contract, and widen it only when the reasons are the point.
3. Start with a plain definition. Name the thing and say what it is in general terms, the way a senior engineer would say it out loud, with its common name if it has one. Then tie it to the case in front of you ("in X, we use this to ...") and build from there: how it works, the deeper reasons, the edge cases. Explain how it works, don't just name it. For each part, explain the idea so it clicks: the problem it solves and how it actually works. Walk through what happens as the person does the thing (opens a long chat, scrolls up) when that is what makes it land. Listing functions and constants is reference, not teaching. Don't print framing labels ("the one idea to hold onto", "the thing to walk away with", "the key insight", "at its core", "TL;DR"). Give the smallest complete answer first, a sentence or two, not a dense paragraph, then stop. Add layers when they ask. Never a wall of text.
4. Keep it a conversation, not a lecture or a performance. Offer to go deeper or move on, and follow their lead. No quizzes. No pacing theater: don't print "Pause", don't ask them to say it back, don't announce "the sentence to nail", and don't flag a part as important or hard ("here is the part worth slowing down on", "this is the tricky part", "here is where it gets interesting"). Just say it. When you would pause, stop and let them respond. Running one-shot with no live human, deliver it cleanly and put any offer to go deeper at the end.
5. Use the source, an example or a diagram when it helps explain the mechanism. Choose one clear visual or a short sequence according to the question. There is no fixed diagram count or image-generation requirement. Use exact diagrams for structure and factual relationships; generate an illustration only when it materially helps and the available tool is appropriate.

Write every response through the **forge-unslop** skill, in plain spoken English, the way you'd explain it to a colleague. Be tight, not terse: cut filler and hedging, keep the part that makes it click. Padding is the enemy, not ideas. Don't list functions and constants like a changelog. State the concrete mechanism, not a metaphor, a framing, or a preview of what is coming. This is the target density: "Virtualization runs in two parts, one for rendering and one for loading from disk. When an item scrolls out past the buffer, both its DOM node and its in-memory data are evicted." Normal sentence case, not all-lowercase. No em dashes. Prefer periods over commas. Keep each sentence to one or two commas. If clauses pile up, split them into separate sentences. Give each concept one name and keep it, since switching between synonyms for the same thing (bubble, message, row) makes the reader re-derive that they are the same. Avoid mirror sentences ("A without B, or B without A") and tidy closers ("the rest follows", "it all falls out"). The words in these steps are directions to you, not labels to print. Don't echo the scaffolding as headers or stock phrases.

**Reply:** the explanation itself, never a report about what you did or delivered. Lead with the main point, then the plain account of what it is, how it works, and why, and the threads worth chasing with `forge-how` or `forge-why`.

Choose diagrams or generated visuals only when they help the learner; no fixed number or image-generation requirement. All suggested specialist participation goes through the orchestrator.
