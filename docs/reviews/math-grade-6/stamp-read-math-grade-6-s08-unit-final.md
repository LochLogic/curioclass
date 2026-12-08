STATUS: PASS
Line: unit math-grade-6 08 (trusted final read)

Read docs/courses/math-grade-6/s08.md in full, cold. I checked it against the frame (unit 8 row, seams line 75, cross-subject lines 153, 154, 157, 158 and 159, and line 170), the scope and sequence (unit 8 section, the m3-scaled-graphs ledger row, check 3, assessment records), the days.csv rows for days 141 to 160, the progression rows m6-statistical-questions, m6-data-displays, m6-center-variability and m6-summarize-data with their assumed rows (m3-scaled-graphs, m5-line-plots, m5-decimal-operations), and the focus categories. As found, the plan matched days.csv on span, sections, kinds, codes, assess flags, merged-day budgets and focus (26 of 650 minutes, 4 percent). Every statistic is correct: P1 has median 6, quartiles 5 and 7, IQR 2, mean 8 and MAD 4. There were two FIRM faults. The day 142 goal-map row described three questions where E142 gives two. And the scope says the end window's record covers "constructing and interpreting all three displays", but no window item interprets a box plot. Both are fixed. Verdict after fixes: PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/math-grade-6/s08.md:99 | FIRM | plan contradicts itself | The goal map said day 142's exit "Picks which of three new questions is statistical", but E142 gives two questions (Plan 1, Plan 2). | "three" changed to "two". Done. |
| docs/courses/math-grade-6/s08.md:90 | FIRM | coverage against scope | The scope's unit 8 section says the end-window record covers constructing and interpreting all three displays. P1 interprets the dot plot and F2 the histogram, but no item interprets a box plot (F3 only draws one). | F3 now ends "and say what its box shows". Key added: middle half of the lengths from 4 to 10 centimeters, width 6. The meets line now requires the box to be read as the middle half. Same 16 minutes. Done. |
| docs/courses/math-grade-6/s08.md:38 | SOFT | wording, supplies | "the two cards below" refers to cards that sit above. "Grouped counters" on day 143 are not among that day's days.csv supplies. | "the two cards above"; "scale gaps get labeled groups on the scaled bar-graph card". |
| docs/courses/math-grade-6/s08.md:69 | SOFT | wording | "Reuse the report below": the report sits above. | "Reuse the report above". |
| docs/courses/math-grade-6/s08.md:60 | SOFT | item gives away | P1c's stem says "to preserve every individual length", which points straight to the dot plot. | Ask for the display that best answers the question and shows the isolated value, then justify. |
| docs/courses/math-grade-6/s08.md:143 | SOFT | assessment design | Students mark day 156 items against the projected key, then revise before the only score. | Keep the key with the teacher on day 156, or score the first attempt separately. |
| docs/courses/math-grade-6/s08.md:185 | SOFT | exit kind | E142 is filed as recognize, but its part (b) asks students to record counts and predict (produce). | Drop (b) or record the kind as produce. |
| docs/courses/math-grade-6/s08.md:102 | SOFT | exit shape | The day 145 goal map says the exit "reads a frequency", but E145(b) asks why the bars touch. | Align the shape: "Builds a new equal-width histogram and explains why its bars touch". |
| docs/courses/math-grade-6/s08.md:133 | SOFT | order | Error letter R sits before Q in the register and in the retry table. | Move R after Q (ids unchanged). |

Counts: 2 FIRM, 7 SOFT.

For the layer above: none.
For the layers below: none found in the unit plan read (section plans, days and items not opened).

Checked:
- Day span 142 to 157 and the five sections against days.csv. Kinds 9/5/1/1; codes and assess flags (155 and 156 end).
- Day 141 readiness quoted verbatim from the days.csv note. R1 and R2 keys, and their match to s07's cards.
- Retrieval days 142, 145 and 147 against the scope ledger and days.csv notes.
- Merged budgets for days 142, 143, 145 and 154; day 155 (5 + 40 + 5), day 156 (5 + 4 + 6 + 16 + 14 + 5), day 157 (5 + 5 + 20 + 10 + 10).
- Every key worked by hand: P1a to P1h, F1 to F4 (bins 1/3/3/1, five-number summary 2, 4, 7, 10, 12; mean 6, MAD 2, median 6, IQR 4), E142 to E154, the error-register examples and all day 157 retries.
- Focus arithmetic from the days.csv minute splits.
- Sensitivity: paper-object data only, no personal measurements. ELA and science cross-subject leans. Supplies and tools: paper, no digital tool.
- MP3 and MP4 placements. Day 159 carry and day 160 handoff against the scope.
- unitplan.py check before and after the fixes.

Not checked: section plans, days, items.

The read found 2 FIRM. Fixed in the unit plan and re-checked:
1. Goal map, day 142: "three new questions" changed to "two new questions", matching E142.
2. F3 (day 156): added a box-plot interpretation with its key and meets line, within the same 16 minutes, so the window interprets all three displays as the scope states.
unitplan.py check: 0 failures on s08.md. Result after fixes: PASS.

<!-- read-hashes {"unit:math-grade-6:8": {"docs/courses/math-grade-6/s08.md": "e2b31a9574564627"}} -->
