STATUS: PASS
RIPPLE: yes: section u09-1 (its record scale and the day 96 retrieval miss response, see "For the layers below")

Line read: delta unit:physical-education-grades-k-to-2:9

## Findings
| Where (file:line) | FIRM or SOFT | What is wrong | The fix (made, or proposed) |
|---|---|---|---|
| docs/courses/physical-education-grades-k-to-2/s09.md:80 | FIRM | The changed record line named a new scale ("shown, shown with help or not yet seen") that does not appear in days.csv. Days 99 and 100 (Check, assess end) say "met, partly or not yet against the child's own baseline, never a rank", and frame.md and scope-and-sequence.md "Assessment pattern" use the same words. The plan no longer named the scale the layer above requires. | Made: "Record each feature as met (shown unaided), partly (shown with help) or not yet (not yet seen)." The days.csv labels come back, the fix job's finer meaning stays, and what is tested does not change. |
| s09.md:30 | SOFT | The day 96 miss response now asks for a two-foot jump "on a soft spot". It is safe and fits the soft-surface rule in field 8 and the unit note. It goes a little beyond the retrieval (a crossing), but it is a reasonable fallback. | None needed. |
| s09.md:80 | SOFT | "Note incomplete actions separately" does not say which mark an incomplete action gets. | Proposed: say whether an incomplete action is marked partly. |

## Fixed and re-checked
- s09.md:80: the scale sentence now names met / partly / not yet, in the days.csv words. Re-checked: the minutes in that paragraph are unchanged (3+3+4+17+2+1 = 30, and 9 + 8 focus minutes = 17). "Compare the slow transfer with the child's day 91 mark" still stands. Day 101's grouping "by observed cue" still fits. No item, day or code changed.

## For the layer above
None.

## For the layers below
- u09-1 (section): if it records "shown / shown with help / not yet seen" with no mapping to met / partly / not yet (days.csv check-day wording), it needs aligning to the plan's sentence.
- u09-1: the day 96 retrieval miss response (straighten the rope, a tiny two-foot jump on a soft spot, then reopen the crossing) should be reflected where the section prints the day 96 instant activity.

## Checked / not checked
Checked: both hunks in context (section 4 table, section 7). Also checked against days.csv rows 91 to 101 (day 96's retrieves k-bounce-throw-tries; check days' scale), frame.md and scope-and-sequence.md "Assessment pattern", the minutes, and the soft-surface safety rule. Not checked: unchanged lines, the section and day files.

<!-- read-kind delta -->

<!-- read-hashes {"unit:physical-education-grades-k-to-2:9": {"docs/courses/physical-education-grades-k-to-2/s09.md": "56fe325356858da5"}} -->
