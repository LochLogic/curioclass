STATUS: PASS
Line: unit math-grade-1 06 (trusted final read)

Read docs/courses/math-grade-1/s06.md in full against the frame's unit 6 row, its models table (ten-frame and tape-diagram rows), seams, cross-subject leans and year-end check, the scope and sequence's unit 6 section and focus table, days.csv rows 111 to 130, the progression rows m1-order-compare-length, m1-measure-length-units, m1-count-to-120, m1-all-problem-types and m1-ten-more-less, and the CCSS text for 1.MD.A.1, 1.MD.A.2, 1.NBT.A.1 and 1.OA.A.1. The span, sections, kinds, codes and day list match data. All fifteen story items, L, M, N, F and the exits were solved and are correct. The twelve cells and six comparison variants are complete. The observation minutes (16, 31, 47) and every special day total 60, and focus is 906 of 906. Three FIRMs were found:
- Exit 111 used three strips and ordering. The days.csv note and the plan's own goal map call for one alignment transfer on two strips.
- Exit 118 was a plain 108-unit length. The days.csv note specifies two overlapping runner views with a starred unit counted once, answer 109.
- The plan made ten-frames "optional". The frame requires children in lessons 6.12 to 6.15 to show a part-whole story on ten-frames, then on a labeled tape diagram with its equation.
Verdict as found: FAIL. All three are fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/math-grade-1/s06.md:189 | FIRM | contradicts days.csv and itself | Exit 111 orders three strips P, Q and R. The days.csv day 111 note says "one independent alignment transfer on two strips", and the goal map (line 95) says "Lines up two new objects". | Use two strips, P (4) and R (6), with P offset so its tip lies farther right. Ask which is longer when lined up. Key R; marking P from the far tips is A. |
| docs/courses/math-grade-1/s06.md:196 | FIRM | contradicts days.csv | Exit 118 asks for ten ten-strips and eight singles, 108. The days.csv day 118 note says "two overlapping runner views with one starred unit. The answer is 109, with the star counted once." | Use the runner: page one has nine ten-strips and seven singles, page two has thirteen singles with the first starred and shared. Key: 90 + 7 + 12 = 109. 1009 is F; 110 is G. |
| docs/courses/math-grade-1/s06.md:23,234 | FIRM | contradicts frame (models) | The frame's models table, unit 6 row and source map require: in lessons 6.12 to 6.15, show a part-whole story within 20 on ten-frames, then label the whole and parts on a tape diagram, mark the unknown and write the equation. The plan called ten-frames "optional retrieval support" and planned no part-whole tape diagram. | Line 23: ten-frames return on day 124 (lesson 6.14) for that sequence. U6 day 124: the model ten minutes do it before equation sorting. |
| docs/courses/math-grade-1/s06.md:203 | SOFT | exit, one ask | Exit 125 asks for a difference label, three equations, and both "more" and "fewer" sentences: more than two parts. | Keep the difference equation and the more/fewer sentences; move the covered-label equations to practice. |
| docs/courses/math-grade-1/s06.md:144 | SOFT | dangling reference | "Use the listed household substitutes" points to no list, and reads against the plan's use of class supplies only. | "Use classroom strips and equal paper units, paper, pencils and blank mats." |
| docs/courses/math-grade-1/s06.md:39-44 | SOFT | order | The retrieval rows run 111, 118, 121, 114. | Put them in day order. |
| docs/courses/math-grade-1/s06.md:53 | SOFT | own words | The "Part (own words)" cells quote the CCSS text verbatim. | Paraphrase, or label the cells as the standard's text. |
| docs/courses/math-grade-1/s06.md:34-36 | SOFT | generated text | The "Earlier rows this unit assumes" lead-in has nothing under it. | Generator: print "none beyond the retrieval rows below". |

Counts: 3 FIRM, 5 SOFT.

For the layer above:
- scope-and-sequence.md, unit 6 section, "Days 123 to 125 distribute these products, rather than demanding twelve full performances on day 128": days.csv collects S10 to S15 on day 126. Suggested change: "Days 123, 124 and 126 distribute these products, ...". The unit plan follows days.csv; this is not a unit-plan fault.

For the layers below:
- The U6 minutes for days 111 to 122 follow the general 5/45/5/5 pattern. days.csv check_min is close but not identical (for example, day 118 has an opening repair of 5). The day pages follow check_min.
- The section 6.4 day pages for day 124 must carry the ten-frame to tape-diagram part-whole model now named in s06.

Checked:
- Span 111 to 128, sections 6.1 to 6.5, kinds 8/3/6/1, and the day list against days.csv by script
- Retrieval rows (111, 114, 118, 121) against days.csv retrieves; unit 5 response on days 111 and 112; own response on days 129 and 130
- Every exit, S1 to S15, L, M, N, the 1.NBT.C.5 nineties item and F, solved; the Compare variant coverage
- Day 123 to 128 minute totals; focus 906; L, N and M groups reaching all 30 children
- Limits (stories within 20, whole-unit spans, no ruler or number line) against the progression rows and CCSS; MP.5 on day 115 and MP.4 on day 122
- The frame's models and source map for lessons 6.12 to 6.15
- Safety (precut large pieces, out of mouths, rows on tables, no body measurement, no shoe removal); ELA lean on day 121
- Sources; unitplan.py check

Not checked: section plans, days, items.

The read found 3 FIRM. Fixed in the unit plan and re-checked:
1. s06.md U3 exit 111 (line 189): it now matches the two-strip alignment transfer in the days.csv note and the goal map.
2. s06.md U3 exit 118 (line 196): it now matches the days.csv note, the runner across two pages with the starred unit counted once, key 109.
3. s06.md field 2 Carried (line 23) and U6 day 124 (line 234): a part-whole story is shown on ten-frames, then as a labeled tape diagram with the unknown marked and its equation, as the frame requires; the day still totals 45 middle minutes.
unitplan.py check: 0 failures on s06.md. Result after fixes: PASS.

<!-- read-hashes {"unit:math-grade-1:6": {"docs/courses/math-grade-1/s06.md": "df5aaf900758167e"}} -->
