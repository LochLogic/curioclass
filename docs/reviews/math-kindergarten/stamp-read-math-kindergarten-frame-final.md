STATUS: PASS
Line: frame math-kindergarten (trusted final read)

Read docs/courses/math-kindergarten/frame.md in full against its frames.csv and course-list.csv rows, all 20 grade K rows of data/progressions/math.csv (with the grade 1 rows for hand-offs), the math lens, RUBRIC-MATH-K8.md, AGENTS.md "Reads and stamps" and DEFAULTS.md. No hard fault: unit and day counts, minutes, row placement, standard coverage and hand-offs all hold, so the frame passes, with eight soft points.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
| --- | --- | --- | --- | --- |
| docs/courses/math-kindergarten/frame.md:122 | SOFT | coverage wording | Unit 7 lists K.G.A.1 as owned, and the mk-analyze-shapes row asks children to name solids in the environment "and describe where they are". Unit 7's "What students learn" says "describing the classroom with shapes" but never mentions relative position. Unit 3 teaches the six position words, so the course covers the standard, but the owning unit does not say it. | In unit 7's "What students learn", after "describing the classroom with shapes", add "and saying where solids are with the six position words from unit 3". |
| docs/courses/math-kindergarten/frame.md:118 | SOFT | begun code not named (frame.py note) | Unit 3 holds mk-shapes-positions (~K.G.A.1; ~K.G.A.2), but its cell names only K.G.B.4 as begun with a later owner. | Add to unit 3's "What students learn": "Begun, not owned here: K.G.A.1 and K.G.A.2 with flat shapes and the six position words; unit 7 owns both with solids." |
| docs/courses/math-kindergarten/frame.md:120 | SOFT | split standard | Unit 4 owns K.OA.A.2, and its cell says both-addends-unknown stories continue into unit 5 and are checked on day 103. Unit 5's cell teaches those stories but does not name them as the rest of K.OA.A.2. | In unit 5's "What students learn", after "story problems with both addends unknown", add "(the rest of K.OA.A.2, owned in unit 4, checked on day 103)". |
| docs/courses/math-kindergarten/frame.md:121 | SOFT | row detail not placed | The mk-one-more row says "Within 10, then within 20 in unit 6". Unit 6's content never mentions one more within 20. | In unit 6's "What students learn", add "one more within 20 on two ten-frames". |
| docs/courses/math-kindergarten/frame.md:18-20 | SOFT | incomplete list | The list of where the ten added lessons go leaves out unit 5's decompositions-as-equations lesson and unit 8's counting-to-100 lesson. The source map (lines 205, 210) places both. | Change the list to "(counting and writing to 10, sorting, measurement, story problems, decompositions as equations, teen numbers, counting to 100)". |
| docs/courses/math-kindergarten/frame.md:26-27 | SOFT | clarity | Day 83 is both unit 4's end-of-unit assessment day (each unit's days include it) and its respond day ("Unit 4 responds on day 83 itself"). The frame does not say how one 60-minute day holds both, or that the response draws on the days 79 to 82 records. | Add: "Day 83 finishes the days 79 to 83 record in its first part and responds, in center time, to what days 79 to 82 showed." |
| docs/courses/math-kindergarten/frame.md:131 | SOFT | table consistency | The review row puts 5 under "Check days" but says "Not a check". Line 11 counts 4 check days. Line 14 explains the gate's 12, but the table reads as 9 check days. | Set that row's "Check days" to 0 and add "5 review days (counted at course level by the gate)" to its "What it checks" cell. |
| docs/courses/math-kindergarten/frame.md:30 | SOFT | major work not shown | The frame defers the major-work share to the scope and sequence, which is allowed, and makes no false claim. A rough day count from the frame's own lessons comes out about 73 to 77 percent major, against the 75 percent line for K to 2 (RUBRIC-MATH-K8.md). That depends on how unit 1's tool-exploring days and the daily counting minutes inside units 3 and 7 are counted. | Name the 75 percent K to 2 line in this bullet so the scope and sequence is held to it explicitly. |

Counts: 0 FIRM, 8 SOFT.

For the layer above: none.

Checked:
- Unit days: 18+26+19+20+17+16+15+22 = 153. Adding 4 check days and 3 respond days gives 160, which matches frames.csv (8 units, 160 days, 60 to 60 minutes, 5 a week, 32 weeks; 5 x 32 = 160). The gate's split of 148 in units and 12 at course level also totals 160.
- Day numbering: unit 4 ends on day 83; the checks run on days 84 and 85, with respond on day 86. Unit 5 runs days 87 to 103 (day 103 is its check). Unit 7 runs days 120 to 134 (day 130 is inside it). Unit 8's first 17 days are 135 to 151 (observations on days 146 to 151). The year-end check is on days 152 and 153, in week 31, with respond on days 154 and 155 and review on days 156 to 160 (week 32).
- Lesson arithmetic: there are 137 base lessons (17+22+15+18+15+13+16+21), with 1 cut, plus 10 Curio Class lessons and 7 assessment days, for 153. Every unit's day count matches its source map rows.
- All 20 grade K rows are placed exactly once, and no row from another grade is claimed. The owned standards match each row's codes, with ~codes treated as begun. Every K standard and every lettered part is covered.
- All grade K `assumes` are empty, so no unit order is forbidden. Each K row's `hands_on` matches the Seams table. Every grade 1 target row lists the K row in its `assumes`, so the claim at line 97 holds.
- Ten-frame: model_out is mk-how-many in unit 2. Every model_in row (units 2, 4, 5, 6 and 8) comes after it and is listed under Models carried.
- Each cross_subject lean from the rows (SL.K.2, ek-word-relationships, K-ESS2-1, K-PS2-1, ssk-position-words) appears in the Cross-subject tables. The week claims are consistent with the unit day ranges.
- Safety: choking hazards, the water pour and hefting are covered in line with the row teacher notes. Fluency is untimed.
- scripts/frame.py check: math-kindergarten shows 0 failures. It gives one note (unit 3 contributes to K.G.A.2 without naming the begun code; SOFT row 2 above) and the count note "8 units, 160 days (148 in units, 12 for checks and respond days)".

Not checked: scope and sequence, days.csv, unit plans, days; docs/reviews/ and the fix PRs (blind rule); the Illustrative Mathematics lesson titles and optional-lesson numbers against the base text itself (the source store is not in this checkout).

<!-- read-hashes {"frame:math-kindergarten": {"docs/courses/math-kindergarten/frame.md": "d5ed54edc3ef7f1d"}} -->
