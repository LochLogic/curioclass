STATUS: PASS
Line: frame math-grade-2 (trusted final read)

Read docs/courses/math-grade-2/frame.md in full as it is on disk (including the uncommitted lines 142 and 145), against its frames.csv and course-list.csv rows and all 28 grade 2 rows of data/progressions/math.csv (with the grade 1, grade 3 and grade 4 rows that hand to or assume them). No FIRM fault: day and unit counts, placement of every owned row, standards coverage, unit order, seams and models all hold; six SOFT items remain.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
| --- | --- | --- | --- | --- |
| docs/courses/math-grade-2/frame.md:201 | SOFT | editing leftover | A dangling fragment "course-level check). Pick: keep it as a unit." follows item 3 of "For the lead"; it has an unmatched parenthesis and no sentence to belong to. | Replace line 201 with "   Pick: keep it as a unit." (or delete it, since line 200 already states the decision). |
| docs/courses/math-grade-2/frame.md:139 | SOFT | consistency | The "Owned standards" cell lists 2.NBT.B.5 twice, counting the contributing row m2-add-sub-within-100 (~2.NBT.B.5) as owning it; units 1 and 7 list only owned codes and leave contributing codes out. | Change the cell to "2.NBT.B.5; 2.NBT.B.6; 2.NBT.B.9; 2.OA.A.1". |
| docs/courses/math-grade-2/frame.md:226 | SOFT | clarity | The cut row names lesson 6.21 "Pattern Block Puzzles", then says "lesson 6.21 uses addition in money problems", which reads as a mismatch inside one row. | Check the IM Grade 2 unit 6 overview and state what 6.21 actually practices (for example "lesson 6.21 composes shapes from pattern blocks"), or drop the money clause. |
| docs/courses/math-grade-2/frame.md:140 | SOFT | extension | The unit 3 extension "a yardstick or meter stick made and checked" repeats kept base lesson 3.18, which the source map (line 221) says makes a yardstick, so it is not an extension beyond the unit's own work. | Change the extension to the meter stick only, or to something beyond 3.18 (for example "measure one object with a homemade yardstick and a meter stick and explain the two numbers"). |
| docs/courses/math-grade-2/frame.md:124 | SOFT | wording | The ten-frame row says "Warm-ups all year, then dropped for written strategies", which is self-contradictory (all year, then dropped). | Write "Warm-ups through unit 2, then dropped for written strategies", or state when it is dropped. |
| docs/courses/math-grade-2/frame.md:152 | SOFT | consistency with defaults | The mid-year check hears 15 children a day for two minutes, while DEFAULTS.md says the teacher hears a rotating six a day. The arithmetic fits (10 + 30 of 60 minutes, others working on their own), but the frame does not say that check days are an exception. | Add "(an exception to the rotating six of DEFAULTS.md, for the two check days)" after "two minutes". |

Counts: 0 FIRM, 6 SOFT.

For the layer above: none.

