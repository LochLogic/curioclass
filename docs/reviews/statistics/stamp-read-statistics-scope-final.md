STATUS: PASS
Line: ss statistics (trusted final read)

Read cold: docs/courses/statistics/scope-and-sequence.md in full and every row of data/plans/statistics/days.csv (scope columns), against the frame (docs/courses/statistics/frame.md, its frames.csv and course-list.csv rows), the 22 stat- progression rows in data/progressions/math.csv, the grade 12 section of docs/RUBRIC-MATH-HS.md, DEFAULTS.md and the standards files. Structure, arithmetic, unit spans, check and respond days, readiness, retrieval, owned codes and the minutes line all agree with the frame and rows. The read found 11 FIRM, all of the same kind: a data pick, assessment case or safety control the frame places in a unit that days.csv dropped or contradicted, plus two false statements in the scope. All 11 were fixed in the scope's home and re-checked. Verdict after fixes: PASS.

| file:line (or days.csv day N) | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| scope-and-sequence.md:21 (Minutes) | FIRM | false claim | Says "The frame planned about 995; the difference is the retrieval tasks, which the frame's sum left out." But the frame now counts the same 1,020 minutes, retrieval tasks included. | Sentence replaced with "This is the frame's count." |
| days.csv day 97; scope-and-sequence.md:5, :59 | FIRM | contradicts frame | The frame says to read the seat-belt survey's estimate, confidence level and both published endpoints, explain clustering or weighting, and use the microdata sample for the calculation when no site-list sample exists. Day 97 read only "estimate and margin" and, as its fallback, read the published margin only with no calculation. | Day 97's goal and note now read the estimate, level and both endpoints beside the classroom SRS margin and explain clustering or weighting. The fallback is the frame's: read the published interval and calculate from the microdata sample. The scope intro and unit 7 sentence were changed to match. |
| days.csv day 52; scope-and-sequence.md:43 | FIRM | frame data pick dropped | The frame's unit 4 compares Mendel's 5,474/7,324 with the model's 3/4. Day 52 said the ratios are "from theory, not data". | Note now sets the 3/4 model probability beside Mendel's observed fraction, 5,474 of 7,324 (about 0.747), with the test waiting for unit 9. The scope unit 4 sentence was changed to match. |
| days.csv day 64 | FIRM | frame data control dropped | S-MD.A.4 named the table without the frame's 2024 table B08201, its estimates 002E to 006E over 001E, or the cap at four. Without the cap the expected value cannot be computed as the frame defines it. | Goal and note now name the cap (outcomes 0 to 4, read as the expected capped count) and the table, estimates and year. |
| days.csv day 115 | FIRM | frame assessment case dropped | The frame puts a short case on the unit 7 sitting: a small p-value, a small estimated difference in percentage points and a stated practical threshold. Day 115 named only "statistical against practical significance". | The case was added to the CUR-ST.13 prompt. |
| days.csv days 124 to 126; scope-and-sequence.md:79 | FIRM | contradicts frame | Paired stations were drawn "from the national station list". The frame draws them from the list of matched identifiers with a valid normal in both releases and limits the conclusion to that list. | Notes now sample from the eligible matched list and analyze later minus earlier, with the conclusion for stations on that list. The scope unit 8 Cycle was changed to match. |
| days.csv day 137 | FIRM | claim beyond the source | The frame names the goodness-of-fit test's independence assumption (253 plants), the expected counts and the limited conclusion. The day carried none of them. | Note adds the assumption, the 253 plants, expected counts of 5,493 and 1,831, and a conclusion limited to compatibility with the model. |
| days.csv days 139, 141 | FIRM | wrong source / control dropped | The national sample of about 400 was cited as "unit 7 source", which is a single state's file. The frame's 2024 one-year national person file, its pre-draw filter (valid mode other than working from home, JWMNP, JWDP) and the conclusion limit were missing. | Day 139's note names the 2024 file, the filter and the conclusion limit. Day 141 inherits it, with the limit stated. |
| days.csv day 144; scope-and-sequence.md:85 | FIRM | frame data pick dropped | Slope inference was taught on no named random sample. The frame (unit 9 and the Source map) places a random sample of 40 records from the Abalone file for the interval and test. | Note adds the abalone sample, the variables, the target slope and the order of the condition checks. The scope unit 9 sentence was changed to match. |
| days.csv day 48; scope-and-sequence.md:105 | FIRM | safety control dropped | Missing from days.csv and the scope: the rule for a student aged 18 or older (family note received directly, own participation choice), which is in both the frame and the stat-investigation-project row, and the conclusion limits for each kind of approved plan. | Day 48's note adds the rule and both conclusion limits. The scope unit 10 Sensitivity sentence adds the rule. |
| scope-and-sequence.md:143 (For the lead 3) | FIRM | false fact | Says calendar.csv "still shows the frame's spread". It already shows the written days: held days 47, 48, 70 and 71, Check 3 on days 149 to 151. | Now states that the calendar shows the written days, with a note to resync after any change. |
| scope-and-sequence.md:5 | SOFT | disagreement | Fluency CUR-ST.2 is said to enter the opening "from day 15", but day 8 names it. | Fixed (same line): "CUR-ST.2 from day 8". |
| days.csv day 149 | SOFT | weighting | The frame weights the audit-and-choose items to units 7 and 8. The five picked codes come from units 3, 5, 6 and 7 (the fluency station covers 7 and 8). | Accepted. |
| days.csv days 44, 90, 149 | SOFT | wording | The reference "(Collect once)" is unexplained. | Accepted. |
| scope-and-sequence.md Shorter path, day 87 row | SOFT | precision | Day 87 folds into the openings of days 88 to 90, which are a sitting and a check day. | Accepted. |
| days.csv day 147 | SOFT | precision | The frame's sitting detail (an unseen random sample, with design, linearity, spread and shape checked before interpreting) is only summarized. | Accepted. |

