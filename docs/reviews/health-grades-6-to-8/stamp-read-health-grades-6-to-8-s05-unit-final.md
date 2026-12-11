STATUS: FAIL
Line: unit health-grades-6-to-8 5

I read docs/courses/health-grades-6-to-8/s05.md in full, along with its plan_facts view. I judged it against the frame's unit 5 row, the frame's Models carried table, the Readiness, Course-level checks and Cross-subject sections, the scope-and-sequence unit 5 section and course-level checks, days.csv days 21 to 26, and the progression rows g6-phw-prevent-illness-injury and g6-aod-alcohol-drug-facts with one hop each way. I also read APPROACH.md, the health lens, UNIT-PLAN.md and the AGENTS.md read rules. There is no DEFAULTS.md for this course. The day list matches days.csv word for word. Days, kinds, codes, retrieval days, the mid-year check as the end-of-unit assessment, the vaccine and substance controls and the HBO lists all agree with the layers above. I confirmed the grade 8 survey figures in field 10 against the federal release: 11 percent alcohol and 8 percent cannabis, past 12 months, 2025. One FIRM was found: days 21 and 23 gave only 6 and 7 minutes to retrieval, but the scope and sequence sets a 10-minute retrieval task. That is fixed. The verdict as found was FAIL. After the fix it is PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s05.md:110, :112 | FIRM | contradicts the layer above (time) | The scope and sequence ("The 45 minutes") says a unit's first or second day opens with a 10-minute retrieval task. Day 21 gave 6 minutes to two retrieval rows plus repair, and day 23 gave 7. | Day 21 changed to 5 + 10 retrieval + 10 facts and model + 12 pair practice + 6 exit + 2 = 45. Day 23 changed to 5 + 10 retrieval + 10 facts and survey + 12 pair work + 6 exit + 2 = 45. |
| s05.md:50, 54-66 | SOFT | time, tight | The unit 5 part of day 25 asks for 13 written answers (1a to 1i, 2a to 2d) in 14 minutes, about 65 seconds each. Full-sentence answers would run past 200 words. It fits only because brief phrases are accepted. | Keep "a few words per fact link suffice" in front of students. Consider letting 1c to 1h be one phrase each. |
| s05.md:66 | SOFT | item | Item 2d needs exact recall of the survey figures (11 and 8 in 100, grade 8, past year) with cards away. This leans toward fact recall. | Accept "a small share of grade 8 students" plus the window, with figures optional. |
| s05.md:55, :58 | SOFT | item giveaway | The 1b prompt names all four routes. The case text for 1e ("the venue has a fridge", "the tap water is unsafe and there is sealed drinking water") points straight to the answer. | Ask for the route from "the places at the show" without listing them, and drop the fridge line. |
| s05.md:29 | SOFT | wording | The plan says unit 25 days 117 and 118 "use the substance facts", but those days retrieve grade 7 rows. Unit 5's facts reach unit 25 only through unit 12. | Say "through unit 12". |
| s05.md:115 | SOFT | scope | Day 26 is the course respond day for units 1 to 5, but its allocation names only unit 5's letters. | Add a line that groups from units 1 to 4 items use those units' moves. |
| s05.md:129 | SOFT | APPROACH field | The teacher's-own-views note (assumptions the topic may touch, and one way to keep them out) is only implied in "Privacy and help". | Add one line on the teacher's own views about vaccines and substance use. |

Counts: 1 FIRM, 6 SOFT.

For the layer above: none
For the layers below: none (no section plan files exist for unit 5).
Generator notes (scripts/unit_skeleton.py, not faults of the unit): the field 5 skeleton line lists NHES.S1.8.3 under "Owned codes on no assessment day of this unit", because it does not count the day 25 course check that the frame makes this unit's assessment. The frame Models carried table names no model for unit 5, so the skeleton says "no model". The plan's risk-ranking card is its own.

Checked:
- The day list matches days.csv (script compare); unitplan.py check passes.
- Header days, school days, weeks and kinds agree with days.csv.
- Codes, the ~ practice code on day 23, and HBO numbers checked against hecat-topics.txt and the frame row.
- Retrieval rows and days agree with days.csv `retrieves` and the frame seam. No readiness check is due.
- Mid-year check as the end-of-unit assessment; the day 24 practice gets written feedback and is not scored.
- Card carried and withdrawn before solo work; the decision and refusal handoffs.
- Facts and sources in field 10. The 2025 survey figures were confirmed against the NIH news release.
- Safety: no real medicine or alcohol, written offers only, vaccines as a plain fact, no stories asked.
- Time arithmetic for days 21 to 26.
- Exit items: one ask each, new cases, error letters registered.
- Family note in English and Spanish, with the 18-and-over line.
- APPROACH fields: three objectives, the skill steps, the dated facts, the situations and the words.

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. s05.md field 7, rows for days 21 and 23: retrieval raised to 10 minutes each. Model and pair minutes rebalanced to keep 45.
unitplan.py check: 0 failures on s05.md. Result after fixes: PASS.

As read, the unit failed on the FIRM(s) above; the fixes are filed as a fix-pass read with a final re-check.

<!-- read-hashes {"unit:health-grades-6-to-8:5": {"docs/courses/health-grades-6-to-8/s05.md": "5e65b0e1efb5a8bf"}} -->
