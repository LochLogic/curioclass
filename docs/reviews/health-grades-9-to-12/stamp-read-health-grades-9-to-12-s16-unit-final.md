STATUS: FAIL
Line: unit health-grades-9-to-12 16

I read docs/courses/health-grades-9-to-12/s16.md in full, with its facts from plan_facts.py. I judged it against the frame's unit 16 row, the goal thread lines and the doing-indicator lines, the scope's unit 16 section, goal-thread slot steps, response-time rule, course-level checks and shorter paths, days.csv days 58 to 62, and the progression row g9-phw-goal-carry-revise with one hop to g8-phw-goal-effect and g8-phw-goal-monitor. I also used the health APPROACH, lens, DEFAULTS and UNIT-PLAN fields. I opened the cited HECAT 2021 PHW module: PHW1.12.1 does cover the emotional and mental health benefits of rest and sleep, so it supports F. One FIRM was found. Day 59 held a 5-minute retry of unit 15's marked check. days.csv's day 58 note and the scope place that retry on the next unit's second day, which is day 60. s15 also places it on day 60, so the two unit plans contradicted each other and the layer above. It is fixed. Everything else matches: the day list, codes, HBOs, retrieval, card withdrawal for day 59's last task, scoring that never rates whether the goal worked or health, the slot steps in order, the course-level checks, the family notes for units 19 to 21 on day 59, and the extension units for a leave-out (10 and 8).

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/health-grades-9-to-12/s16.md:131-132 | FIRM | contradiction (layer above and the s15 unit plan) | The unit 15 retry (5 minutes) sat on day 59. days.csv day 58 and the scope's response-time rule place it on the next unit's second day (day 60), and s15:94 says day 60. | Move "Unit 15 retry 5" to day 60's opening. On day 60, item 4 drops from 8 to 6 minutes and items 5 to 7 from 17 to 14 (5+5+10+6+14+5 = 45). Day 59's freed 5 minutes go to gathering and drafting (5 to 10; 4+3+6+15+10+5+2 = 45). Done. |
| docs/courses/health-grades-9-to-12/s16.md:134 | FIRM (follows from the above) | time | The grade 10 to 12 path's saving of 10 minutes no longer added up after the day 60 change. | Print the directions (5 to 2), flags (10 to 5), Devon (14 to 12): 3+5+2 = 10. Done. |
| docs/courses/health-grades-9-to-12/s16.md:57 | SOFT | item | Item 6's stem ("in terms of rest") and Devon's quote ("I slept longer") nearly give away the use of F. | Ask "What might explain the change at breakfast?" and look for F. |
| docs/courses/health-grades-9-to-12/s16.md:146 | SOFT | APPROACH field | The six to ten words taught in depth are not named (the row's words: carry out, revise, evaluate, sustain). | Name them in U9. |
| docs/courses/health-grades-9-to-12/s16.md:20 | SOFT | wording | "(day 59 note)" points to the wrong home. The slot steps are listed in the scope's goal thread and the slot days' notes. | "(the scope's goal thread)". |
| docs/courses/health-grades-9-to-12/s16.md:99 | SOFT | supplies | The frame's cost ($2) is not stated. | Add "About $2 printing." |
| docs/courses/health-grades-9-to-12/s16.md:117 | SOFT | case | E59 reuses the name Kit from unit 15's check for a different character. | Rename the E59 character. |

Counts: 2 FIRM, 5 SOFT.

For the layer above: none
For the layers below: the section-level pages for day 59 and day 60 must follow the moved unit 15 retry and the new day 60 minutes.

Checked:
- The day list is word for word from days.csv. The header is right. Codes S6.12.4, .5 and .6 and HBO2 and HBO7 on both days.
- Retrieval only, on day 59 (3 minutes, three rows), as days.csv names them.
- The card goes from the teacher to pairs, then is withdrawn for day 59's last task. The check is taken without it.
- Check: items 1 to 3 come from the student's real log (covered content, school-day path). Item 4 is the student's own evaluation. Items 5 to 7 are on Devon's unseen log. There is one facts-in-use item (F) and a valuing item scored on F only. Each item has look-fors and a meet and a miss answer. The scored log entries had feedback and a revision across the slots.
- F's source and year (CDC HECAT 2021, PHW1.12.1) were checked at the source.
- Minutes per day (after the fix), the 40-minute path and the grade 10 to 12 path add up. Marking 90 minutes after class. The response time is self-check 2. Unit 16's own sheets return on day 62 (unit 17's second day).
- Privacy: nothing asks a student to disclose a health result. A missed goal counts as information. There are no weight or food rules. The disclosure steps are present. The family note is in English and Spanish. The sensitive units' notes go home on day 59 with the 18-or-over rule.
- unitplan.py check: PASS on s16.md.

Not checked: section plans, days, items.

The read found 2 FIRM. Fixed in the unit plan and re-checked:
1. s16.md U6 day 59 and day 60 rows: the unit 15 retry moved from day 59 to day 60. Day 59 gather and draft is now 10 minutes. On day 60, item 4 is now 6 minutes and items 5 to 7 are now 14. Both days sum to 45. "self-check 1 and notes 2" now reads "the first self-check and the family notes 2".
2. s16.md:134: the grade 10 to 12 saving now prints the directions (2) so the saving sums to 10.
unitplan.py check: 0 failures on s16.md. Result after fixes: PASS.

As read, the unit failed on the FIRM(s) above; the fixes are filed as a fix-pass read with a final re-check.

<!-- read-hashes {"unit:health-grades-9-to-12:16": {"docs/courses/health-grades-9-to-12/s16.md": "1bd20884bb39df77"}} -->
