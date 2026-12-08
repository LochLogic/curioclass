STATUS: PASS
Line: unit math-grade-2 09 (trusted final read)

Read docs/courses/math-grade-2/s09.md in full against the frame (unit 9 row, owns no row, observation on day 159 and response on day 160, invented or school map), the scope and sequence's unit 9 section and year-end check, days.csv days 148 to 160, the reviewed progression rows, and the CCSS situation table for 2.OA.A.1. Days, kinds (4/5/4), minute splits (days 148, 149, 151, 159, 160 and the standard 5/10/35/5/5 days), the 660 of 720 focus ledger and the retrieval of all ten grade 1 rows agree with the data. Every key was recomputed and is right: S (16, then 12), Q1 to Q14 (all 15 situations including both compare wordings and both opposite-language subtypes), the targeted facts, the day 154 and 155 sets, and every exit (13, 4, 9, 17 and 5, 10, 506, 552, 533 and 29, 73 and 573, 33, 19, 5 and 13, 44, 22). As found, there were two FIRMs: two take-from change-unknown items asked "How many left?", whose natural reading is the 24 or 38 that remain, not the keyed 32 or 33; and the copied Day list's day 150 goal differed from days.csv. Both are fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/math-grade-2/s09.md:70, 115 | FIRM | ambiguous key | Q5 ("some leave; 24 remain. How many left?", key 32) and the day 156 Story I ("some left; 38 remain. How many left?", key 33) can be read as "how many are left", so 24 or 38 is a defensible answer. The item does not ask for its key. | Fixed: Q5 now reads "some are taken out; 24 remain. How many were taken out?" and Story I "some were taken away; 38 remain. How many were taken away?" |
| docs/courses/math-grade-2/s09.md:194 | FIRM | mechanical copy differs from data | The Day list row for day 150 had the goal "Use centimeter measurements on an invented map to answer total-length and difference questions"; days.csv has "Estimate and measure in centimeters on an invented map and find total length and difference." | Fixed: goal recopied from days.csv. |
| docs/courses/math-grade-2/s09.md:75 | SOFT | one ask | Q10 asks "how many more in A and how many fewer in B" in one stem, which is two asks. | Section plan: two marked answers, or two prompts. |
| docs/courses/math-grade-2/s09.md:109-110 | SOFT | time | The exits on days 150 (estimate, choose a tool, measure two segments, two equations) and 151 (measure three strips, plot, add) are heavy for five minutes. | Section plan: pre-measured segments, or fewer strips. |
| docs/courses/math-grade-2/s09.md:117 | SOFT | elimination | In the day 158 exit, choosing between tape I and tape II can be done by a 50 percent guess. Part (b) carries the real evidence. | Section plan: ask the child to label the chosen tape. |
| docs/courses/math-grade-2/s09.md:185 | SOFT | claim | A "Spanish read" of a "translated family note" is named, but the plan has no translated note. | Drop the clause, or make the note. |
| docs/courses/math-grade-2/s09.md:146-151 | SOFT | source citation | The progression page citations for B, D, F and G could not be verified; the PDFs were unreachable. | Source to check. |

Counts: 2 FIRM, 5 SOFT.

For the layer above: none
For the layers below: u09-2.md, u09-3.md and their days should use the unambiguous Q5 and Story I wording ("taken out" or "taken away", not "left"); split Q10 into two asks; check the day 150 and 151 exit timing; day 158's tape choice should need a labeled tape.

Checked:
- Day span 148 to 160, sections, kinds, goals and codes; the day 159 observe and the day 160 response as the frame and scope set them; no added day.
- Minute splits against days.csv by_hand; the 660/720 ledger with day 159 excluded.
- All arithmetic and keys; the situation-table coverage of the short prompts; within 100 for stories and 1000 for place value.
- The kept-evidence table's letters and days against s03, s04, s05, s07 and s08.
- The retrieval of ten grade 1 rows against days.csv retrieves.
- Model withdrawal (tapes, scale, pieces, jumps); the invented map; no home routes; no calculators.
- unitplan.py check.

Not checked: section plans, days, items. The progression page citations (PDFs unreachable).

The read found 2 FIRM. Fixed in the unit plan and re-checked:
1. s09.md:70 and 115, Q5 and the day 156 Story I reworded so the question asks for the keyed quantity.
2. s09.md:194, the Day list goal for day 150 recopied from days.csv.
unitplan.py check: 0 failures on s09.md. Result after fixes: PASS.

<!-- read-hashes {"unit:math-grade-2:9": {"docs/courses/math-grade-2/s09.md": "fd4a0acacb957dd0"}} -->
