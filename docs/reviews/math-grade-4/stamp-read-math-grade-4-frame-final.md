STATUS: PASS
Line: frame math-grade-4 (trusted final read)

Read docs/courses/math-grade-4/frame.md in full against its frames.csv and course-list.csv rows, all 27 grade 4 rows of data/progressions/math.csv (with the grade 3 and grade 5 rows for `assumes` and hand-offs), the math lens, RUBRIC-MATH-K8.md, AGENTS.md "Reads and stamps" and DEFAULTS.md. No hard fault found: unit and day counts, lesson arithmetic, row placement, standard coverage, `assumes` order and seams all hold, so the frame passes with soft notes only.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
| --- | --- | --- | --- | --- |
| docs/courses/math-grade-4/frame.md:23-28, 192 | SOFT | major-work line not shown | The frame sets the 6,240-minute (65 percent) target but never states the full numerator; it leaves "tally the remaining 25 days" as an instruction. My estimate: 5,455 assured (5,100 + 175 + 180 = 5,455) plus about 600 on unit 2 to 5 and 8 assessment/respond days, about 420 on the 7 review days and 120 to 240 on unit 6 and 7 assessment/respond days, about 6,600 to 6,700 (69 to 70 percent). That is reachable, but the 5,100 figure is tight: the 101 lesson days outside units 1 and 9 hold 6,060 minutes, and roughly 1,000 of them are supporting or additional (unit 6 measurement, unit 7 patterns, unit 3 line plots, unit 8 formulas). | State the estimated full numerator over 9,600 in the Major work bullet (for example "about 6,600, 69 percent, to be confirmed at unit-plan stage") so a reader can see the line is cleared. |
| docs/courses/math-grade-4/frame.md:40, 55, 235 | SOFT | sequence claim not verifiable | Day 100 (the ours facts day) is the 5th day of unit 7 (days 96 to 110), so base lessons 6.1 to 6.4 come before it. The frame calls it "after patterns and before multi-digit multiplication", but the m4-multiply-multidigit row puts that row in IM unit 6 lessons 3 to 12, which would place two multiplication lessons before day 100. Lessons 6.3 and 6.4 may be multiples-of-ten work, which would make the wording loose but defensible. I could not open the base text store to check. | Check im-g4-lessons.csv. If 6.3 and 6.4 are multi-digit multiplication, either move the ours day to day 98 or say "before partial products". |
| docs/courses/math-grade-4/frame.md:145 | SOFT | wording | "Additive and supporting-free geometry last" misuses "additive": the clusters are additional (4.MD.C, 4.G.A), and "additive" is the 4.MD.C.7 property, which makes the phrase confusing. | Change it to "Additional-cluster geometry last". |
| docs/courses/math-grade-4/frame.md:22, 137-145 | SOFT | rubric gap 4 (extensions) | Line 22 says the Check set adds column names "one extension for students ready for more", but every unit names its candidate extension and then drops it, so the frame leaves no extension in place. | Either keep one light extension per unit or reword line 22 to say the extensions were considered and dropped, and name where depth comes from (for example the locker investigation). |
| docs/courses/math-grade-4/frame.md:83, 85 | SOFT | seams completeness | Two grade 3 hand-offs are not named in the Seams table: m3-multiples-of-ten to m4-multiply-multidigit (it appears only in Models carried) and m3-mult-div-problems to m4-area-perimeter-formulas (the unit 8 row lists only m3-area-multiply and m3-perimeter). | Add "unit 7, m4-multiply-multidigit" to the m3-multiples-of-ten row and add m3-mult-div-problems to the unit 8 area-perimeter row. |
| docs/courses/math-grade-4/frame.md:169-170 | SOFT | cross-subject citation | W.4.1 is opinion writing with reasons, not "a claim". L.4.6 is general academic and domain-specific vocabulary, and the frame's "precise comparison words" stretches it. | Reword to "W.4.1, an opinion supported by reasons" and "L.4.6, domain-specific words". |
| docs/courses/math-grade-4/frame.md:17 | SOFT | clarity | The frame calls only days 57 and 127 "full response days", yet days 112, 155 and 156 (course-level respond days) and every unit respond day except 44 and 76 are also full. The sentence reads as if they were the only ones. | Say "Every respond day except 44 and 76 is a full response day". |

Counts: 0 FIRM, 7 SOFT.

