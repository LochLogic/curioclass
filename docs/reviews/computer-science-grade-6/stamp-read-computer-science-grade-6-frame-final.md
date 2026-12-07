STATUS: PASS
Line: frame computer-science-grade-6 (trusted final read)

Read docs/courses/computer-science-grade-6/frame.md in full against its frames.csv and course-list.csv rows (pins 38:89), the 18 grade 6 rows of data/progressions/computer-science.csv, their grade 5 assumes and grade 7 hands_on (one hop), the computer science lens, STANDARD.md, the edges file, data/plans/calendar.csv and the CSTA id and statement files. Unit count, days, minutes, sessions a week, weeks and term agree. All 18 owned rows are placed once, the in-grade order holds, every assumes and hands_on matches the seam tables, and all 19 codes exist and fit. As found, the read was FAIL on seven FIRMs. The stated day-to-school-day rule (2.5 n, rounded up) contradicted the frame's own pinned dates and the calendar. The pin was misstated, and the year-end check's day 158 was called off every core check day when ELA, math and social studies check on it. "All seventeen" models were said to go on to grade 7, but block-and-text-view does not. The device check lesson ran about 40 minutes inside a 33-minute device session. Unit 3 session 1 missed the owner row's controlled comparison (a reference reading, with rounding held fixed). All seven are fixed in frame.md.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| frame.md:17 and :281 | FIRM | contradicts self and layer above | "course day n falls on school day 2.5 n, rounded up (week n/2, rounded up)" gives day 37 on school day 93 and day 39 on 98, but the frame states 87 and 92 (calendar.csv agrees: days spread evenly around the pin) | State that days fall about 2.5 school days apart, spread evenly on either side of the pinned day 38, near week n/2 |
| frame.md:35 | FIRM | claim not supported | Says days 37 and 38 are both pinned to 87 and 89; course-list `pins` is 38:89 only | "day 38 pinned ... to school day 89 and day 37 falling on school day 87" |
| frame.md:38 | FIRM | false fact (calendar) | Year-end check "off every core check day", but school day 158 holds the ELA, math and social studies year-end checks | Day 155 off every core check day; day 158 in the finals week, which may hold every subject's year-end check (CALENDAR.md rule 3) |
| frame.md:305 | FIRM | contradicts self and calendar | "unit 1 ends on day 15 (school day 38, week 8)"; calendar.csv and the frame's spread give school day 36 | "school day 36, week 8" |
| frame.md:258 | FIRM | contradicts progression | "All seventeen go on to grade 7"; block-and-text-view is in no grade 7 row, and grade 7 carries block-program as its stand-in | "Sixteen go on to grade 7; block-and-text-view ends here ..." |
| frame.md:275 | FIRM | cannot run in its minutes | Mid-year lesson one (day 37) is a device session, about 40 minutes of items (6+6+16+12), but a device session teaches about 33 of its 45 minutes (line 20) | About 34 minutes: DC-21 5, DC-22 5, DC-23 14, DC-24 10 |
| frame.md:266 | FIRM | depth below owner row notes | g6-precision-metadata notes ask for a whole- against tenth-degree reading compared with a supplied reference at one time point, then hourly against by-the-minute logs with the rounding held fixed; session 1 changes precision and granularity at once | Session 1 adds that comparison (reference reading, then rounding held fixed, hourly and by-the-minute logs on a short afternoon peak) |
| frame.md:268 | SOFT | depth | g6-computing-eras notes ask for one way a role continued or changed and how the actors' interaction shaped a technology; session 6 asks only for a comparison of roles (session 5 does cover how actors influenced one another) | Add to session 6: "naming one way a role continued or changed and how the actors' interaction shaped a technology" |
| frame.md:27 to 28 | SOFT | wording | Unit 6 "owns four single unplugged rows", but g6-devices-industry uses a simulator on one screen (session 4) | "four rows, all unplugged but one screen day" |
| frame.md:241 | SOFT | precision | block-and-text-view is "used again" in unit 4 session 2, which is a classifier with no program | Drop "unit 4 session 2" |
| frame.md:304 | SOFT | stale marker | Pending(calendar.csv sync), but calendar.csv already carries 15, 11, 10, 7, 7, 8 and the check days | The lead clears the Pending at the next sync |
| frame.md:166 | SOFT | fact precision | NASA's biography calls Dorothy Vaughan the first African-American supervisor (acting head in 1949) at the NACA, where the frame says "the agency's first African-American manager" | Word it as on the NASA page when the scope writes the card |

