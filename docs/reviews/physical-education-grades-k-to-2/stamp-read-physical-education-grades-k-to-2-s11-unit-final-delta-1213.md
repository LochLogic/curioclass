STATUS: PASS
RIPPLE: none

Line read: delta unit:physical-education-grades-k-to-2:11

## Findings
| Where (file:line) | FIRM or SOFT | What is wrong | The fix (made, or proposed) |
|---|---|---|---|
| docs/courses/physical-education-grades-k-to-2/s11.md:82 | SOFT | "partly (shown with help)" on a check day, where the check is unaided; the line does not say what help the teacher may give during the day 121 watch. It is the course default wording (DEFAULTS.md), so it is not a contradiction. | Optional: say partly is used when a cue appears only after a re-demonstration or prompt. |

## Fixed and re-checked
none. The one change, the marking-scale sentence for day 121, leaves the minutes as they were (2 + 4 + 18 + 6 = 30; 6 groups x 3 minutes; 30 seconds per child plus 30 to switch) and keeps the child's own baseline, as days.csv 121 requires. It matches the course default scale and does not conflict with the day 122 grouping, which is still by met, partly or not yet.

## For the layer above
none

## For the layers below
none

## Checked / not checked
Checked: the diff hunk in context (field 7), days.csv rows 119 to 122, and the course default marking wording. Parent diff is empty. Not checked: unchanged parts of the plan.

<!-- read-kind delta -->

<!-- read-hashes {"unit:physical-education-grades-k-to-2:11": {"docs/courses/physical-education-grades-k-to-2/s11.md": "46662805885a61d5"}} -->
