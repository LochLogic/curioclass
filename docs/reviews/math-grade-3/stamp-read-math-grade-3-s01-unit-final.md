STATUS: PASS
Line: unit math-grade-3 01 (trusted final read)

Read docs/courses/math-grade-3/s01.md in full, cold. I checked it against the frame (unit 1 row, seams, models, cross-subject), the scope and sequence (unit 1 section, retrieval ledger, course checks), days.csv days 1 to 22, the m3-scaled-graphs, m3-equal-groups and assumed m2 progression rows, DEFAULTS.md, the math lens and the K-8 rubric summary. The day span, sections, kinds (10/2/8/1/1), codes, assessed day 21, respond day 22, retrieval days 1, 2, 7, 8, 10, 15 and 20, practices (MP4 day 6, MP7 days 16 and 20) and the focus arithmetic (710 of 1,200, 59.2 percent) all agree with the layers above. Every worked number and key is correct. Item 1 gives 4, 6, 2 and 8 pictures at five each, with bars of ten. Item 2's answers are 6, 18, 12 and 12, with the interval error giving 3 and the sum error giving 30. Item 3's answer is 28. Day 21's 60 minutes and day 22's 60 minutes add up. The generated day list matches days.csv. Verdict as found: PASS, no FIRM.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/math-grade-3/s01.md:48, 58-59 | SOFT | self-reference | Handoff says the last uses are "in field 4", but the generated "Earlier rows this unit assumes" table under line 58 is empty (only the lead-in sentence remains). | Regenerate the skel table for unit 1 only, or write "last uses in the scope's retrieval ledger". |
| docs/courses/math-grade-3/s01.md:104 | SOFT | exit kind | Day 6's exit asks students to "say why it fits" (produce), but its kind is recognize. | Exit kind: produce. |
| docs/courses/math-grade-3/s01.md:102 | SOFT | practice fit | Day 4 (goal: draw) practices only reading graphs and how-many-more questions, and comparisons are first taught on day 7. | Practice shape: "Draw a scaled picture graph from a table, then check counts with the key". |
| docs/courses/math-grade-3/s01.md:99 | SOFT | sensitivity | Day 1 exit uses a "pet graph". The frame keeps data off home life, and pet ownership is a home-life fact. | "a new classroom-choice graph". |
| docs/courses/math-grade-3/s01.md:84 | SOFT | one ask | Item 3 bundles value, situation, factor labels and array. The scope sanctions this as one extended task, but each part is scored separately. | none needed; keep the separate component marking. |
| docs/courses/math-grade-3/s01.md:43 | SOFT | wording | "remove supplied scale labels on day 6" reads against day 6's supplied scales of five and ten (line 82). | "students write their own axis labels for the supplied scales on day 6". |

Counts: 0 FIRM, 6 SOFT.

For the layer above: none
For the layers below: none found (the section plans were not opened).

Checked:
- Day span, sections, kinds, goals, codes and notes against days.csv (script compare of the generated day list: matches; school_day is blank in the data and equals the course day).
- Balance and focus minutes recomputed from the days.csv focus budgets.
- All retrieval answers (Day 1: 8 and 2. Day 2: 95, 110 and 12. Days 7 and 10: 3. Day 8: 4. Day 15: 16. Day 20: 39).
- Item keys and wrong-answer arithmetic; day 6, 21 and 22 minute sums.
- Limits: six categories, scales 2, 5 and 10, products within 100, no multiplicative comparison.
- Sources: the Progressions citations are plausible; no web check needed.
- unitplan.py check.

Not checked: section plans, days, items.

The read found 0 FIRM. Fixed in the unit plan and re-checked: none
unitplan.py check: 0 failures on s01.md. Result after fixes: PASS.

<!-- read-hashes {"unit:math-grade-3:1": {"docs/courses/math-grade-3/s01.md": "ff7dff5d2b1df9ce"}} -->
