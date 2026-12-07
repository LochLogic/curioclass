STATUS: PASS
Line: unit science-grade-7 01 (trusted final read)

Read docs/courses/science-grade-7/s01.md in full, cold. I checked it against the frame's unit 1 row, seams, safety and course-level check lines, the scope's unit 1 section and standards table, days.csv days 1 to 23, and progression rows s7-reactions-atoms, s5-identify-materials, s5-new-substances, s5-conserve-weight, s6-particle-temperature and s6-state-change. As found, the plan mostly agreed with the layers above. The day span, sections, kinds (9/11/2/1), codes, the day 13 partial checkpoint, the day 22 end task, day 23 response, readiness on day 1 and safety controls all matched. Keys, arithmetic and points all checked out (items 6+4+8=18; day 6 exit 0.8/0.6/0.2 g; peroxide 4 H and 4 O; 142.6 to 141.9 g). One FIRM: the plan moved the MS-PS1-5 kept product from day 20 to day 21 and declared day 20's collection "unscored practice". That contradicts the scope ("day 20 ... collects the independent MS-PS1-5 model for 20") and days.csv day 20. It also put a 20-minute product into the odor day and a revision of it into day 22. As found: FAIL. After the fix: PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/science-grade-7/s01.md:85 | FIRM | contradicts layer above | MS-PS1-5 product collected on day 21 with day 20 declared unscored practice; scope and days.csv day 20 collect it in day 20's final 20 minutes, scored once, reused on day 22 | Day 20: 30 minutes teach/revise (10 tracing atoms, 10 records, 10 consensus), final 20 collect the product; score once before day 23; day 22 reuses it; day 21 gives 45 minutes to odor evidence and 5 to its exit (done) |
| docs/courses/science-grade-7/s01.md:81 | FIRM | contradicts layer above (same fault) | Day 22 spent 10 minutes revising the MS-PS1-5 product, a second handling the scope forbids ("without collecting or scoring it again") | Day 22: 10 minutes reading the case and table, 30 for items, 10 checking and completing responses (done) |
| docs/courses/science-grade-7/s01.md:89 | FIRM | contradicts layer above (same fault) | "This case is withheld until day 21" | "until day 20's final 20 minutes" (done) |
| docs/courses/science-grade-7/s01.md:22 | SOFT | missing content | "Three dimensions of each performance expectation:" heading has no table | Add the MS-PS1-2 and MS-PS1-5 rows from ngss-pe-dimensions.csv |
| docs/courses/science-grade-7/s01.md:45 | SOFT | timing wording | Day 2 repair is 10 minutes and the grade 6 retrieval falls in the remaining 40; days.csv day 2 puts retrieval and repair together in its 10-minute opening | Align to the days.csv opening, or let the section plan settle it |
| docs/courses/science-grade-7/s01.md:40 | SOFT | exit form | Readiness item 1 asks two things (which evidence, and why color is not enough) | Keep one ask |
| docs/courses/science-grade-7/s01.md:132 | SOFT | wording | Goal map day 20 "balanced atom count" echoes the symbolic balancing that the plan's own Limits exclude | "an atom count showing each kind conserved" |
| docs/courses/science-grade-7/s01.md:70 | SOFT | fit to frame | The frame names "marble worn by acid rain" as the new case; the plan uses invented unnamed stone profiles (the scope's "unfamiliar stone weathering" allows this) | Optional: say the invented profiles stand in for a carbonate stone |
| docs/courses/science-grade-7/s01.md:164 | SOFT | supplies | Day 1 set-up omits the scale (0.1 g, at least 300 g) that days.csv lists for the before-and-after reading | Add the scale to the day 1 set-up line |

Counts: 3 FIRM (one fault, three lines), 6 SOFT.

For the layer above: none
For the layers below: Section plan for 1.4 (not yet written) must collect MS-PS1-5 on day 20 and keep day 21 for odor evidence. u01-1 and u01-2 (days 1 to 12) are not affected.

Checked:
- Day span 1 to 23, sections, kinds, goals, codes per day and assess flags against days.csv
- Readiness day 1 (s5 rows) and its responses on days 2, 7 and 10. Retrieval days 2, 5, 16 and 18
- End window days 20 to 22, day 13 partial checkpoint, day 14 and day 23 responses: minutes add to 50
- Item keys, error letters, points (18) and all exit arithmetic
- Safety: teacher-only demonstration, goggles, open cups on trays, teacher-portioned powders, no tasting or sniffing, supplied records for flame, peroxide, heating and electrolysis
- Facts: peroxide, water and oxygen atom counts; Dalton model revision; odor receptor combinations
- unitplan.py check

Not checked: section plans, days, items.

The read found 1 FIRM (on three lines). Fixed in the unit plan and re-checked:
1. s01.md:85, the MS-PS1-5 product is collected in day 20's final 20 minutes and scored once before day 23. Day 22 reuses it. Day 21 is odor evidence (45) plus exit (5).
2. s01.md:81, day 22 minutes reset to 10 reading, 30 items and 10 checking, with no product revision.
3. s01.md:89, the withheld line now says day 20's final 20 minutes.
unitplan.py check: 0 failures on s01.md. Result after fixes: PASS.

<!-- read-hashes {"unit:science-grade-7:1": {"docs/courses/science-grade-7/s01.md": "ef54ff827bd89cfe"}} -->
