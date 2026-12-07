STATUS: PASS
Line: frame social-and-emotional-learning-grades-6-to-8 (trusted final read)

I read docs/courses/social-and-emotional-learning-grades-6-to-8/frame.md in full. I judged it against its frames.csv and course-list.csv rows, the 120 grade 6 to 8 rows of data/progressions/sel.csv (with one hop to the grade 5 and grade 9 rows they name), STANDARD sections 2, 3, 5 and 7, the lens, sel-edges.md, the library placement and the AGENTS.md rules. It also cites neighbor frames and data/plans/calendar.csv, and I checked those citations. The frame is sound. Counts, placement, ladder order, seams, owned codes, standards and session and week arithmetic all hold. As found, it had two FIRM faults. Line 215 claimed no check falls on a core course-level check day, but every year-end check (school day 158) shares that day with ELA, math and, in grade 6 and 7, social studies year-end checks. CALENDAR.md allows this in the week 32 finals week, but the sentence as written was false. Unit 6's safety control covered the grade team and the principal but not the student council, which is the audience the unit itself offers, and the line contradicted the unit. Both are fixed in frame.md. The read as found was FAIL. After the fixes it is PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| frame.md:215 | FIRM | false fact (calendar) | "None falls on a core course-level check day for its grade". Every year-end check (school day 158) falls on core check days: ELA 6/7/8 (157 to 158), math 6/7/8 (158 to 159), world geography I and II (157 to 158). | "No mid-year check falls on another subject's mid-year check day for its grade; the year-end checks sit in week 32, the finals week, which may hold every subject's year-end check (docs/courses/CALENDAR.md, the stagger rule)." |
| frame.md:199 | FIRM | self-contradiction, safety control | Unit 6 offers "a short talk to the student council" (SM7), but its Safety line covers only "the grade team or the principal (grade 5 used the student council)", so the unit's own audience is left out of the control. | "with the teacher present for any talk to the student council, the grade team or the principal" |
| frame.md:196 | SOFT | stale reference | Unit 3 Check set adds: "the hallway case checked that no student plays the one laughing". Unit 3 has no hallway case: the SM1 case is the model before a class display. The cell also ends mid-sentence. | "the display case checked that no character mocks or shames another." |
| frame.md:195 | SOFT | truncated cell | Unit 2 Check set adds ends "shown as one character's". | Add "own, never a group's." |
| frame.md:201 | SOFT | health seam | Unit 8 family activity ("a code word the student can send to be picked up, no questions asked that night") is a ride and safety plan. Health owns that topic (health unit 12; unit 25 "owns the ride plan"), and the unit's own notes keep rides out. | Give a family activity on the unit's own skill (for example, seeing one group choice from another person's side), or leave the code word to health's family note. |
| frame.md:209 | SOFT | sensitivity wording | Unit 16 check item "an unseen team where ways of working differ across cultures" sits uneasily with the frame's rule that each way is one invented student's, never a culture's. | "an unseen team where two invented students' ways of working differ, adapted for" |
| frame.md:22 | SOFT | quantity | "about $55 to $60 a year". The unit costs sum to $55 (grade 6), $53 (grade 7) and $52 (grade 8). For the lead 10 repeats the figure. | "about $52 to $55 a year" (both places) |
| frame.md:11 | SOFT | wording | "Each is also taught and from one published account" has a stray "and". "Two settled changes from history, one a year" is wrong for grade 6, which has none. | "Each is also taught from one published account"; "one each in grades 7 and 8" |
| frame.md:176-177 | SOFT | table precision | Models carried: calm-down steps "Used again: Units 10, 15" leaves out unit 4's retrieval and the leave-out list (units 4, 5, 6, 8). The feelings scale lists unit 13, which does not use it. | Align the "Used again" lists with the unit cells and the Leave-out bullet. |
| frame.md:206 | SOFT | runnable detail | Unit 13 buys six two-minute timers "per group", but its Check runs "in pairs against the two-minute timer" (about 15 pairs). | Say that pairs share a group's timer in turn, or price one timer per pair. |
| frame.md:297 | SOFT | cross-course week | "PE unit 6, grade 6 weeks 21 to 26". The calendar and PE give weeks 22 to 26. | "weeks 22 to 26" |
| frame.md:211 | SOFT | role-play control | Unit 18 RS9 says "its words rehearsed with a partner" but does not say who plays the unkind act. The row says the teacher or a card does, and the notes cover it only in general. | Add "while the teacher or a card plays the unkind act". |

Counts: 2 FIRM, 10 SOFT.

For the layer above: none

For the layers below:
- Unit 1 refers to "the three-card bridge specified on day 1". The day must hold the goal steps, stop-think-choose (grade 5 form) and problem size meter bridge in its first ten minutes.
- Unit plans for units 6, 7 and 16 must name the cited cultural or education source (and, for unit 16, check the communication-tips page) as the frame requires.
- Unit 8's family activity and its candidate check against health's family notes (see the SOFT above).

Checked:
- frames.csv: 18 units, 192 days, 30 minutes, 2 a week, 96 weeks (3 x 32), term year. All match. frame.py notes 60 unit days a year plus 12 check and respond days.
- Unit days: grade 6 10, 11, 8+2, 11, 11, 9+2; grade 7 11, 10, 8+2, 11, 11, 9+2; grade 8 10, 11, 9+2, 11, 10, 9+2. Each year is 64. The two-group and three-group counts match each unit's "Two groups"/"Three groups" and STANDARD section 2. Every group holds 2 or 3 sub-skills. The short path is 4 x 5 + 2 x 6 = 32.
- Session ranges and weeks for every unit (2 sessions a week). Check school days use 2.5n rounded up: 75, 78, 158, 160 and grade 8's 78 and 80. Career school days 3 to 25, 28 to 53, 55 to 75 and 135 to 155 match calendar.csv.
- All 120 grade 6 to 8 rows are placed exactly once, in the right year, and the unit contents match STANDARD section 3's grade table. No foreign row is claimed. Each row assumes only the year before, so there is no intra-grade order risk.
- Seams: all 40 grade 6 assumes match sel.csv and the SEL 3 to 5 frame's units. The band table's units, assumes and hands_on match at both ends. All 40 grade 8 hands_on match the grade 9 rows and the 9 to 12 frame's units.
- Owned standards in units 13 to 18 equal the non-~ codes of their rows, including the three AASL codes, which library-excluded.csv and library STANDARD section 4 place in SEL. All CASEL codes exist in casel-5.txt. Grade 6 and 7 Owned cells are empty.
- Cross-subject: every lean id exists in its progression. ELA, math, CS and PE units match their frames. Health units and weeks match the health 6 to 8 frame's SEL table. Social studies units and days match calendar.csv (world geography II unit 8; civics units 5, 6, 9 and 10). Career units and days match.
- Mid-year check days were checked against every grade 6 to 8 course's mid-year check days: no clash. Respond days 78 (grade 7) and 80 (grade 8) touch the CS 7 and library checks, but respond days are not check days under the stagger rule.
- Facts: 19th Amendment ratified August 18, 1920, "on account of sex"; ADA signed July 26, 1990; Section 504 in 1973; the Indian Citizenship Act of 1924 and the NPS exclusion points. These agree with STANDARD section 5 and the row notes.
- Safety and sensitivity controls against the row notes and STANDARD section 3: the teacher or a card plays pressure and unkind acts; SA3, SA4, SA7 and SA9 are checked on invented cases or private pages; health owns substances, rides, sleep and mental health; the disclosure route is named in every unit; no real platform is named; calm tools have no spiritual framing; SA8 is never taught as belief alone.
- Minutes: 5 + 20 + 5 = 30; the short-path shared session is 5 + 12 + 8 + 5 = 30. Check pages hold at most 6 items (unit 15: 4 + 2; unit 18: 3 + 2).

Not checked: scope and sequence, days.csv, unit plans, days.

## Fixed and re-checked
1. frame.md:215 (Course-level checks). The false calendar claim is replaced with: "No mid-year check falls on another subject's mid-year check day for its grade; the year-end checks sit in week 32, the finals week, which may hold every subject's year-end check (docs/courses/CALENDAR.md, the stagger rule)."
2. frame.md:199 (unit 6, Sensitive topics and teacher notes). The Safety line now reads: "the proposal stays inside the school day, with the teacher present for any talk to the student council, the grade team or the principal."
`frame.py check`: 0 failures. Status flipped to PASS.

<!-- read-hashes {"frame:social-and-emotional-learning-grades-6-to-8": {"docs/courses/social-and-emotional-learning-grades-6-to-8/frame.md": "6a29a6a018af4678"}} -->