Checked:
- frames.csv row: 9 units, 160 days, 60 minutes, 5 a week, 32 weeks. Unit days 19+19+19+16+16+18+21+12+13 = 153, plus 4 check days and 3 respond days = 160. The frame agrees at lines 10 to 17, 233 and in the Units and Course-level checks tables. The check script reports "frame math-grade-2: 0 failure(s)" (9 units, 160 days, 153 in units, 7 for checks and respond days).
- Source map arithmetic: base lessons 18+16+18+15+14+21+18+13+13 = 146, 7 cut (1.12; 6.5, 6.10, 6.14, 6.21; 8.6, 8.13), 139 kept. Per unit, kept lessons plus added lessons plus one assessment day match each unit's days (unit 1: 17+1+1; unit 2: 16+2+1; unit 3: 18+0+1; unit 4: 15+1; unit 5: 14+1+1; unit 6: 17+1; unit 7: 18+2+1; unit 8: 11+1; unit 9: 13). There are 6 added lessons (1, 2, 1, 2). The opening claim checks: 146+8+7 = 161 > 160, and 139+6+8+7 = 160.
- Calendar: units start on days 1, 20, 39, 58, 74, 93, 111 and 132, which matches the retrieval days on line 48. The checks fall on days 90 and 91 (weeks 18 to 19) and 144 and 145 (week 29). Unit 9 runs days 148 to 160 and ends on days 159 and 160. Unit 3 starts on day 39 (week 8), which matches the cross-subject tables. No unit runs over 25 days.
- Placement: each of the 28 grade 2 rows sits in exactly one unit (3, 5, 5, 1, 5, 4, 2, 3), and no row of another grade is claimed as owned. The owned-standards cells match each row's codes, and contributing (~) rows are described as contributing (lines 29 and 138).
- Coverage: all 28 grade 2 CCSS codes in data/standards/ccss-math-standards.txt (including 2.NBT.A.1a and 1b) are owned and placed, and the "What students learn" text covers each one, including 2.MD.A.3 estimation, 2.G.A.3 in full, the 2.NBT.B.8 limit of 100 to 900 and the 2.OA.C.4 limit of 5 by 5.
- Order: every grade 2 row's `assumes` is a grade 1 row, so no order is forbidden. The row notes on order also hold: the number line (unit 4) comes after rulers (unit 3), number-line skip counts and three-digit placement (unit 5) come after unit 4, the line plot comes before the number line, decomposing a ten comes early (unit 2), and partitioning (unit 8) follows arrays.
- Seams: the 26 grade 1 rows whose hands_on name grade 2 rows all appear in "Picked up from", with the right grade 2 rows. Every non-empty grade 2 hands_on appears in "Handed on" or line 113 (grade 4 links). Each named grade 3 or grade 4 row's assumes confirms the link. The rows with empty hands_on (add-sub-within-100, add-four-two-digit, length-difference) are explained.
- Models: the in and out values match the rows (tape-diagram from m1-all-problem-types, base-ten-blocks from m1-ten-as-unit, new bar-graph, dot-plot, number-line and array). Grade 3 model_in takes all of them except the ten-frame.
- Practices: the MP homes on line 32 match the C3 column unit by unit, and all eight are present.
- Arithmetic in examples: 25+35+45+15 = 120; 278+147 = 425; 425-278 = 147; 395+10 = 405; there are seven other forms of a related-facts family; ordering 909 < 990 < 999; the 4-by-5 array as 5+5+5+5 = 20 and 4+4+4+4+4 = 20; 9 x 80 = 72 tens; 2 dimes 3 pennies = 23 cents.
- Check-day minutes: 10 minutes of groups plus 15 children x 2 minutes = 40 of 60 minutes, with the rest of the class working on their own at the same time.
- Cross-subject leans match the rows' cross_subject fields. ss1-saving, e2-discussion and e2-wh-questions exist at the stated grades.
- Rubric and lens: no major-work percentage is claimed (line 26). There is no standard algorithm and no timer, the number line is built from the ruler, and the source map gives a keep, cut or ours decision on every row.

Not checked: scope and sequence, days.csv, unit plans, days. Not checked against the IM Grade 2 source pages themselves (lesson counts and lesson titles are taken as the frame states them). The Grade 1 unit numbers in the seam table depend on the grade 1 frame, which this read did not open.

## Edits after this read (Claude, cloud)

Before the read: Codex triage t126 findings 2 and 3 applied (lines 142 and 145: the array extension now stays within 5 by 5, the place-value extension within 1,000), checked against math.csv rows m2-arrays-equal-addends and m2-three-digit-place-value to m2-compare-three-digit. The read above saw them. t126 finding 1 (social studies frame) belongs to that frame's read.
After the read: SOFT 1 (stray fragment on line 201 removed) and SOFT 2 (duplicate 2.NBT.B.5 in unit 2's owned standards removed). Neither changes content. `frame.py check math-grade-2`: 0 failures. Result stands: PASS.
<!-- read-hashes {"frame:math-grade-2": {"docs/courses/math-grade-2/frame.md": "693300e2efa22b03"}} -->
