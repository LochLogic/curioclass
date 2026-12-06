STATUS: PASS
Line: ss math-grade-2 (trusted final read)

Read cold: docs/courses/math-grade-2/scope-and-sequence.md in full and all 160 rows of data/plans/math-grade-2/days.csv (scope columns only), against frame.md, the course's frames.csv and course-list.csv rows, the 26 grade 2 rows of data/progressions/math.csv, and the shared calendar (data/plans/calendar.csv) for cross-subject claims. Units, day spans, base-lesson accounting, owned-row placement, assessment order, response minutes, check stations and week arithmetic all hold. The read found six FIRM faults: three stale or wrong facts (science school days in the scope and in days.csv, and science check weeks), one place where the scope and days.csv give different minute splits (days 111 to 112), and two of the scope's own claims that the observe rows in days.csv contradict (the focus ledger rule and the shorter-path fold list). All six are fixed in the scope's home. Verdict after fixes: PASS.

| file:line (or days.csv day N) | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| scope-and-sequence.md "Time, evidence" para 2 | FIRM | scope vs days.csv | Says every `observe` row is excluded from the focus ledger. The stated 124 days / 7,440 / 6,015 min only work out if observe days 70 to 72, 80 and 105 to 108 are counted, each with a Focus allocation (55 or 45). Excluding every observe row gives 116 days, 5,615 of 6,960. | Name the 21 closing-window observe days that are excluded. Say that days 70 to 72, 80 and 105 to 108 gather evidence inside full lessons and keep their allocations. With that, 124 days, 6,015 of 7,440, 80.8 percent holds. |
| scope-and-sequence.md Shorter path, para 2 | FIRM | scope vs days.csv | Says no fold-in day is an observation day, but days 71 and 80 are `observe`. | Reword to "closing-window observation day" and state that the evidence embedded in days 71 and 80 moves with their work into days 70 and 79. |
| scope-and-sequence.md Unit 3, last para | FIRM | wrong fact / vs frame | Science plants "school days 102 to 114", habitats "125 to 136", erosion "24 to 55". The frame and the calendar give 80 to 93, 124 to 135 and 18 to 43. | Corrected to 80 to 93, 124 to 135, 18 to 43. |
| days.csv days 7 to 11, 39 to 57 (24 notes) | FIRM | wrong fact / vs frame | The same stale school days appear in the notes ("unit 7 school days 125 to 136"; "school days 102 to 114"). | Replaced with 124 to 135 and 80 to 93 (csv module, other rows untouched). |
| scope-and-sequence.md Stagger para | FIRM | wrong fact | Says science checks are in "weeks 17 and 28 in the current shared calendar". The calendar places them in weeks 20 and 28. | Now reads "science weeks 20 and 28 in the current shared calendar". Separation claims are unchanged and still hold. |
| scope-and-sequence.md Unit 6 response sentence | FIRM | scope vs days.csv | Day 111 is given as 27 teaching + 5 exit, and day 112 as 40 teaching + 5 exit. The day rows say workshop 25 + exit 7, and retrieval repair 5 + workshop 33 + exit 7. | Scope sentence now matches the day rows; each day still totals 60. |
| days.csv days 12 to 16, 19, 22 | SOFT | precision | m2-one-step-problems contributes to `~2.OA.A.1`, but these rows list the plain code. The scope and the day 19 note both state that this is the contribution, not completion. | Accepted. |
| days.csv days 132 to 133 vs 39 to 40, 58 to 59 | SOFT | ledger consistency | Response minutes count toward the major-work numerator on days 132 to 133 but are excluded on the earlier response days. The difference is 20 minutes, about 0.2 points, and stays above 75 percent. | Accepted. |
| days.csv day 110 supplies/safety | SOFT | fit | The time/money/geometry end day lists length spans and cords. | Accepted, for the day layer. |
| days.csv days 137, 141 retrieves | SOFT | ledger | They retrieve the kindergarten rows mk-how-many and mk-shapes-positions, which no m2 row assumes. This is harmless and is not a readiness row. | Accepted. |

Counts: 6 FIRM, 4 SOFT.

For the layer above: none.
For the layers below: the day tables in s01.md and s03.md (and any section plans that copy the notes) still carry the old science school days 102 to 114 and 125 to 136. s04.md and s05.md count days 70 to 72 and 80 as instructional, and s06.md counts days 105 to 109 as instructional. That now agrees with the scope.

Checked:
- 160 rows numbered 1..160. Units 19+19+19+16+16+18+21+12+13 = 153, plus 4 check and 3 respond days = 160. Unit days, weeks (ceil(d/5)) and section boundaries all match the scope; no section is longer than six days.
- Base lessons: 139 kept (17+16+18+15+14+17+18+11+13), 7 cut (1.12, 6.5, 6.10, 6.14, 6.21, 8.6, 8.13), 6 added (days 16, 26, 35, 82, 126, 128), 8 end days.
- All 26 owned grade 2 rows are taught before they are assessed and are assessed on end days 19, 38, 57, 73, 89, 110, 131 and 143. Contributor/owner order holds for 2.OA.A.1, 2.NBT.B.5 and 2.NBT.B.7. Retrieval days and the 27-row prerequisite table match the retrieves column. The grade 1 day file uses all 26 m1 rows, and grade 1 social studies teaches ss1-saving from day 88.
- Focus ledger recomputed: 124 days, 6,015 of 7,440 = 80.8 percent. Station and minute sums are correct on days 39, 52 to 56, 90 to 91, 111 to 112, 132 to 133, 144 to 145 and 148 to 149, and in the 45-minute shorter-path split. Ten folds give 9,600 - 600 = 9,000 minutes, 150 meetings.
- Checks fall in weeks 18 to 19 and 29, with respond days in weeks 19 and 30. The ELA gaps of 14 and 13 school days were checked, and the four subjects' check weeks were checked against data/plans/calendar.csv.
- MP evidence days were checked against the row notes. Worked numbers checked: 25+35+45+15=120; 395+10=405; 4-by-5 array sums.
- sequence.py check: 0 failures (two notes on days 1 and 17). frame.py check: math-grade-2 0 failures.

Not checked: unit plans, section plans, days, items.

The read found 6 FIRM. Fixed in the scope and re-checked:
1. Scope focus paragraph: names the excluded closing-window observe days and the eight observe days that keep their allocations.
2. Scope shorter path: fold-in claim reworded so days 71 and 80 are handled.
3. Scope unit 3: science school days corrected (80 to 93, 124 to 135, 18 to 43).
4. days.csv notes on days 7 to 11 and 39 to 57: science school days corrected.
5. Scope stagger: science check weeks 20 and 28.
6. Scope unit 6: day 111 to 112 minute splits now match the day rows.
SOFT fixes applied: none. Other SOFTs accepted. sequence.py check: 0 failures; gate: 0 new failing lines. Result after fixes: PASS.

<!-- read-hashes {"ss:math-grade-2": {"docs/courses/math-grade-2/scope-and-sequence.md": "d6777dd38c6f2fb5", "data/plans/math-grade-2/days.csv": "c67b3863dcc46d10"}} -->
