STATUS: FAIL
RIPPLE: none

Filed against the text before the fix below (one FIRM: day 357 lost what the children not being heard do). The fix is filed as a separate fix pass and re-checked.

Line read: delta unit:english-language-development-grades-k-to-2:15

## Findings
| Where (file:line) | FIRM or SOFT | What is wrong | The fix (made, or proposed) |
|---|---|---|---|
| docs/courses/english-language-development-grades-k-to-2/s15.md:150 (Class time, Day 357) | FIRM | The cut dropped "while classmates finish and self-check" from the 19-minute talk-visit block on 357. That left the plan with no statement of what the children not being heard do for those 19 minutes. days.csv 357 requires it: "students not being heard finish and check their page against the self-check". The day-list copy is the only place it survived, and field 5's 357 intro does not say it. | Made: restored "19 for talk visits while classmates finish and self-check". |
| s15.md:15 (field 2) | SOFT | The cut of "Step back for independent writing on 354 and unframed oral rehearsal on 355" is covered by the entry-point table (frames through 354, cleared for 355), the goal map for 354 and 355, and the day list. No loss. | none |
| s15.md:17 (field 2) | SOFT | The cut of "in writing (356) and talk (355, 356 or 357)" for MA Expressive is covered by the field 5 tables (355, item 2 on 356, 357) and the item 3 note on 356. No loss. | none |
| s15.md:25 | SOFT | The cut of "On 355 only the picture bank is offered ... At the check keep that bank for 1 and 2" is still carried by the entry-point table for levels 1 and 2 ("Keep the picture bank ... at the check"), by the 355 goal-map exit ("only picture-word help"), by "set pairs and picture banks" on 355, and by the days.csv 354 and 355 notes in the day list. No loss. | none |
| s15.md:170, 172 (field 10) | SOFT | The cut drops "including blank student sheets and a separate teacher key" from what is still to make. Field 8 still lists blank check pages. A separate teacher key is no longer named as a to-make item. | Proposed: name the teacher key again if the word cap allows. |

## Fixed and re-checked
- FIRM at line 150: restored the 357 activity for students who are not being heard, as above.

How I re-checked it: day 357 minutes are still 2 + 19 + 7 + 2 = 30. The other days still add up: 355 is 3+19+6+2 = 30; 356 is 2+5+2+19+2 = 30; teaching days are 4+6+12+5+3 = 30; 358 is 3+4x6+3 = 30. The visit length is still stated with all its parts: 5+35+45+15+10 = 110 s = 1 min 50 s, and ten visits take 18 min 20 s inside 19. No ids, keys, codes or day-list rows changed. `python -X utf8 scripts/unitplan.py check english-language-development-grades-k-to-2`: PASS s15.md, PASS u15-1.md, which includes the word cap.

## For the layer above
None.

## For the layers below
None.

## Late leans
None of the flagged late leans fall in the changed lines.

## Checked / not checked
Checked: the node diff (parent_diff is empty); field 2, the entry-point table, field 5, the goal map, field 7 and field 10 around each hunk; the days.csv rows 353 to 358; and the unitplan.py check. Not checked: lines that did not change, beyond what the hunks touch.

<!-- read-kind delta -->

<!-- read-hashes {"unit:english-language-development-grades-k-to-2:15": {"docs/courses/english-language-development-grades-k-to-2/s15.md": "4eb7518f9973c42f"}} -->