Counts: 11 FIRM, 5 SOFT.

For the layer above: none.
For the layers below:
- Unit plans s04, s05, s07, s08, s09 and s10 should follow the changed day notes: Mendel's fraction on day 52; B08201 capped at four on day 64; the seat-belt endpoints and fallback on day 97; the practical-importance case on day 115; the eligible matched station list on days 124 to 126; the Mendel assumption on day 137; the 2024 national file and its filter on days 139 and 141; the abalone sample on day 144; the adult-student rule on day 48. Not opened.
- The frame's Source map reserves a lap-times student draw for unit 3. No unit 3 day names it. source-map.csv was not read.

Checked:
- Units: 17+13+13+9+19+11+24+19+13+13 = 151, plus 9 check and respond days, gives 160 at 50 minutes, 5 a week, 32 weeks. Spans match the frame and calendar.csv: unit 5 is days 58 to 78 less 70 and 71 (19 days); unit 10 is days 47, 48, 70, 71 and 152 to 160 (13 days).
- Weeks are (day-1)//5+1 for every span, the checks (9 to 10, 18 to 19, 30 to 31) and the held days.
- Minutes line: review days are 5.5 (days 2, 3, 5, 6, half of 8, 12) + 2 (18, 19) + 1 (31) + 3 (50 to 52) = 11.5, so 575 minutes. Retrieval tasks on days 25, 36, 49, 79 and 130 give 50. Readiness gives 20; openings at most 375. Total 1,020 of 7,550 = 13.5 percent, under 1,132.5.
- Readiness on day 1 and day 46 (assess=readiness). Every Seams retrieval is placed (5, 6, 12, 18, 19, 25, 31, 36, 49, 79; openings on 58, 93, 99, 138, 142; task on 130).
- All 22 rows are placed. Every owned code is taught before its sitting, assessed on its unit's end day, with the S-MD.B.5 lettered parts named. Unit 5 has two sittings (days 69 and 77). No code is claimed from another course. All codes exist in the standards files.
- Day kinds are valid, Fluency follows teaching, and no score comes from a first-teaching day. Respond days list every code that was checked.
- Facts: Mendel 5,474 + 1,850 = 7,324, and 0.75 × 7,324 = 5,493 / 1,831. B08201 _002E to _006E are 0 to 4+ vehicles. Polio trial 1954 / Francis 1955; Ezekiel 1930; Azzalini and Bowman 1990 (299 records); the 1982 cent metal change; climate normals 1961 to 1990 and 1991 to 2020. Abalone: 4,177 records, doi:10.24432/C55C7W.
- Practices match the C3 column. The Senior folds match the frame's order. The Shorter path totals 10 days and 500 minutes.
- sequence.py check statistics: 0 failures before and after. frame.py check: statistics 0 failures.

Not checked: unit plans, section plans, days, items.

The read found 11 FIRM. Fixed in the scope and re-checked:
1. Minutes paragraph: the false 995 comparison removed.
2. Day 97, scope intro and unit 7: seat-belt estimate, level, both endpoints, clustering or weighting, and the frame's fallback.
3. Day 52 and scope unit 4: Mendel's observed fraction beside 3/4.
4. Day 64: 2024 B08201 with the cap at four.
5. Day 115: the practical-importance short case.
6. Days 124 to 126 and scope unit 8 Cycle: the eligible matched station list and the conclusion limit.
7. Day 137: the independence assumption, expected counts and the limited conclusion.
8. Days 139 and 141: the 2024 national file, its filter and the conclusion limit.
9. Day 144 and scope unit 9: the abalone random sample for slope inference.
10. Day 48 and scope unit 10: the adult-student participation rule and the conclusion limits.
11. Scope For the lead 3: the calendar statement corrected.
SOFT fixes applied: the CUR-ST.2 fluency start day (scope line 5). Other SOFTs accepted. sequence.py check: 0 failures; gate: 0 new failing lines. Result after fixes: PASS.

<!-- read-hashes {"ss:statistics": {"docs/courses/statistics/scope-and-sequence.md": "5807b67c22a94ed2", "data/plans/statistics/days.csv": "464c25b0d2572d4d"}} -->
