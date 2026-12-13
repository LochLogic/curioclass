STATUS: PASS
RIPPLE: none

Line read: delta unit:social-and-emotional-learning-grades-k-to-2:14

## Findings
| Where (file:line) | FIRM or SOFT | What is wrong | The fix (made, or proposed) |
|---|---|---|---|
| docs/courses/social-and-emotional-learning-grades-k-to-2/s14.md:121 | SOFT | The three-mark list "shown, shown with help, not yet seen" is run in without quotes or commas between the marks. The routing sentence links it to days.csv day 147's "not yet" correctly. | Proposed: put each mark in quotes. |

No FIRM. The change replaces the two-mark scale with three marks and adds a planning rule: blanks for turns not seen, assisted steps counted as not yet independent, one mark per step. It agrees with day 147, "Reteach the step most marked 'not yet' in at most four small groups", and with the grouping at :123 ("Group by the first missed step", up to four groups). No minutes changed: 10+40+5 outside class stands.

## Fixed and re-checked
none (no FIRM)

## For the layer above
none

## For the layers below
none

## Checked / not checked
Checked: the changed paragraph against days.csv 146 and 147 and against s14 section 7. Not checked: unchanged lines; parent_diff is empty.

<!-- read-kind delta -->

<!-- read-hashes {"unit:social-and-emotional-learning-grades-k-to-2:14": {"docs/courses/social-and-emotional-learning-grades-k-to-2/s14.md": "231c242dada0855a"}} -->
