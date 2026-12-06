STATUS: PASS
Line: ss math-grade-1 (trusted final read)

Read cold: docs/courses/math-grade-1/scope-and-sequence.md in full and every row of data/plans/math-grade-1/days.csv (scope columns only). Judged them against the frame (frame.md, frames.csv, course-list.csv), the 26 grade 1 rows of data/progressions/math.csv, the math rubric, the math lens, DEFAULTS.md and the CCSS and focus files. The scope holds the frame's eight units in order with the right spans, the course-level check and respond days, and the minutes. Every owned row is taught before it is assessed and closed in its owning unit, and the focus arithmetic checks out. The read found four FIRM faults, all inside the scope's home. Three were stale or false statements in the scope (sections, safety cells, a stray table cell). The fourth was six course-level days.csv rows that hand out loose pieces with no safety control. All four are fixed. Result: PASS.

| file:line (or days.csv day N) | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| scope-and-sequence.md:5 | FIRM | scope and days.csv contradict | "Sections are not divided here: each unit uses `<unit>.1` until its unit plan sets sections." days.csv carries set sections 1.1 to 8.3 | Replaced with "Sections are set by the unit plans; the `unit` column carries their ids (unit 3 runs 3.1 to 3.6)." |
| scope-and-sequence.md:50 | FIRM | false claim; contradicts days.csv and the frame | "Math's `safety` cells remain empty as specified." Every unit day in days.csv fills `safety`, and the frame (units 3, 6) and rows m1-ten-as-unit and m1-measure-length-units place safety controls | Replaced with a sentence saying `safety` carries the frame and progression loose-piece controls on every day that hands out pieces |
| scope-and-sequence.md:61 | FIRM | unsupported value in a fact table | Unit 6 focus row has a fourth cell "60" that the table has no column for | Removed the stray cell: `\| 6 \| 906 \| 906 \|` |
| days.csv days 94, 95, 147, 148, 149, 150 | FIRM | safety control missing | These course-level days hand out counters, cubes, paper length units, shapes and a paper clock, but `safety` is empty. The progression rows' controls (supervised cubes, pieces out of mouths, rows clear of walkways) and the unit days' controls were not carried | Filled `safety` on those six rows with the matching unit control (counters, cubes, length units, and mixed shapes and clock with a covered pivot) |
| days.csv day 68 | SOFT | code beyond the scope's record | codes list 1.OA.D.8 (closed by unit 2 on day 39). No skill on the row carries it, and the scope names day 68's record without it. It is a sanctioned-looking revisit (N65), not an ownership claim | Accepted; see layers below |
| days.csv days 1 to 39 notes | SOFT | style | Boilerplate sentences repeat twice in many notes | Accepted |
| days.csv day 1 note | SOFT | wording | "Rule 2 supersedes frame readiness wording": the frame already says retrieval only, so there is nothing to supersede | Accepted |
| scope-and-sequence.md:151 | SOFT | precision | "reuses day 148's counting and facts records": the facts station spans days 147 to 148 | Accepted |

Counts: 4 FIRM, 4 SOFT.

For the layer above: none

For the layers below:
- data/plans/math-grade-1/source-map.csv has 227 rows: IM units 4 to 6 appear twice, unit 8 appears under two id spellings, and there are 17 `ours` rows. The scope's "146 base lessons + 14 `ours` rows = 160" and the frame's source-map totals describe a 160-row map. Deduplicate it in its own pass.
- docs/courses/math-grade-1/s03.md and items s03-N65a to f score 1.OA.D.8 inside the unit 3 end record (day 68). Either name the revisit in the unit plan or drop the code from the day 68 end record.

