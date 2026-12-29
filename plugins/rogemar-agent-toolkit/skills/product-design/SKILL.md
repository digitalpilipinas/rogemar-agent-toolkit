---
name: product-design
description: Take visible UI from purpose to approved picture to built page, without generic results. Use whenever visible UI (a screen, page, card, modal sheet, icon, cover art, picture, animation or UI state) is being designed, changed, drawn, mocked up, built from a drawing or checked against one, and for "make it look better" or "less generic". Use it for small asks too ("just add an empty state", "fix this spacing"); step 0 sizes them. Not for non-visual code, backend state, spreadsheets or docs.
---

# Product design

One loop from purpose to built page. Each step leaves something visible in the
[design record](#record-and-hand-off). A step with nothing in the record counts
as not done. Small changes (a Fix, or one part or state on one screen) may skip
the record: do the steps as best you can and say what is unchecked.

Order of authority: the decisions of the person who owns the product, then its
written product rules, then platform and accessibility rules, then this skill,
then outside tips. Where a rule here does not fit, break it and say why in one
line. This skill approves nothing and grants no permission. Approval stays with
the existing decision maker, under integrated-workflow when installed, otherwise
the project's approval rules.

## 0. Size the job

| Job | Steps | Directions |
| --- | --- | --- |
| Fix: an approved part, no new choice for anyone | 1, 7, 8 | none |
| Change: an existing screen or a missing state | 1 to 9 | one |
| New surface or new look, direction still open | 1 to 9 | three |

A missing state is a Change, not a Fix. An approval or earlier decision that
already covers it still counts.

## 1. Look at today

Look before saying there is nothing. Find the built screen (run it, or read the
code and say it was not run), the drawings, where each drawing's approval is
recorded, the decisions, and the shared components and tokens.

**Record before going on:** what you found with paths, or "none, searched X".
For each drawing and each state in it: approved (where it says so), not
approved, or unknown. Approval of a page does not cover every state.
If records disagree, note both and carry it to step 6.
Open [compare.md](references/compare.md) rules C1 and C2.

## 2. Purpose and content

**Record before going on:**
- one line: who, where they are, what they came to do;
- each fact on screen and where it comes from. Cut what cannot be supplied;
- three samples: full, thinnest, none, with the longest words and largest
  numbers; plus account, connection and unfinished-work states that change it;
- anything private that the screen would show.

Open [states-words.md](references/states-words.md).

## 3. Concept and references

**Record before going on:**
- one concept sentence that would be false for a competitor;
- what you will reuse: components, pictures and pages, by name and path;
- references actually opened (up to eight), each with one detail you saw, what
  you keep and what you change.

Open [taste.md](references/taste.md). For a Change inside an approved look, the
concept is the approved one: quote it, or write it from the approved pages and
mark it proposed. Outside references are then optional.

## 4. Draw

Draw at the smallest real target size, with the real fonts, the step 2 samples
and every theme. Compose from the named parts. Draw the floating bars and the
keyboard where they will sit. Mark every new thing as proposed.

If you cannot render a picture, write the screen as an ordered list of parts
(component, words, state) and say it is a written design, not a picture.

Open [layout-type-colour.md](references/layout-type-colour.md). Also open
[motion.md](references/motion.md) if anything moves, and
[pictures.md](references/pictures.md) if there is art or an icon.

## 5. Check your own work

Open your picture and look. Run the "Check" line of each rule that applies. With
a written design only, every check that needs a picture is unverified.
Put it beside the approved pages closest to it. If someone who did not draw it
can look, ask them for faults, not for approval.

**Record before going on:** each check as pass, fail or unverified, and the fix
for each fail. A check you did not run is unverified.

## 6. Record the decisions

Show the drawing beside today with the same data. Record each design decision
with its source. Ask only about material choices that no approval or earlier
decision covers, under the existing approval rules, with your recommendation
(wording: ask-the-owner). Do not decide what the owner has not.

**Record before going on:** the answer in their words, or the earlier decision
that already covers it, and which file is now the baseline and which it replaces.

## 7. Build

Map each drawn part to a component, token or asset. Note a part with no match;
do not build a new look-alike. Ask only if step 6 requires it. Hand the specialist work over ([record.md](references/record.md)).

**Record before going on:** the map, and the states that are not built yet.

## 8. Compare built with drawn

Open [compare.md](references/compare.md). A picture alone does not prove a match.

**Record before saying done:** one line per element as match, drift or
unverified, for every theme, with full and thinnest data.

## 9. Close

Check the same fault on other screens and every screen that shares a changed
part. List replaced designs still in the product. If the fault can come back,
propose one automatic check (suggestion).

## Record and hand-off

Keep one design record in the task's own record, not a second design document.
Unless the change is small, start it first and show the filled lines in your reply.

```text
Job: fix | change | new
1 Today: built ... | drawings and approval ... | decisions ... | parts ...
2 Purpose: ... | facts and sources ... | samples full/thin/none ... | private ...
3 Concept: ... | reuse ... | references (seen, keep, change) ...
4 Drawing: path or "written only" ... | proposed items ...
5 Checks: pass ... | fail and fix ... | unverified ...
6 Choices and answer: ... | baseline ... replaces ...
7 Map: part -> component/token/asset ... | specialists ...
8 Compare: element, theme, data -> match | drift | unverified
9 Elsewhere: ... | replaced designs left ... | check proposed ...
Skills called: ...
```

Specialists that take over: [record.md](references/record.md). Method origins and
third-party terms: [sources.md](references/sources.md). Inside integrated-workflow,
its UI/UX reference still owns candidate identity, device gate status and the
hand-off to independent code review.
