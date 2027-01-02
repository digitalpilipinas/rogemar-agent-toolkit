# Build drags, swipes and sheets

Use when building, changing or fixing anything a person drags, swipes, flings, holds
or dismisses. Applies to web and native. Read this file to the end, then complete
every applicable step. Prefer the platform's or installed library's own sheet,
swipe action or reorder control before writing a custom one.

## 1. Write the gesture down

Name what moves, the allowed direction, the limits, what completes it, what cancels
it, and the button or keyboard action that does the same job. Decide how it shares
touches with scrolling and nested controls. A hidden gesture is never the only way.

## 2. While the finger is down

- The item follows the finger directly. No easing, delay or spring.
- Start from where the item is on screen now, including halfway through an animation.
- Past a limit, move less than the finger instead of stopping dead.
- Keep per-frame work off the app's render path: use the platform's gesture state,
  or move the one element directly on the web.
- Drive linked effects, such as a dimmed background, from the same progress value.
- Begin only after a small movement in the intended direction, so taps and scrolls
  still work.

## 3. When the finger lifts

- Decide from distance and speed together. A short quick flick can complete it.
- Direction matters: a flick back means cancel, even past the distance limit.
- If the finger stopped before lifting, treat its speed as zero. Averaged speeds can
  hide a rest or a late change of direction.
- Continue at the release speed and settle. Bounce belongs to movement the person
  threw, not to a button press.
- A system cancellation, such as a call or scroll takeover, returns to rest. It never
  completes the action.
- Close a sheet or panel toward the side it came from. Send a swiped-away row or card
  the way it was swiped. Finish fully off screen before removing it.
- With reduced motion, keep following the finger, then settle without bounce, fling or
  long travel. Do not turn the gesture off.

## 4. Interruptions

The person can catch, reverse or repeat at any time. Redirect the running movement
from its current position and speed. Do not use an animation that restarts from its
first frame on something a finger can touch. Fire the action once, even after a fast
repeat, and do not remove a surface before its exit ends.

## 5. Hold to confirm

Progress runs evenly, since it shows time. Letting go or sliding away cancels at once. On
the web, check the finger's position as it moves: a touch stays tied to the control, so
a "pointer left" event may never come.
Run the action from the hold timer, not from the end of an animation. Each hold starts
at zero. Offer another confirmation for people who cannot hold.

## 6. Verify

Try slow drag, flick, flick back, rest then lift, past the limit, second finger, catch
mid-close, rapid repeat, scroll conflict, and system cancel. Repeat with reduced
motion, screen reader, keyboard where it applies, and right-to-left when directions
mirror. Record values used and why they suit this product; numbers from another app are
only a starting point. Code reading cannot prove feel. Use the required device or mark
that check blocked or deferred.

Adapted in our own words from Emil Kowalski's [gestures](https://github.com/emilkowalski/skills/blob/f5ea3bc7340940483154e298c5c30905bad43b94/skills/gestures/SKILL.md). See
[sources](craft-sources.md) and the [MIT notice](LICENSE.emilkowalski.txt).
