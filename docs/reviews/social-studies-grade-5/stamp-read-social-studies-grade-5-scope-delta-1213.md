STATUS: PASS
RIPPLE: none

Line read: delta ss:social-studies-grade-5

## Findings
| Where (file:line) | FIRM or SOFT | What is wrong | The fix (made, or proposed) |
|---|---|---|---|
| data/plans/social-studies-grade-5/days.csv:55 (day 54) | SOFT | Days 52 and 55 keep "use covered held forms only in the exit part", but day 54 does not. It never had the phrase, and its new note names the covered Exit box items explicitly, so nothing is lost. | Optional: add the phrase so the three rows match. |

The day writer changed only the note column, on days 52, 54 and 55. Every part of the change is correct and fits the scope:
- The ids and placements match items.csv. Each X52a, X54a and X55a is an "exit" item on paper. Each X52b, X54b and X55b is a "practice" item marked "Covered Exit box on Side 2. Reveal with the half slip and judge as independent paper". X54c is marked "Exit box, covered until exit; judged with ticket". So "alone on half slip" and "in covered student-page Exit box, revealed together" are accurate.
- The change keeps the scope terms on each row: "exit: half" on all three rows; the kept Northwest Ordinance candidate on day 52 (scope-and-sequence.md:69); and, on day 54, "personal finance light touch, no added day" (scope-and-sequence.md:13), the checked deflation facts and the invented price quantities.
- The goal, codes, kind, assess, exit and check_min columns are unchanged.
- The pattern matches the earlier day 50 note (X50a in a covered Exit box, revealed with the ticket).
- Day 53 is still marked compressible, so the shorter-path list at scope-and-sequence.md:14 still holds.

## Fixed and re-checked
none (no FIRM)

## For the layer above
none

## For the layers below
none

## Checked / not checked
Checked: the days.csv rows 50 to 57 (scope columns, not `shows`); scope-and-sequence.md lines 13, 14, 24, 65 to 69; s04-X50 to X57 in data/plans/social-studies-grade-5/items.csv. The scope-and-sequence.md file itself did not change. Parent diff: empty. Not checked: the `shows` column (not this layer's).

<!-- read-kind delta -->

<!-- read-hashes {"ss:social-studies-grade-5": {"docs/courses/social-studies-grade-5/scope-and-sequence.md": "0f8391d7e0133b05", "data/plans/social-studies-grade-5/days.csv#-shows": "6ca1a6e33ae8254b"}} -->
