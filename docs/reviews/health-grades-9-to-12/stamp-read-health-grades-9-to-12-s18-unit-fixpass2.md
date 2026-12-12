STATUS: PASS
Line: unit health-grades-9-to-12 18

Lead correction after the trusted re-check of this unit's final-read fixes. The re-check found that fix 2's wording on day 66 (s18.md:142), "teams not delivering first", read as leaving the first team to deliver out of unit 17's re-try, and that s17.md:106 still ran the re-try simultaneously with the teacher. s18.md:142 now reads "(each team does unit 17's 5-minute written re-try from its returned sheets while it waits for its turn or after it delivers, as days.csv day 64 places it)". s17.md:106 was changed to match (reported in health-grades-9-to-12-s17-fix2.md). Minutes unchanged: day 66 is 4 + 7 + 5 + 24 + 5 = 45; with 8 teams × 3 minutes each team waits or has finished for 21 of the 24 minutes, room for the 5-minute re-try. unitplan.py check: 0 failures on s18.md.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/health-grades-9-to-12/s18.md:142 | FIRM (fixed) | a path does not work (fix-induced) | "teams not delivering first" excluded the first team from the re-try days.csv day 64 places on day 66. | Parenthesis replaced with "(each team does unit 17's 5-minute written re-try from its returned sheets while it waits for its turn or after it delivers, as days.csv day 64 places it)". |
| docs/courses/health-grades-9-to-12/s17.md:106 | FIRM (fixed) | unit plans contradict each other (fix-induced) | s17 ran the re-try simultaneously by gap with the teacher; s18 runs it team by team while the teacher records. | Now "written alone while teams wait to deliver (s18.md day 66), each student starting from the first gap on the record sheet" and "With one student, redo the missed step together after the deliveries." |

Counts: 2 FIRM (fixed), 0 SOFT.

For the layer above: none
For the layers below: section 18.1's day 66 plan runs the re-try per team inside the delivery block, written alone, with the teacher's one-student redo after the deliveries.

<!-- read-hashes {"unit:health-grades-9-to-12:18": {"docs/courses/health-grades-9-to-12/s18.md": "e7a3ed22b86f7737"}} -->
