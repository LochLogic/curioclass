STATUS: PASS
Line: ss math-grade-3 (trusted final read)

I read all of docs/courses/math-grade-3/scope-and-sequence.md and the scope columns of all 160 rows of data/plans/math-grade-3/days.csv. I judged them against frame.md, the frames.csv and course-list.csv rows, the 24 grade 3 rows of data/progressions/math.csv and the context files. The scope matches the frame on the unit count, order, names, day spans, course-level checks and response days, total days, minutes and sessions per week. Every owned row is taught and then assessed. The focus arithmetic and minute budgets are correct. The read found four FIRM faults: three contradictions between the two scope files or between the scope and the frame, and one safety control from the frame missing on a water-station day. All four were fixed in the scope's home. The read now passes.

| file:line (or days.csv day N) | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| scope-and-sequence.md ledger, m2-odd-even row | FIRM | contradiction with frame and days.csv | The ledger gives day 40 as the first retrieval of m2-odd-even. The frame seam says "Unit 1 day 15 first", and day 15 already retrieves m2-odd-even. | Row now reads "Retrieval, day 15: an even count as a double before products of 2; again day 40, and day 70 for the multiplication table" |
| days.csv day 153 | FIRM | contradiction with scope | The note carries the day 21 graph record forward "including days 4 to 5 products". The scope says days 4 and 5 are unscored practice and that day 21 retains the day 6 products, the day 7 feedback and the day 8 revisions. | Now reads "(including the day 6 products, day 7 feedback and day 8 revisions)" |
| days.csv day 147 | FIRM | contradiction with scope and day 146 | The note says 3.MD.D.8 uses days 144 and 145 and that "day 146 is formative". The scope (unit 8, shorter path, course-level carry-forward) retains days 144 to 146, and the day 146 note keeps an independent comparison artifact for day 147. | Now reads "uses the saved day 144 and 145 rectangle records and the day 146 independent comparison artifact;" |
| days.csv day 124 | FIRM | safety control missing | Day 124 is a water-station day, and the station rotation also uses balances and scales. The frame's control (mop, dry hands near electrical devices) and the scope's "no drinking" are in the notes for days 122 and 123 but not day 124. | Added "Safety: no drinking; mop spills; dry hands near electrical devices." |
| days.csv days 96, 106 | SOFT | kind wording | The days are Fluency, but day 96 says "Introduce the fraction strip" (strips are already in use from day 92) and day 106 says "Teach" (n/1 was first taught on day 101). sequence.py notes both. | Accepted. Wording could be "Establish" or "Practice". |
| days.csv days 15, 25 | SOFT | kind | sequence.py notes Fluency on the first day of 3.OA.C.7 and 3.OA.D.9 (day 15) and of 3.MD.C.6 (day 25). The frame makes day 15 practice of understood products. | Accepted |
| scope-and-sequence.md shorter-path table header | SOFT | spelling | The header uses the UK spelling "neighbouring". | Accepted. Should be "neighboring". |
| scope-and-sequence.md ledger | SOFT | completeness | Day 79's retrieval of m2-one-step-problems is not listed among the later uses. Day 79's RI.3.4 "reinforcement" is only implicit. | Accepted |

Counts: 4 FIRM, 4 SOFT.

For the layer above: none.

For the layers below:
- Day notes point into unit plans ("field 5" on day 6; "s05 item 5/6/7" on days 81, 84 and 86). Day 81 is a shorter-path fold-in day, and it now collects an s05 partition record. The unit 5 plan should confirm that this record is only formative, so the fold removes no evidence window.
- The tools column never names fraction-strip, though the frame introduces that model in unit 6. The scope states the policy of keeping strips under supplies. Unit 6 plans should still name the model.

Checked:
- 160 rows numbered 1 to 160 with no gaps. Unit spans: 1-22, 23-38, 39-59, 62-77, 78-91, 92-114, 117-133 and 134-148 (22/16/21/16/14/23/17/15 days). Course-level days: 60-61, 115-116 and 149-160, 16 in all: 4 check days, 4 respond days and 8 review days.
- Weeks: day 60 in week 12; day 115 in week 23; days 152-155 in week 31; days 156-160 in week 32; days 149-151 in weeks 30-31. The unit week ranges are right.
- Against the other grade 3 days.csv files: ELA checks are in weeks 16 and 32, science in 9, 20 and 30, and social studies in 14, 25 and 28, so no week is shared. ELA units 1 and 2 run school days 1-39 and 40-77. Science unit 1 runs days 2-20, unit 3 days 47-73 and unit 6 days 123-147. Social studies unit 3 starts day 49.
- The focus table recomputed from the day notes: 710/810/295/755/610/1055/590/80/420 = 5325 of 8160 minutes = 65.26 percent. The major clusters match ccss-math-focus.csv.
- Check-day minute budgets each total 60: days 60, 115 and 153 directly; day 152 as a 40-minute block (4 rotations x 10 minutes, at most 8 children per group for 30 children) plus 5 + 10 + 5.
- The 45-minute path is 5+8+20+8+4 = 45 minutes (75 percent of the baseline). The 10 folds save 600 minutes (9600 to 9000, 150 meetings), and the checks fall at meetings 53, 105 and 142-143.
- Source-map arithmetic: 143 lessons = 127 keep + 2 merge + 14 cut. 128 base days + 32 ours = 160, and the 120 unit lesson days match the frame.
- All 24 owned rows are taught and then assessed (days 21, 37, 58, 76, 90, 113, 132, 147). The day 54-57 partial ~3.OA.D.8 is completed on day 90. No other course's row is claimed.
- The 23 assumed grade 2 rows are each present and assessed in math-grade-2 days.csv. Retrieval days match the frame seams after the m2-odd-even fix.
- Facts checked: the zero/one rules (day 74), the conventional order of operations (day 85), 9 x 8 tens = 720, the perimeter-24 rectangles, the denominators 2, 3, 4, 6 and 8, the halfway rounding note, and the inclusive trapezoid definition.
- sequence.py: 0 failures (4 notes). frame.py: math-grade-3 0 failures.

Not checked: unit plans, section plans, days, items.

The read found 4 FIRM. Fixed in the scope and re-checked:
1. scope-and-sequence.md ledger: the first retrieval of m2-odd-even is now day 15.
2. days.csv day 153: the carried graph record now names the day 6 products, day 7 feedback and day 8 revisions.
3. days.csv day 147: 3.MD.D.8 evidence now includes the day 146 independent comparison artifact.
4. days.csv day 124: added the water-station safety control.

SOFT fixes applied: none. Other SOFTs accepted. sequence.py check: 0 failures (4 kind notes, unchanged). Gate: 0 new failing lines (62 baseline lines: 61 index-report orphans and 1 UK spelling in s08.md, none from these files). Result after fixes: PASS.

<!-- read-hashes {"ss:math-grade-3": {"docs/courses/math-grade-3/scope-and-sequence.md": "a157bccd9c55a3fd", "data/plans/math-grade-3/days.csv": "74485a273261501a"}} -->
