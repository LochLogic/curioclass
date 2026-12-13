STATUS: PASS
RIPPLE: yes: days 353 and 354 (new exit cases) and the record sheet scale

Line read: delta unit:english-language-development-grades-k-to-2:15

## Findings
| Where (file:line) | FIRM or SOFT | What is wrong | The fix (made, or proposed) |
|---|---|---|---|
| s15.md:101, 122 | none | Day 353: "For 51 plus 24, I got to 55. Then I added two tens to get 75." Skipped action is adding four ones (51 + 4 = 55, 55 + 20 = 75); key "Add the four ones to 51 to get 55 first", not-yet "Add two tens" (error B). Correct; fits goal "spot a step it skips". | none |
| s15.md:102, 123 | none | Day 354: 35 + 29 by moving one counter: 34 + 30 = 64. Correct. Child still writes the steps of a new problem (days.csv goal "Make alone: write the steps of a new problem"). | none |
| s15.md:102 | SOFT | Day 354 exit adds a second ask ("Explain the move on the back"); the band rule counts each ask as an item. Also the drawing supplies the strategy, so the child words a given strategy rather than choosing one (still within the goal). | Keep as one ask or count two. |
| s15.md:65, 67, 107 | SOFT | Three-mark scale and renamed columns vs the copied ledger's "seen" or "not yet". | Listed above. |

## Fixed and re-checked
none (no FIRM found)

## For the layer above
- days.csv notes on the check days (and the copied ledger rows in this plan's appendix) say the paper sheet marks "seen" or "not yet", and the respond-day note groups from "not yet" cells. The plan now uses the K-2 band scale (DEFAULTS.md, scripts/defaults.py: "shown, shown with help, not yet seen"). The two upper sources disagree; owner call to bring the days.csv notes (and frame.md lines 95 and 251) to the band scale.

## For the layers below
- Day 353 and 354 exits: new heard case and silent drawing (one counter moved from 35 to 29).

## Checked / not checked
Checked: all changed hunks in context, the arithmetic of both new cases, days 353 and 354 against days.csv goals and notes, copied ledger rows. Not checked: unchanged lines; no timing lines changed.

<!-- read-kind delta -->

<!-- read-hashes {"unit:english-language-development-grades-k-to-2:15": {"docs/courses/english-language-development-grades-k-to-2/s15.md": "c9d0a4bd655def97"}} -->