Counts: 7 FIRM, 5 SOFT.

For the layer above: none

For the layers below:
- The scope and sequence should place unit 3 session 1's reference-reading and held-rounding comparison, and the trimmed mid-year lesson one minutes (5, 5, 14, 10).
- Day dates in the scope and sequence follow calendar.csv (unit 1 ends on school day 36), not a 2.5 n rule.

Checked:
- frames.csv: 6 units, 64 days, 45 minutes, 2 a week, 32 weeks, year. Units are 15+11+10+7+7+8 = 58, plus 4 check and 2 respond days = 64. Teaching days are 13+9+10+5+5+8 = 50 = 64-4-4-6. 58/18 is about 3.2 a row.
- Session counts per unit match the teaching days. End-of-unit and respond days are 14/15, 10/11, 6/7 and 6/7.
- calendar.csv school days and weeks for every unit and check match the frame's weeks. 87 and 89 are clear of every grade 6 core and after-core check day.
- All 18 rows are placed once. The order is variable-types, then procedures and inclusive-collab, then model-algorithm, then careers-ct. Each grade 5 assumes matches the seam table, and each grade 5 unit's days match calendar.csv. Each hands_on matches the grade 7 table.
- 17 owned codes and 2 `~` partial codes exist, and the statements fit. MS has 45 ids, and the split is 17/15/13 per STANDARD.md. The partial codes are not scored.
- Seventeen models are listed. Their grade 5 model_out sources were checked against the progression.
- Rotation is 4 x 8 minutes in a 33-minute device session. Year-end lesson one is 4 x 10 minutes on paper.
- Facts checked: Python's type error on "5" + 5; SSA punched cards in the 1930s and a computer in 1955; Vaughan with West Area Computing from 1949 and FORTRAN; ARPANET funded by the US defense research agency; rounding 20.4 to 20.
- frame.py check: 0 failures, 3 Pending notes.

Not checked: scope and sequence, days.csv, unit plans, days.

## Fixed and re-checked
1. Line 17: "course days fall about 2.5 school days apart, spread evenly on either side of the pinned day 38 (scripts/frame.py, data/plans/calendar.csv), so course day n falls near week n/2."
2. Line 281: "this course's days fall about 2.5 school days apart around the pinned day 38, as data/plans/calendar.csv lists them."
3. Line 35: "course days 37 and 38, day 38 pinned (data/plans/course-list.csv `pins`, lead calendar pass 2026-11-26) to school day 89 and day 37 falling on school day 87"
4. Line 38: "weeks 31 and 32: day 155 is off every core check day, and day 158 is in the finals week, which may hold every subject's year-end check (CALENDAR.md rule 3);"
5. Line 305: "unit 1 ends on day 15 (school day 36, week 8)"
6. Line 258: "Sixteen go on to grade 7; block-and-text-view ends here, since grade 7 writes in the text view with blocks only as a stand-in (block-program)."
7. Line 275: "Lesson one, day 37 (about 34 minutes, inside a device session's set-up and shut-down)", with items of about 5, 5, 14 and 10 minutes.
8. Line 266, unit 3 session 1: "at one time point a whole-degree and a tenth-degree reading are compared against a supplied reference reading, then, with the rounding held fixed, an hourly and a by-the-minute log are compared on a short afternoon peak"

`frame.py check`: 0 failures. Status flipped to PASS.

<!-- read-hashes {"frame:computer-science-grade-6": {"docs/courses/computer-science-grade-6/frame.md": "38bd6bcfb5eb0cf2"}} -->
