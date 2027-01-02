# Stress a screen with real-world data

Use when a change adds or alters a screen or component that shows data: names,
numbers, lists, images, statuses or translated text. Sample data usually flatters
a layout. This check looks for what a real account would break.

Works for web and native apps. Read this file to the end, then do every step that
applies and record the result of each.

## 1. List what the screen shows

For each value, write its source, whether it can be missing, and its longest or
largest allowed value from the schema, form or API. Include values that are easy
to miss: counts in titles, relative dates, badges, button labels, avatars, tooltips
and the length of the list itself. No limit anywhere, or a form limit that differs
from the stored limit, is a finding.

## 2. Build believable extremes

Use values a person could really have, or the exact stored limit. Random letters
prove nothing. Never use a real person's data. Spread different problems over the
first few rows so one look shows many of them.

| Kind | Try |
| --- | --- |
| Text | A long double surname, a one-letter name, a long address with no spaces, a name that starts with an emoji, accents, a tall script, a right-to-left name |
| Missing | No photo, no role, no date, a photo that fails to load, an odd photo shape |
| Numbers | 0, 1, a value needing separators, a negative, many decimals, the largest allowed |
| Time | Just now, years ago, a future date, another time zone, the day clocks change |
| Lists | None, no search results, one, one screen plus one row, the realistic maximum |
| Labels | A translation about a third longer, every status value the code allows |

## 3. Feed it through the normal data path

Change the fixture, mock, preview data or API stub. Do not edit the layout to cause
a failure. If a switch between normal, extreme, empty and single-item data helps,
keep it out of production builds and show that it is absent there. A native project
can use previews or a debug-only launch option. Never write test data to a shared
or production service.

## 4. Look at it

Check the component at its real width, the narrowest and widest supported layouts,
enlarged text (200% on the web, the largest accessibility text size on a phone),
and dark or right-to-left layouts when supported. Say which results you saw running
and which you inferred from code.

| Symptom | Usual cause |
| --- | --- |
| Round photo turns oval, badge wraps | A fixed item is allowed to shrink |
| Text leaves its box, or pushes a button off screen | The text column is not allowed to shrink below its content, or to wrap |
| Identical-looking shortened file names or addresses | The end was cut, but that is where they differ |
| Lonely dash or blank line | A missing value still draws its row |
| "1 members" | Plural form is fixed in the text |
| Raw `NaN`, `null`, long decimals | Value shown without formatting or a missing-value rule |
| Accents or tall letters clipped | Line height too tight, or clipping on the text box |
| Scrolling a long list stutters | Every row is built at once |

Decide per field whether to wrap, shorten or limit lines. Wrap what identifies
something. Shorten secondary text only if the full value can be reached by touch,
keyboard and screen reader. Do not shorten amounts, dates or values people compare.

## 5. Report, then fix within authority

For each break give the field, the value that caused it, what happened, severity and
the smallest fix. Separate real choices, such as wrap or shorten, from plain defects.
A review request stops at the report. During approved implementation, fix in-scope
defects, then recheck normal, extreme, empty and single-item data. Keep the fixture as
a regression test when the project has a place for it. Also say what already held up.

Adapted in our own words from Emil Kowalski's [break-ui](https://github.com/emilkowalski/skills/blob/f5ea3bc7340940483154e298c5c30905bad43b94/skills/break-ui/SKILL.md).
See [sources](craft-sources.md) and the [MIT notice](LICENSE.emilkowalski.txt).
