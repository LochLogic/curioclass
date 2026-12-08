STATUS: FAIL
RIPPLE: none
Line: delta ss:social-and-emotional-learning-grades-3-to-5

I read docs/courses/social-and-emotional-learning-grades-3-to-5/scope-and-sequence.md in full and all 192 rows of data/plans/social-and-emotional-learning-grades-3-to-5/days.csv (day, stretch, unit, kind, skills, codes, assess, school_day, retrieves, goal, note). I checked them against the frame as it stands after read 1, where nothing changed, and against the current grade 3, 4 and 5 rows of data/progressions/sel.csv. stamp.py returned an empty parent_diff, so every row was checked as it stands now.

Every unit's days carry the skills and codes of its rows (begun ~ codes in grades 3 and 4, plain codes plus the three AASL ids in grade 5) in the frame's groups and order. Every Understanding day's `retrieves` lists exactly the prior-grade rows its skills assume. Rows the frame's shorthand leaves out are included here, for example g3-sm-have-a-say on day 106 and g4-soc-why-rules on day 149. Check and Respond positions, school days, weeks and the moved sessions (days 122 and 175) match the frame. The four course-level checks' samples match the frame's table.

The goals and notes follow the current row notes. This includes:
- the value step in the chains (days 1, 95, 129)
- the rehearsed repair, help and upstander talks
- the library announcement against a dated schedule (days 117 to 127)
- the step-back case with the teacher alone playing the excluding friend (day 162)
- the school-grounds-only pick-up with gloves and the field-trip rule (days 185, 187)
- the tracker lengths (the two-week log, three- and four-week goals and records, the one-week tests)

One stale claim about the frame was found and fixed. sequence.py check: 0 failures, before and after the fix.

| file:line | FIRM or SOFT | what is wrong | the exact fix |
|---|---|---|---|
| days.csv:23 (day 22 note); scope-and-sequence.md:296-301 (For the lead 4) | FIRM (fixed) | Both said the frame gives unit 3's gratitude wall and unit 8's project two weeks, and called the longer runs a scope departure. The frame now runs the wall sessions 1 to 9 and the project sessions 1 to 8 (four weeks), so the scope made a claim about the layer above that the frame does not support. The schedule itself already matched. | Day 22 note: "(the frame's two weeks from day 22 would close it before they are taught; scope For the lead 4)" became "(the frame's sessions 1 to 9 of the unit, closing before the Check)". For the lead 4 was rewritten as settled in the frame, "Nothing open". |
| days.csv days 1, 4, 133, 134 (notes) | SOFT | g3-sm-calm-down and g5-sm-calm-down end "Students may choose breathing or counting instead". The unit 1 and unit 13 body-tool notes give the room rule but not this choice. Unit 10's days 95 and 98 have it. | Add "a student may choose breathing or counting instead of a stretch" to the body-tool lines on days 4 and 133 (and 1 if kept) |
| days.csv days 165-167 | SOFT | g5-rel-ask-offer-help has the student rehearse offering help to an invented new classmate, with the partner playing the newcomer. Day 165 introduces the offer, but days 166 and 167 rehearse only the asking. | On day 166, add "and offer help to an invented new classmate, the partner playing the newcomer" |

Counts: 1 FIRM, 2 SOFT.
For the layer above: none.
For the layers below: none. No unit plans or day files exist yet, and no `shows` field or sNN.md quotes a changed cell.
The read found 1 FIRM. Fixed in the scope and re-checked:
1. days.csv day 22 note and scope-and-sequence.md For the lead 4 now state the frame's current tracker runs (wall sessions 1 to 9; project four weeks). sequence.py check still reports 0 failures, and days.csv still parses as 192 rows.


As found, before the fix: 1 FIRM (the day 22 note and For the lead 4 contradicted the frame on the two trackers). Filed as FAIL on the text read; the fix is filed as a fix pass and a final re-check.

<!-- read-hashes {"ss:social-and-emotional-learning-grades-3-to-5": {"data/plans/social-and-emotional-learning-grades-3-to-5/days.csv": "6f37613a4d4aa0da", "docs/courses/social-and-emotional-learning-grades-3-to-5/scope-and-sequence.md": "62be94a48e23d547"}} -->
<!-- read-kind delta -->
