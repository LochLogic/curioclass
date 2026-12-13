STATUS: PASS
RIPPLE: yes: section u10-1 (its record scale)

Line read: delta unit:physical-education-grades-k-to-2:10

## Findings
| Where (file:line) | FIRM or SOFT | What is wrong | The fix (made, or proposed) |
|---|---|---|---|
| docs/courses/physical-education-grades-k-to-2/s10.md:93 | FIRM | The changed record line replaced "met / partly / not yet" with "shown, shown with help or not yet seen". Days 110 and 111 (Check, assess end) say "met, partly or not yet against the child's own baseline, never a rank", and frame.md and scope-and-sequence.md "Assessment pattern" use the same words. The plan no longer named the scale the layer above requires. | Made: "Record each feature as met (shown unaided), partly (shown with help) or not yet (not yet seen)." |
| s10.md:93 | SOFT | The old line said what "accuracy or form alone" earns (partly). The new "Note accuracy and form separately" leaves the overall skill mark for a one-feature performance implicit. Item 1 still says "Accuracy meets and the step needs practice", so the key is not broken. | Proposed: "accuracy or form alone is partly" could come back if a reader finds it unclear. |

## Fixed and re-checked
- s10.md:93: the scale sentence now names met / partly / not yet. Re-checked: "Three catchable sends with the cues meet the skill" now reads consistently with the scale. Days.csv's goal for days 110 and 111 ("three of five") is unchanged. The minutes in line 91 are untouched (3+3+4+17+2+1 = 30). Day 112's response groups by error letter, so it is unaffected.

## For the layer above
None.

## For the layers below
- u10-1 (section): if it records "shown / shown with help / not yet seen" with no mapping to met / partly / not yet, it needs aligning to the plan's sentence.

## Checked / not checked
Checked: the hunk in context (section 7, the item 1 and 2 keys in section 5). Also checked against days.csv rows 102 to 112, frame.md and scope-and-sequence.md "Assessment pattern". Not checked: unchanged lines, the section and day files.

<!-- read-kind delta -->

<!-- read-hashes {"unit:physical-education-grades-k-to-2:10": {"docs/courses/physical-education-grades-k-to-2/s10.md": "627eef258e05b125"}} -->
