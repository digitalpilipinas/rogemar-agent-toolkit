# Make several movements feel like one

Use when two or more things move because of one event: a list appearing, a view swap,
a step-by-step flow, a row leaving while others close the gap, or a panel with moving
content. Applies to web and native. Read this file to the end, then do each
applicable step. For how several parts relate and when each starts, this file takes
precedence over general stagger values elsewhere; the project's own tokens still win.

## 1. Cut first

List everything that moves and give each one a job:

| Job | Treatment |
| --- | --- |
| Lead | The one thing to notice. It moves first and furthest |
| Support | Follows with less movement |
| Background | A gentle fade, or nothing |
| Still | Everything else |

Two leads mean the screen's priorities are unclear; fix or report that first. Do not
animate a container and then its contents as well: a sliding panel
brings finished contents with it. Things people open many times a day, or by keyboard, appear at once.

## 2. Choose how each pair relates

- **Together** is the default: parts of one object, or changes with no meaningful order.
- **Overlap** when order helps reading or shows cause and effect. Start the next before
  the last ends. Keep the whole group short, and do not make long lists wait row by row.
- **One after the other** only if showing both would look broken, such as two dense
  views or items passing through each other.
- **Carry** the contents by moving their container when they belong together.

An item that leaves gives up its space at once, so neighbors move while it fades. Parts
of one component use related timings. Base order on importance, not code order. Even,
identical delays tend to look mechanical; vary delay or distance by importance.

## 3. Tie effects to the right moment

Attach each small effect to the press, the landing or the settle it explains, never to a
guessed delay. Skip the build-up on a repeated action. Larger size
changes may need more time than small ones. Use the project's motion tokens.

## 4. Direction and leaving

Forward and back move in opposite directions, mirrored for right-to-left layouts. Exits
are simpler and shorter than entrances, and go together. Closing something that was
opened reverses the way it came in; moving forward a step sends the old view onward.

## 5. Interruption and access

Nothing visible waits for the sequence before it can be used. Trigger it twice quickly,
reverse it midway, and switch views during it. Stop or redirect the running movement;
never stack a second run, leave two views on screen, or lose focus. With reduced motion,
remove delays and travel: show an entering group at once, and switch views directly. Attention loops are rare, stop
during use, and can be paused.

## 6. Report

Name the lead, what was kept still, each relationship and why, and the interruption
results. Watch it at normal speed and slowed down. Say what could not be judged from code.

Adapted in our own words from Emil Kowalski's [choreograph](https://github.com/emilkowalski/skills/blob/f5ea3bc7340940483154e298c5c30905bad43b94/skills/choreograph/SKILL.md).
See [sources](craft-sources.md) and the [MIT notice](LICENSE.emilkowalski.txt).
