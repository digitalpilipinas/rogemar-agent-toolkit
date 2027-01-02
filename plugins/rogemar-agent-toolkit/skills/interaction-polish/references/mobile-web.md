# Make a website feel right on a phone

Use when a web page or web app is built for, changed for, or reported broken on a
phone. Native apps use [mobile craft](mobile-craft.md) instead. Read this file
to the end, then check every row that the changed screen can trigger.

Change only the affected component unless the whole site has the problem. Detect
what the device can do, not its name or width: one device can have touch and a mouse.

| Report | Check first | Keep intact |
| --- | --- | --- |
| Hover look stays after a tap | Limit hover styles to devices with real hover and a precise pointer | Press and keyboard-focus feedback for everyone |
| Flash on tap | Replace the browser highlight only where the control has its own pressed look | Some visible response to touch |
| Screen too tall, bottom button hidden | Use small or dynamic viewport units: dynamic for app frames, small for opening sections | A fallback when supported browsers need it |
| Page zooms when a field opens | Field text at least 16 CSS pixels on touch devices | Pinch zoom. Never disable it |
| Keyboard hides the action or an error | Bring the focused field, its error and the action into the visible area after the keyboard settles | The person's own scrolling |
| Keyboard closes and reopens on submit | Keep focus when a touch submit fails; correct and submit again to test | Keyboard, screen-reader and normal form submission |
| Wrong keyboard or return key | Input type, input mode, autofill and return-key hints | Paste and autofill |
| Tap feels late | Show feedback on press and turn off double-tap zoom on controls | Commit on release so a person can slide away |
| Page refreshes or moves behind a panel | Contain scrolling in a panel that scrolls. Where nothing scrolls, such as a backdrop or short panel, also lock the page behind it while open | Pull-to-refresh on ordinary pages, where people expect it |
| Content under the notch or home bar | Cover the full viewport and add safe-area space once | Landscape and installed-app modes |
| Holding a button selects its label | Turn off selection on that control only | Selecting real content, such as order numbers |
| Sideways carousel drags the page | Prefer native scroll snapping; otherwise tell the browser which scrolling it keeps, usually vertical (`touch-action: pan-y pinch-zoom`), and handle the sideways movement yourself | Vertical scrolling past it |
| Browser bar color looks wrong | One theme color per light and dark mode, updated by any in-app switch | Contrast |

## Verify

Test the changed flow with the keyboard open, with an error, in landscape, and in
installed mode when supported. Browser phone emulation and simulators cannot prove
sticky hover, the real keyboard, browser bars or touch feel. Use a real phone when the
acceptance contract requires it and one is available. Otherwise mark those checks
deferred or blocked and say which parts came from reading code.

Adapted in our own words from Emil Kowalski's
[mobile-native](https://github.com/emilkowalski/skills/blob/f5ea3bc7340940483154e298c5c30905bad43b94/skills/mobile-native/SKILL.md). See [sources](craft-sources.md) and the
[MIT notice](LICENSE.emilkowalski.txt).