Checked:
- Units, days and weeks: 16+23+29+24+15+18+18+10 = 153 unit days, plus 4 check and 3 respond days = 160. Spans match the frame. Weeks were checked as ceil(day/5) for every unit and both checks (19, 30).
- Response slots: units 1, 2, 3, 5 and 6 land on days 17-18, 40-41, 69-70, 111-112 and 129-130. Unit 4 is on day 95, unit 7 on days 149-150, unit 8 in the last ten minutes of day 160, and the unit 3 mid response is 15 minutes on day 58.
- Observation minutes: 12x15 + 3x20 + 16 + 31 + 47 + 2x16 + 3x15 = 411. Response minutes: 10x10 + 15 = 115.
- Instructional base: 144 days x 60 = 8,640, minus 411, minus 115 = 8,114. The per-unit rows were recomputed (870, 1,270, 1,525, 1,300, 810, 906, 893, 540). Major minutes are 405 + 1,270 + 1,525 + 1,300 + 810 + 906 + 255 + 540 = 7,011, which is 86.4 percent. 1.MD.A is major, 1.MD.C supporting, and 1.MD.B and 1.G.A additional (focus csv).
- Time budgets: day 94 is 45 + 15 = 60. Day 148 is 37.5 + 22.5. Day 127 is 32 + 15 + 5 + 3 + 5 = 60. Day 136 is 16 + 15 + 5 + 19 + 5 = 60. Days 14 to 15 are 15 children x 2 x 30 s.
- All 26 owned rows appear in skills, and every assessed code is taught before its end, mid or course day. The `~` contributing rows (1.OA.A.1, 1.OA.C.6, 1.NBT.C.4) are closed in units 6, 3 and 5. 1.NBT.C.5 is partial until days 119 to 128.
- All 24 codes used exist in ccss-math-standards.txt.
- The 20 kindergarten retrieval rows sit on the named days. Kindergarten days 106, 116, 119, 147 to 151 and 36 to 44 carry the claimed rows.
- Base-lesson arcs per unit (5/8/5/5, 4/4/6, 3/1/6/7, 8/4/5, 3/3/4) and the IM lesson numbers on days 20, 36, 122 to 125, 156 and 158 match the frame's source map.
- Calendar: other subjects' checks fall in weeks 14/31 (social studies), 15/29 (science) and 16/32 (ELA). The gaps are 77 to 93 = 16 and 148 to 158 = 10. The ELA, science and social studies unit school-day ranges quoted in the leans section match their days.csv files.
- Shorter path: the ten fold-in days are unassessed with no response slot, and 600 minutes saves 9,600 down to 9,000.
- Script checks: sequence.py check math-grade-1 gives 0 failures and frame.py check gives 0 failures for math-grade-1, both before and after the fixes.

Not checked: unit plans, section plans, days, items.

The read found 4 FIRM. Fixed in the scope and re-checked:
1. scope-and-sequence.md line 5: the stale sections sentence now states that the unit plans set the sections.
2. scope-and-sequence.md line 50: the false "safety cells remain empty" sentence now states the loose-piece controls the cells carry.
3. scope-and-sequence.md line 61: the stray fourth cell in the unit 6 focus row is removed.
4. days.csv days 94, 95, 147, 148, 149 and 150: `safety` is filled with the matching unit or progression control. The edit used the csv module, changed only those six rows and kept column order and quoting.

SOFT fixes applied: none. Other SOFTs accepted. sequence.py check: 0 failures; gate: 0 new failing lines (580 baseline lines, not blocking). Result after fixes: PASS.

Final message to the lead: PASS for ss math-grade-1. The read found 4 FIRM and 4 SOFT, and all 4 FIRM are fixed. Changed: docs/courses/math-grade-1/scope-and-sequence.md (stale sections sentence, false safety sentence, stray table cell) and data/plans/math-grade-1/days.csv (safety filled on course-level days 94, 95, 147-150). sequence.py check gives 0 failures. Gate --course math-grade-1 gives 0 new failing lines. For below: source-map.csv has 227 rows with duplicates, and day 68 / s03 re-score 1.OA.D.8.

<!-- read-hashes {"ss:math-grade-1": {"docs/courses/math-grade-1/scope-and-sequence.md": "2d55b71065df1a84", "data/plans/math-grade-1/days.csv": "e06f9ef31f8c76ae"}} -->
