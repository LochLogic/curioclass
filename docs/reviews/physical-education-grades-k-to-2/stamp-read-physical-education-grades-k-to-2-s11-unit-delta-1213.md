STATUS: PASS
RIPPLE: yes: section u11-1 (its record scale)

Line read: delta unit:physical-education-grades-k-to-2:11

## Findings
| Where (file:line) | FIRM or SOFT | What is wrong | The fix (made, or proposed) |
|---|---|---|---|
| docs/courses/physical-education-grades-k-to-2/s11.md:82 | FIRM | The changed day 121 record line named "shown, shown with help or not yet seen". That contradicts days.csv day 121 (Check, assess end: "met, partly or not yet against the child's own baseline"). It also contradicts the same file at s11.md:86: day 122 groups children as "Partly ..., not yet ..., met ...", which the record no longer produced. | Made: "Record each feature as met (shown unaided), partly (shown with help) or not yet (not yet seen)." |

## Fixed and re-checked
- s11.md:82: the scale sentence now names met / partly / not yet. Re-checked: line 86's grouping (partly, not yet, met) now has its marks again. Day 121's minutes are unchanged (2+4+18+6 = 30, and 6 groups × 3 minutes = 18). The comparison with the child's first try stands. No item or code changed.

## For the layer above
None.

## For the layers below
- u11-1 (section): if it records "shown / shown with help / not yet seen" with no mapping to met / partly / not yet, it needs aligning to the plan's sentence.

## Checked / not checked
Checked: the hunk in context (section 7, day 122's response line). Also checked against days.csv rows 113 to 122, frame.md and scope-and-sequence.md "Assessment pattern". Not checked: unchanged lines, the section and day files.

<!-- read-kind delta -->

<!-- read-hashes {"unit:physical-education-grades-k-to-2:11": {"docs/courses/physical-education-grades-k-to-2/s11.md": "46662805885a61d5"}} -->
