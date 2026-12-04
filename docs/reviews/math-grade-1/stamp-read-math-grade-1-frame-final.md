STATUS: PASS
Line: frame math-grade-1 (trusted final read)

Read docs/courses/math-grade-1/frame.md in full against its frames.csv and course-list.csv rows, all 26 grade 1 rows of data/progressions/math.csv (with the 20 grade K and 29 grade 2 rows for assumes and hand-ons), the CCSS grade 1 text, the math lens, the K to 8 rubric and AGENTS.md "Reads and stamps". Every count, day range and standard checks out; the read finds no hard fault, only three SOFT wording points.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
| --- | --- | --- | --- | --- |
| docs/courses/math-grade-1/frame.md:127 | SOFT | imprecise claim | Unit 6 "Why" says "Owns 1.OA.A.1 in full: units 2 and 3 began it." Every row that contributes ~1.OA.A.1 (m1-add-take-problems, m1-part-whole-problems, m1-compare-problems) is in unit 2; unit 3's story work is 1.OA.A.2 (three addends). Line 164 already says "Units 2 (begun) and 6 (owned)". | Change "units 2 and 3 began it" to "unit 2 began it". |
| docs/courses/math-grade-1/frame.md:127 (with :135) | SOFT | content not named in the unit | Line 135 and the m1-ten-more-less row say unit 6 completes 10 more across 100 (from 90 to 99), but unit 6's "What students learn" does not name it, so the Units table alone does not show where that part of 1.NBT.C.5 is taught. The standard stays correctly owned by unit 4. | Add to unit 6's "What students learn": "10 more than a number from 90 to 99 (100 to 109), finishing unit 4's 1.NBT.C.5 work." |
| docs/courses/math-grade-1/frame.md:122 | SOFT | loose date | Unit 1 says science uses three-category data "about week 20"; line 159 gives science's first three-group sort (light) on school day 94, week 19 (seasonal sorting week 27). | Change "science (about week 20)" to "science (about week 19)". |

Counts: 0 FIRM, 3 SOFT.

For the layer above: none.

Checked:
- frames.csv: 8 units, 160 days, 60 minutes, 5 a week, 32 weeks; the frame agrees (5 x 32 = 160; 60 x 5).
- Unit days 16 + 23 + 29 + 24 + 15 + 18 + 18 + 10 = 153; base lessons 15 + 22 + 28 + 23 + 14 + 17 + 17 + 10 = 146; 146 + 7 assessment days = 153; 153 + 4 check + 3 respond = 160. Each of units 1 to 7 is its lesson count + 1; unit 8 is its 10 lessons. frame.py check: "frame math-grade-1: 0 failure(s)", 8 units, 160 days, 153 in units, 7 for checks and respond days.
- Calendar derived from the day counts: unit 1 days 1 to 16, unit 2 17 to 39, unit 3 40 to 68, unit 4 69 to 92, mid-year check 93 to 94, respond 95, unit 5 96 to 110, unit 6 111 to 128, unit 7 129 to 146, year-end check 147 to 148, respond 149 to 150, unit 8 151 to 160. Every day and week cited (days 82 to 92 as unit 4 lessons 14 to 23, day 139, days 89 to 92, 158 to 160, weeks 4 to 8, 17 to 19, 19, 23 to 26, 25, 27, 30) matches.
- Minutes: lesson 1.15 adaptation 5 + 5 + 20 + 5 + 15 + 5 + 5 = 60; mid-year facts station 30 x 1.5 = 45 minutes across two 60-minute days; year-end 15 x 1.5 = 22.5 a day; groups of 15 match the 30-student budget.
- Placement: all 26 grade 1 rows placed exactly once (2 + 5 + 5 + 4 + 2 + 4 + 4); no row of another grade claimed; unit 8 owns none. No grade 1 row assumes another grade 1 row, so the assumes chain puts no constraint on unit order; all assumes are K rows.
- Standards: every grade 1 CCSS code and lettered part (1.NBT.B.2a, b, c) is owned and listed once; begun-and-finished pairs (1.OA.A.1 unit 2 to 6, 1.OA.C.6 and 1.NBT.C.4 within units 3 and 5) match the rows' "~" marks; each unit's stated content covers its listed standards, checked against the standard text (examples 8 + 6, 13 - 4, 4 + 1 = 5 + 2, 8 + ? = 11, 4 tens 13 ones = 53, 70 - 40, 43 + 20, 46 + 37 all correct).
- Seams: the 20 K rows assumed match the rows' assumes and the K frame's unit numbers; every grade 1 hands_on matches the grade 2 rows and each grade 2 row's assumes lists it back.
- Models: ten-frame, base-ten blocks (m1-ten-as-unit model_out) and tape diagram (m1-all-problem-types model_out) match model_in and model_out.
- Major and limits: 1.MD.A major, 1.MD.B and 1.G.A additional, 1.MD.C supporting (ccss-math-focus.csv); 75 percent K to 2 line as in the rubric; fluency within 10 untimed, within 20 grade 2; no number line, no standard algorithm; two course-level checks as the rubric names for K to 2.

Not checked: scope and sequence, days.csv, unit plans, days. IM lesson counts per unit taken as stated (source store not reachable here).

## Edits after this read (Claude, cloud)

SOFT 1 and 3 fixed (unit 2 began 1.OA.A.1; science uses the data about week 19, matching the frame). No content change. Result stands: PASS. Codex t130#1 (fluency evidence, frame plus lower-layer files) was dropped by the run; the frame side does not fail this read, and the lower-layer side belongs to the scope read.
<!-- read-hashes {"frame:math-grade-1": {"docs/courses/math-grade-1/frame.md": "66c2c1c0ac933de5"}} -->
