STATUS: PASS
Line: ss math-grade-4 (trusted final read)

Read in full: docs/courses/math-grade-4/scope-and-sequence.md and every row of data/plans/math-grade-4/days.csv (scope columns only). Judged against frame.md, the frames.csv and course-list.csv rows, the 27 grade 4 rows of data/progressions/math.csv (and the m2/m3 rows their `assumes` name), the rubric, the math lens, DEFAULTS.md and the CCSS files. Unit count, order, names, spans, course-level days, checks, readiness slots, seams and the source-map counts all agree with the frame. Every owned row is taught and assessed, and the `assumes` orders hold. The read found three FIRM faults. The first and largest: the scope judged its major work against the 65 percent line using a 127-day denominator and never gave the full numerator the frame requires. All three are fixed in the scope's home. Result: PASS.

| file:line (or days.csv day N) | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| scope-and-sequence.md, "Focus, one method" and the paragraph after the ledger table; days 25, 39, 44, 55, 76, 93 to 95, 109, 110, 125 to 127, 145 to 147 | FIRM | contradicts frame; claim the ledger does not support | The frame says to tally the remaining 25 days and state the full numerator over 9,600 before judging against 6,240. The scope instead called 5,100 / 7,620 = 66.9 percent "close enough to the 65 percent line" and gave no full numerator. Counted the frame's way, the plan sits right at the line. | Recast the 127-day figure as the planning measure. Added a full-count table: 5,100 + 135 (grade 4 algorithm warm-ups, first, third and fifth meetings from day 71, 27 days) + 175 + 180 + 260 (unit checks) + 295 (unit respond) + 150 (mixed days) = 6,295 / 9,600 = 65.6 percent, 55 minutes above 6,240. Each of the 25 unit days now names its minutes in its note ("Full-count major minutes"). |
| days.csv day 126 | FIRM | claim the ledger does not support | The note says to "retain the fractional-perimeter evidence from day 123", but day 123 saves no record (no assess flag, no saved product). | Now: "include one short like-denominator fractional-perimeter prompt". |
| days.csv day 159 | FIRM | beyond the grade limit | "For a two-digit group size, use multiplication and estimation" plans division by a two-digit number under 4.NBT.B.6. The row's limit is a one-digit divisor; two-digit divisors are grade 5. | Now: "Keep every group size and divisor to one digit (the 4.NBT.B.6 limit); dividing by a two-digit number is grade 5." |
| days.csv days 145 to 147 vs 128 to 144 | SOFT | consistency | The warm-up text switches from the 4.NBT.B.4/4.NF rotation back to "grade 4 algorithms on three meetings per week and grade 3 facts on the other two". Days 96 to 144 drop the grade 3 facts upkeep that the frame's rotation keeps all year. | Accepted. Settle the rotation at unit-plan stage. |
| scope-and-sequence.md inventory, m2-compare-three-digit | SOFT | precision | "rounding days 51 to 54" vs "50 to 54" in the row above | Accepted |
| days.csv day 112 | SOFT | wording | "readiness or other supporting response fits the remaining 15 minutes" on a day with no readiness | Accepted |
| days.csv days 3, 17, 20 and others | SOFT | wording | A base-routine warm-up "replaces that day's usual warm-up" while the usual warm-up sentence is still listed | Accepted |

Counts: 3 FIRM, 4 SOFT.

For the layer above: none. (Note for the lead: the frame's 5,100-minute planning figure plus its 6,240 target leaves little room. The full count clears the target by only 55 minutes.)
For the layers below: unit plans for units 6 to 9 must deliver the named full-count minutes on days 94, 95, 109, 110, 125 to 127 and 145 to 147, and the algorithm warm-up on first, third and fifth meetings from day 71. The unit 8 plan (s08.md) should check that day 126 carries its own fractional-perimeter prompt.

Checked:
- days.csv runs 1 to 160 with no gaps. Unit spans are 8/17/19/11/19/19/15/15/22 = 145, plus 15 course-level days. Section ranges match the scope. Weeks: unit spans, checks in weeks 12, 23 and 31, review in 32, all match CALENDAR.md row 4.
- Kind counts: 77 Understanding, 20 Fluency, 37 Application, 13 Check, 13 Respond, and every per-unit row of the scope table matches.
- Ledger: 127 included days, 5,100 minutes, per-unit 0/660/755/495/925/710/460/625/85/385, all recomputed from the notes. Course checks 45+40+50+40 = 175; course respond 4 x 45 = 180.
- Source counts: 124 keep + 10 merge + 15 cut = 149 base lessons (137 required + 12 optional); 31 original slots (23 unit-level, 8 course-level); 129 base-lesson days.
- Budgets: day 9, 33, 39, 43, 100 (60 and 45), 148 and check days 56, 111, 153 and 154 (50 evidence each), plus shorter-path 35-minute splits. Fold-ins: 10 x 60 = 600, 9,600 - 600 = 9,000.
- Facts: van example 23 + 24 = 47 = 8 x 5 + 7, so 6 vans; 3/10 = 30/100; 3/10 + 4/100 = 34/100; trapezoid inclusive definition; all four MD.A.2 contexts and operations on days 84 to 91 as day 93 lists them.
- All 27 owned rows are taught and assessed. Readiness falls on days 44 (2.MD.C.8) and 76 (2.MD.A.2) only; the m2 one-hop retrieval agrees with the m3 rows' `assumes`. Check codes match the frame's check table. Every code in days.csv exists in the CCSS file.
- ELA cross-subject days (unit 2 days 39 to 77, unit 3 days 81 to 119) match the ELA frame.
- Safety: math safety cells blank; the frame names no safety controls.
- sequence.py check: 0 failures (one note on day 100, grade 3 codes retrieved). frame.py check: math-grade-4 0 failures.

Not checked: unit plans, section plans, days, items.

The read found 3 FIRM. Fixed in the scope and re-checked:
1. scope-and-sequence.md: focus method reworded, and the full-count table added with 6,295 / 9,600 = 65.6 percent. days.csv: a "Full-count major minutes" sentence appended to the notes of days 25, 39, 44, 55, 76, 93, 94, 95, 109, 110, 125, 126, 127, 145, 146 and 147.
2. days.csv day 126: the nonexistent day 123 record replaced by a short fractional-perimeter prompt.
3. days.csv day 159: the two-digit group size replaced by the one-digit divisor limit.
SOFT fixes applied: none. Other SOFTs accepted. sequence.py check: 0 failures; gate: 0 new failing lines. Result after fixes: PASS.

<!-- read-hashes {"ss:math-grade-4": {"docs/courses/math-grade-4/scope-and-sequence.md": "39ee70d09af972de", "data/plans/math-grade-4/days.csv": "d168fb7aa95c4181"}} -->