For the layer above (row citations I could not verify against the base text; none blocks the frame):
- m4-mixed-numbers notes cite "IM grade 4 unit 3 (lessons 8 to 15)". That overlaps m4-line-plots-eighths (13, 14) and m4-tenths-hundredths (15 to 19). Lesson 3.15 opens tenths and is placed in unit 4. The range may be loose.
- Several rows cite IM lessons that the frame cuts as optional: m4-tenths-hundredths (3.19), m4-unit-conversion (5.18) and m4-multistep-problems (6.25). Also, m4-multistep-problems cites "unit 6 (lessons 12 to 25)", which overlaps the multiplication and division lessons. These may be citation looseness rather than false facts.
- The m4-patterns row puts patterns in IM unit 6 section A, and the m4-multiply-multidigit row starts multiplication at 6.3. If section A runs past lesson 2, these two rows disagree.
- The m4-multiply-multidigit notes say "Keep one area picture from m4-area-perimeter-formulas through this row", but the formulas row is owned later (unit 8). This is not an `assumes` link, so no order fault, but the phrasing implies the reverse order.

Checked:
- frames.csv row (9 units, 160 days, 60 minutes, 5 a week, 32 weeks) against the frame. Unit days 8+17+19+11+19+19+15+15+22 = 145, plus 15 course-level days = 160. frame.py check: "frame math-grade-4: 0 failure(s)".
- Day ranges derived (U1 1-8, U2 9-25, U3 26-44, U4 45-55, check 1 56/57, U5 58-76, U6 77-95, U7 96-110, check 2 111/112, U8 113-127, U9 128-149, review 150-152, check 3 153-154, respond 155-156, review 157-160). Every named day (9, 14-18, 39, 44, 48, 49-54, 57, 58, 66-73, 68, 76, 77-79, 86, 100, 105-107, 119-126, 127, 132, 139, 140, 145-148, 153, 154) falls in its claimed unit. Week 31 for check 3 holds.
- Lesson arithmetic: unit lesson days 6+15+14+9+17+17+12+12+20 = 122 base, plus 5 ours = 127, plus 18 assessment/respond days = 145. 125 required lessons in units 1 to 8 with 3 merges = 122 days. Source map rows 124 keep + 10 merge + 15 cut = 149 lessons, and 31 ours rows (5 + 18 + 4 + 4) reproduce. 7 review days from 9 lessons.
- Minutes: 127 x 60 = 7,620. 160 x 60 = 9,600. 65 percent = 6,240. 5,100 + 175 + 180 = 5,455. 160 - 127 - 8 = 25.
- All 27 grade 4 rows are placed exactly once. No other grade's row is claimed. Every grade 4 CCSS code and lettered part is covered by the stated content. The partial codes (~4.OA.A.3 in unit 6, ~4.NF.B.3d in unit 3) are owned elsewhere as stated.
- Same-grade dependencies run in order: factors before equivalence, units 2 and 3 before tenths, unit 5 rounding before multistep, lines before angles before protractor, lines before classify.
- Readiness and retrieval match the g+1/g+2 rule: m2-money and m2-unit-size get readiness; the m2 place-value rows and m2-halves-thirds-fourths get retrieval, since grade 3 rows use them.
- The grade 3 seams match the hands_on fields. The grade 5 hand-offs match the grade 5 `assumes` fields. The grade 7 and 8 skips match the rows.
- Practices MP1 to MP8 match the unit table.
- Course-level checks sample only standards already taught.
- Math facts checked: the factor-pair procedure, the vans example (47 = 8 x 5 + 7, 6 vans), 84 = 8 x 10 + 4, 3/10 + 4/100 = 34/100, conversion examples, fluency grades (4, 5, 6), 5.NF.B.5b equivalence, 6.NS.C.6b reflections.

Not checked: scope and sequence, days.csv, unit plans, days. Also not checked: the base text store (S:\ path, im-g4-lessons.csv) for IM lesson titles, optional status and section edges; the day-level source map; the other courses' day numbers in Cross-subject; docs/courses/CALENDAR.md.

## Edit after this read (Claude, cloud)

SOFT 3 wording fixed ("Additional-cluster geometry"). No content change. Result stands: PASS.
<!-- read-hashes {"frame:math-grade-4": {"docs/courses/math-grade-4/frame.md": "cb655a9f5a845dcc"}} -->
