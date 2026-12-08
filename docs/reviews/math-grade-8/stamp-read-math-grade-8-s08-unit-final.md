STATUS: PASS
Line: unit math-grade-8 08 (trusted final read)

Read docs/courses/math-grade-8/s08.md in full, cold, against the frame row and the lines that name unit 8, the scope's unit 8 section and earlier-row register, its time and evidence rules and course-level checks, days.csv days 138 to 157 (all scope columns), the progression rows m8-roots, m8-irrational-numbers, m8-pythagorean-theorem and m8-coordinate-distance, and the standards text for 8.EE.A.2, 8.NS.A.1, 8.NS.A.2, 8.G.B.6, 8.G.B.7 and 8.G.B.8. These agree with the layers above: the day span, sections, kinds, codes, assessed days, practices (MP3 on day 144, MP6 on day 154), retrievals and focus arithmetic. Every worked number is correct. As found, the read is FAIL on 3 FIRM:
- Day 140's exit asks students to explain why root two is irrational. The plan's own Limits rule out an irrationality proof, and days.csv says none is required.
- Day 151's practice uses unit blocks, which are not in days.csv supplies.
- The Supplies line gives day 155 a hundredths number line, which days.csv does not give it.

All three are fixed in s08.md.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/math-grade-8/s08.md:94 | FIRM | plan contradicts itself and days.csv | The day 140 exit "explains root two is irrational" (exit kind "recognize") asks for a reason. 8.EE.A.2 says only "know", days.csv day 140 says a formal proof is not required, and the plan's Limits (line 24) say "No required irrationality proof". | "and recognizes root two as irrational" (done) |
| docs/courses/math-grade-8/s08.md:103 | FIRM | material not in days.csv | Day 151 practice "Builds cubes from unit blocks". days.csv day 151 supplies only a printed square grid and a ruler, and the plan's own Supplies line names no blocks. | "Draws cubes built from unit cubes on grid paper and records edge and volume pairs" (done) |
| docs/courses/math-grade-8/s08.md:144 | FIRM | supplies vs data | "Days 155, 156: ... hundredths number line". days.csv gives the printed hundredths number line only to day 156; day 155 has a printed square grid and a ruler. | "Day 156: grid paper, ruler, printed hundredths number line." (done) |
| docs/courses/math-grade-8/s08.md:144 | SOFT | supplies wording | "Draw partitions instead of handling pieces" reads as a ban. days.csv offers drawing as the no-kit path. | Fixed in the same line: "pre-cut paper proof pieces on day 144; without a kit, draw the same partition." (done) |
| docs/courses/math-grade-8/s08.md:46 | SOFT | data claim | The column header says the tasks come from days.csv, but days.csv has no day 140 task to retrieve m7-decimal-expansion; scope places that retrieval on day 153. The extra retrieval fits in day 140's supporting minutes. | Mark it as the plan's own addition, or fold it into day 153. |
| docs/courses/math-grade-8/s08.md:59, 67 | SOFT | item measures goal | Students can order √38 and √39 (M1), and √46 and √47 (F3), from the radicands alone, without using the bounds. | Use a pair whose order needs the bounds, for example √38 against 6.2. |
| docs/courses/math-grade-8/s08.md:74 | SOFT | evidence wording vs data | days.csv calls the day 144, 148 and 155 products end-of-unit evidence. The plan retains them as "formative" that "contributes no points" and asks the theorem and converse again in F4. The plan still meets "a short prompt for every part" and "at most one extended task". | Call them retained, unscored parts of the end-of-unit record. |
| docs/courses/math-grade-8/s08.md:74 | SOFT | goal fit | Day 155's goal reconciles exact lengths with approximate *measurements*, but the retained task has no measuring. It also frames the diagonals as coordinate distances (8.G.B.8), which is not a day 155 code. A diagram without reasoning is sent to F4 follow-up, though F4 is the proof item. | Add a ruler measurement of each drawn diagonal, and send the follow-up to F5. |
| docs/courses/math-grade-8/s08.md:38 | SOFT | stray text | Section 4's "Earlier rows this unit assumes" lead-in has no table under it. | Drop it, or write "none beyond the retrieval rows below". |
| docs/courses/math-grade-8/s08.md:29, 32 | SOFT | unclear wording | "Its last-day lesson is unavailable" and "one of one units" have no clear meaning for a teacher. | Delete them, or say what is meant. |

Counts: 3 FIRM, 7 SOFT.

For the layer above: none.
For the layers below:
- Section plans for day 151 use drawn unit cubes, not blocks.
- Day 155 has no hundredths number line.
- unitplan.py printed no lines that name section files.

Checked:
- Days 138 to 157, weeks 28 to 32, sections 8.1 to 8.4 and their days, kinds 8/4/4/2/2, codes per day, mid check on 145 (8.NS.A.2 only, no cube-root or converse prompt), end check on 156, respond days 146 and 157.
- Focus: 555 of 800 major minutes (69.38 percent), recomputed from the day notes; 9 of 16 days predominantly major, 4 split. Practices and rigor counts.
- Retrievals against scope and days.csv: 0.064, 27, 0.375, x = 7, identity, 6 and 4, r = 6, 5/6 with remainder 2, 47/110.
- Mid-unit items: M1 and M3 squares, M2 squares 42.25, 43.56, 42.9025, 43.0336, and M3 bounds 9.865881 to 9.872164, giving 9.87.
- End-of-unit items: F1 ±7/10, 3/10, 11 and 5; F2 7/12 with remainders 10, 4, 4, and 17/66; F3 13.63 to 13.65; F4 logic matches the progression row; F5 l = 7, √211, √13 and 7; F6 legs 9 and 6, giving √117.
- Day 155: √89 ≈ 9.43 and √356 = 2√89 ≈ 18.87. Hook area 2.
- Minutes: day 145 is 5 + 30 + 15; day 156 is 5 + 35 + 10 (F items 5 + 8 + 5 + 7 + 6 + 4); respond days are 5 + 5 + 30 + 10. Every item is assessed after it is taught. Error letters are consistent across items, the map and the response groups.
- Tools and supplies against days.csv. Contexts are invented, so no real fact needs a source. Credits list lessons 1 to 16.
- unitplan.py check before and after the fixes.

Not checked: section plans, days, items. The page numbers in the Progressions links were not opened.

The read found 3 FIRM. Fixed in the unit plan and re-checked:
1. s08.md:94, goal map day 140: "explains root two is irrational" is now "recognizes root two as irrational".
2. s08.md:103, goal map day 151: the practice now draws cubes built from unit cubes on grid paper, replacing the unit blocks.
3. s08.md:144, Supplies: the hundredths number line is now on day 156 only, and the drawn partition is the no-kit alternative to day 144's pre-cut proof pieces.
unitplan.py check: 0 failures on s08.md. Result after fixes: PASS.

Final message to the lead: Unit 08: PASS. 3 FIRM found, 3 fixed: day 140's exit asked for an explanation of root two's irrationality, against the plan's own limit; day 151 used unit blocks that are not in days.csv; and day 155 had a hundredths number line that is not in days.csv. 7 SOFT. For the layer above: none. Note: a stale report from an earlier run was in this file; I read it only because the Write tool requires a read before overwriting, and I have now overwritten it.

<!-- read-hashes {"unit:math-grade-8:8": {"docs/courses/math-grade-8/s08.md": "08b92820e919d57f"}} -->
