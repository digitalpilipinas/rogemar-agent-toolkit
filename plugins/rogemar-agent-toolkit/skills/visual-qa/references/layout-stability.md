# Stop content from jumping

Use when a change affects loading, late data, images, fonts, changing labels or
numbers, errors, banners or overlays, or when someone reports that a screen jumps.
A person should never miss a button because something else loaded.

Read this file to the end. For one visible jump, use the cause table, fix it, and
check the empty, longest and error states. For a whole flow or app, do every step.

## What counts

Movement is fine when it directly answers what the person just did, such as opening
a section. It is a defect when data, a font, a banner or a late response causes it.
A result that lands well after the tap still counts.

## 1. Reproduce it slowly

List the affected routes and flows. Start cold, with a slow connection and no cache,
at phone and desktop widths, or on the supported devices for a native app. Watch the
load, then wait for late arrivals. Next, submit an invalid form, change each dynamic
label, pass from 9 to 10, filter a list, open a dialog, and leave the screen open
for a banner. Keep sign-in details out of recordings and logs.

On the web, the browser's layout-shift entries name what moved. They miss movement
made with transforms, inside other sites' frames, off screen, and text that changes
width without moving a neighbor. Watch a recording too. On native, use a recording
or the project's UI test tools. Reuse installed tools; a new dependency needs the
task's authority.

## 2. Find the cause

The item that moved is usually innocent. Look at what changed size above or beside it.
Group jumps with one cause so one shared fix covers them.

| Changed late | Make the final size known by |
| --- | --- |
| Image, video or embed | Setting its dimensions or aspect ratio before it loads |
| Web font | A fallback with matching measurements generated from the font files, not guessed |
| List or card data | A placeholder with the real component's spacing, line height and likely row count |
| Filter, sort or next page | Keeping the previous result visible, marked as updating |
| Optional notice | Deciding its place up front, or using an overlay that covers nothing needed |
| Number or timer | Equal-width digits and room for the longest realistic value |
| Button label or spinner | Making room for its longest translated label, without a fixed pixel width |
| Selected or hover style | The same border and text width in every state |
| Error message | Reserved room, or a place that does not move the action being tapped |
| Scrollbar or dialog | A stable scrollbar space |
| Server and first client draw | The same session, theme, locale and layout in both |
| Older messages added above | Keeping the reader's position |

## 3. Fix the cause

Change the shared component where possible. Do not hide the page, delay content or
fade over the jump: that only slows it down. Reserved space must not leave a
confusing hole when content never arrives. Announce changed status text to screen
readers, and keep enlarged text able to grow.

## 4. Prove it

Repeat the same route, width, speed and steps. Keep before and after evidence.
Report each cause, the affected controls, the fix, and anything inferred or untested.
A control that moves under a finger is the most serious. Check that no new jump began.

Adapted in our own words from Emil Kowalski's
[fix-layout-shift](https://github.com/emilkowalski/skills/blob/f5ea3bc7340940483154e298c5c30905bad43b94/skills/fix-layout-shift/SKILL.md). See [sources](craft-sources.md)
and the [MIT notice](LICENSE.emilkowalski.txt).
