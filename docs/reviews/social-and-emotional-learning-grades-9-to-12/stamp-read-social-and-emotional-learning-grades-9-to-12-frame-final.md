STATUS: PASS
Line: frame social-and-emotional-learning-grades-9-to-12 (trusted final read)

Read in full: docs/courses/social-and-emotional-learning-grades-9-to-12/frame.md (302 lines). Read against: its rows in frames.csv and course-list.csv; all 160 grade 9 to 12 rows of data/progressions/sel.csv; the grade 8 rows they assume (by way of the SEL 6 to 8 frame's grade 8 units); the SEL lens, STANDARD, APPROACH and sel-edges.md; and the AGENTS.md rules. Cross-course weeks were checked against data/plans/calendar.csv and the health, PE, ELA, social studies, math and computer science frames. The frame agrees with frames.csv: 24 units, 256 sessions, 40 minutes, 2 a week, 128 weeks, year. Every owned row is placed once, in its year, in an order the `assumes` allow. Every begun and owned code matches the rows, and the safety and sensitivity controls match the row notes. As found, the frame had 4 FIRM faults: (1) one place gave the wrong health weeks, which contradicted the frame's own health seam and the calendar; (2) a second place did the same; (3) four retrieval lines named grade 8 units by numbers and titles that do not exist, which contradicted the frame's own seam table; (4) the stated split for seven-row units contradicted units 16 and 23. All four were fixed in frame.md. The read now passes.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| frame.md:145 | FIRM | wrong fact / self-contradiction | Unit 1 RS8 note says health grade 9 unit 8 (help and concern) runs "weeks 6 and 7". The frame's own health seam table and calendar.csv put it in week 6 only. | "(help and concern, weeks 6 and 7)" to "(help and concern, week 6)" |
| frame.md:146 | FIRM | wrong fact / self-contradiction | Unit 2 sensitive note says health unit 21 (suicide and self-harm help) runs "weeks 15 and 16". The health seam paragraph and calendar.csv put it in week 16. | "health unit 21, weeks 15 and 16" to "health unit 21, week 16" |
| frame.md:147-150 | FIRM | wrong names / self-contradiction | The Retrieval lines of units 3 to 6 name "grade 8 unit 2 (values and integrity)", "grade 8 unit 5 (communication and conflict)", "grade 8 unit 1 (how I decide) and unit 4" and "grade 8 unit 6 (making a difference)". No SEL 6 to 8 units have those titles. The frame's own seam table numbers them 13 to 18 (Values that cost, and so on). | Each line now names the SEL 6 to 8 units that actually hold the assumed rows: unit 3 "SEL 6 to 8 unit 14 (Values that cost) and unit 16 rows"; unit 4 "SEL 6 to 8 unit 17 (Hard talks and fair deals), unit 14 and unit 16 rows"; unit 5 "SEL 6 to 8 unit 13 (Deciding under pressure), unit 16 and unit 18 rows"; unit 6 "SEL 6 to 8 unit 18 (Improving our school) and unit 16 rows" |
| frame.md:10 | FIRM | self-contradiction | "a seven-row unit 3, 2 and 2", but units 16 and 23 state and teach groups of 2, 3 and 2. Both splits keep the rule of at most three new sub-skills. | Add "(2, 3 and 2 in units 16 and 23)" |
| frame.md:153-168 | SOFT | precision | The grade 10 to 12 "Retrieval only" lines name only some of the earlier-year units the unit's rows assume. Examples: unit 9 leaves out units 1 and 6; unit 10 leaves out 1, 3 and 5; unit 22 leaves out 15, 16 and 17; unit 24 leaves out 14 and 16. The course-in-brief rule (one retrieval prompt per assumed card) still governs. | Name every assumed earlier unit, or say "earlier-year rows, chiefly units ..." |
| frame.md:161 | SOFT | sensitivity note | Unit 17's sensitive cell gives the disclosure line for SO3 only. Row g11-soc-read-feelings also carries the "if a student tells you something" teacher note (SO4). The course-wide Disclosure bullet covers it. | Change "SO3:" to "SO3, SO4:" |
| frame.md:166 | SOFT | sensitivity note | Unit 22's RS9 cell does not repeat the row's "no student plays the unkind part or the one treated unfairly". What students learn does say the teacher or a card plays the unkind act. | Add the row's line to the RS9 note |
| frame.md:167 | SOFT | safety detail | Unit 23's cleanup controls leave out "adults at the front and back" and the permission forms that the Safety bullet names. | Copy the two controls into the RD3 note |
| frame.md:164 | SOFT | role play | Unit 20 SM1's "rehearsed scene" with a supervisor's sharp public correction does not say who plays the supervisor. | Add "the teacher or a card plays the supervisor" |
| frame.md:12, 299 | SOFT | wording | "Claude in Chrome" is a product name in the frame text. The frame is lead-facing, so this is low risk. | Say "the lead's browser check" |
| frame.md:162 | SOFT | wording | Unit 18 (grade 11) names the student's "own group" privilege as seniors' first pick. A junior's own group is not seniors yet. This follows row g11-soc-fair-rules. | Leave, or have the unit plan read it as "next year's seniors" |

Counts: 4 FIRM, 7 SOFT.

For the layer above: none.
For the layers below: none found in what was opened (the scope and sequence was not opened).

Checked:
- frames.csv/course-list: 24 units, 256 days, 40 min, 2 per week, 128 weeks, year, rows grade:9|10|11|12; frame.py: 240 in units + 16 check/respond, 60 unit days a year.
- Per-unit days: 9: 10, 11, 8(+2), 11, 11, 9(+2); 10: 10, 10, 9(+2), 11, 11, 9(+2); 11 and 12 as 9. These match the stated sizes (four of 11, two of 10). Every unit's session range matches its days, and every week range matches its sessions (week = ceil(session/2)). Checks fall at sessions 30/31 (weeks 15/16) and 63/64 (week 32), as calendar.csv has them.
- Short path 32 a year in each grade (6, 5, 6, 5, 5, 5 and 6, 6, 5, 5, 5, 5). The 40-minute split is 5+28+5+2. The shared short-path check is 5+15+13+7.
- All 160 rows are placed exactly once, in the right year, and match the row notes' unit numbers and titles. There are no intra-band `assumes` order faults. All 40 grade 9 rows assume grade 8 rows that sit in the SEL 6 to 8 units the seam table names. The four-year thread table agrees with the placements.
- Group splits in all 24 units are at most 3 new sub-skills per Understanding session.
- Begun codes (grades 9 to 11, all ~ in rows) and owner units are right for every unit. The owned standards of units 19 to 24 equal the grade 12 rows' standard cells, AASL ids included. All 40 CASEL codes exist in casel-5.txt, and the sub-skill abbreviations fit their code meanings.
- Every cross_subject edge of the grade 9 to 12 rows appears in the Cross-subject tables.
- Calendar weeks and placements cited from other courses match calendar.csv and those frames: health units 1, 2, 7, 8, 9, 10, 12, 19 to 21 (after the fixes); PE units 1, 2, 6, 8, 9, 15, 21, 22, 23; ELA 9 to 12 core-link units and days; US History I units 1, 6, 9; US History II unit 7; World History II units 1, 8; US Government units 6, 9; Economics unit 1 (weeks 17 to 18); Algebra I unit 1; Geometry unit 8 (weeks 29 to 32); CS grades 9 to 12 units.
- Health row ids named exist and sit in the health units cited. Shared-step words match STANDARD section 7: the five-part I-statement, the five-step coping plan, the talk turn card plus check-back, and the second push "say it, say it again, move away, tell".
- Facts: Mendez v. Westminster (1947, federal court, Mexican American children, family of Mexican and Puerto Rican heritage); Brown (1954); Morgan v. Virginia (1946, interstate buses); Heart of Atlanta (1964, upheld the Civil Rights Act's public-accommodations ban). Brown is SEL 3 to 5's grade 5 case in unit 15. 8th-grade math teaches two-way tables.
- Safety and sensitivity controls match the row notes: disclosure route, no clinical words, invented cases, no student plays pressure or unkind parts, private pages, health topics pointed to, pilots inside school, and the off-site cleanup only under policy with gloves and no sharps.
- No em dashes; frame.py check names this course with 0 failures.

Not checked: scope and sequence, days.csv, unit plans, days. The dhcc.org communication-tips URL (unit 16) would not open from this sandbox (no response). The Oyez pages remain browser check for the lead.

## Fixed and re-checked
1. Unit 1 (line 145): now "health grade 9 unit 8 (help and concern, week 6) comes after".
2. Unit 2 (line 146): now "suicide and self-harm help is health unit 21, week 16".
3. Units 3 to 6 (lines 147 to 150): now "Retrieval only: SEL 6 to 8 unit 14 (Values that cost) and unit 16 rows and unit 1's stop-think-choose"; "SEL 6 to 8 unit 17 (Hard talks and fair deals), unit 14 and unit 16 rows, the coping plan and the feelings scale"; "SEL 6 to 8 unit 13 (Deciding under pressure), unit 16 and unit 18 rows, unit 1's six steps"; "SEL 6 to 8 unit 18 (Improving our school) and unit 16 rows and the I-statement frame".
4. Inside the 40 minutes (line 10): now "an eight-row unit splits 3, 3 and 2, a seven-row unit 3, 2 and 2 (2, 3 and 2 in units 16 and 23)."
`frame.py check`: 0 failures. Status flipped to PASS.

<!-- read-hashes {"frame:social-and-emotional-learning-grades-9-to-12": {"docs/courses/social-and-emotional-learning-grades-9-to-12/frame.md": "d4207fd9338aa525"}} -->
