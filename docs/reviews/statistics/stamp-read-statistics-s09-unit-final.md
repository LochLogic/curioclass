STATUS: PASS
Line: unit statistics 9

Read cold: docs/courses/statistics/s09.md in full, with its facts from `plan_facts.py statistics s09.md`, against the frame's unit 9 row, Seams, Real data, Sensitivity, Readiness, Cross-subject and Check 3 lines; the scope's unit 9 section, earlier-rows table, language-goal and course-level-check lines; days.csv rows 136 to 148 (with tools and supplies); progression rows stat-chi-square, stat-regression-inference and one hop (alg1-two-way-tables, alg1-scatter-linear-models, stat-residuals-transformations); CUR-ST.19 and CUR-ST.20; instruments.csv; DEFAULTS, the math lens, APPROACH-MATH, UNIT-PLAN and the grade 12 part of RUBRIC-MATH-HS. As found, the plan agrees with the layers above. Every worked number and key is correct. I recomputed the cork regression from the printed residuals: the residuals sum to 0 and Σx·r = 0, SSE = 50, s = 1.667, Sxx = 4,000, so SE(b) = 0.02635 and SE(a) = 2.66145. The end test fits its 50 minutes. Verdict as found: PASS, 0 FIRM.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/statistics/s09.md:51 | SOFT | retrieval item | The weekend row shows 8 delays, which is also the expected count (20 × 22/55 = 8). The answer sits in the prompt. | Weekdays 18 delays and 22 on time; weekends 6 delays and 14 on time; expected 20 × 24/60 = 8. |
| docs/courses/statistics/s09.md:111 | SOFT | exit shape | The day 145 exit has four asks (reject, log, recheck, test), not one. | Exit shape: "Decide from new raw and logged residual plots which fit supports a slope test, and test it." |
| docs/courses/statistics/s09.md:142 | SOFT | wording | A sentence starts in lowercase: "spreadsheet fits checking grouped totals (139)." | "The spreadsheet fits checking grouped totals (139)." |
| docs/courses/statistics/s09.md:145 | SOFT | wording | "borrowed dice", while days.csv names "dice (class kit)". | "roll the class-kit dice in trays". |
| docs/courses/statistics/s09.md:151 | SOFT | field shape | Field 9 gives the note itself in two languages. UNIT-PLAN asks for a one- or two-sentence summary, with the note in family.md. | Keep one English summary sentence and move the bilingual note to family.md when days are written. |
| docs/courses/statistics/s09.md:56 | SOFT | timing | Item 1 has eight moves in 6 minutes. This fits short cells but is the tightest part. | Optional: give item 1 seven minutes and cork fifteen. |

Counts: 0 FIRM, 6 SOFT.

For the layer above: none
For the layers below: none (no u09-*.md section plans exist; unitplan.py check prints nothing for the layer below)

Checked:
- Header: days 136 to 148, sections 9.1 (136 to 141) and 9.2 (142 to 148), kinds 7/1/3/1/1, weeks 28 to 30. All match days.csv.
- Day list: word for word against days.csv (unitplan.py passes).
- Codes and skills per day. Assessed day 147 and respond day 148. Retrieval openings on days 138 and 142 (5 minutes each, 10 earlier-course minutes counted) match the scope's earlier-rows table and the days.csv notes. No readiness check is placed, and the frame places none.
- Seams and handoffs: the strong handoffs from units 1 and 2, unit 8's t, Check 3 reusing day 147's record unscored, and Biology/Chemistry leans (HS-LS3-3, HS-PS1-5).
- Practices MP3 on day 140 and MP7 on day 145 match the scope. The carried models are tied and withdrawn: histogram on day 136; table cues faded on 139 and withdrawn on 140; scatterplot tied on 142, faded on 143 and guides removed on 144.
- Math: die expected 15 per face with 5 df; Mendel E = 5,493/1,831 and χ² ≈ 0.263; item 1 χ² = 0.98 (2 df, 5.991); item 2 expected 36/24 and χ² = 20 (2 df); item 3 expected 36/24/60/40 and χ² ≈ 7.11 (1 df, 3.841); item 4 t ≈ 7.59, 18 df, t* = 2.101, interval 0.145 to 0.255; sampling fractions 5%, 5% and 0.8%; retrieval keys 8 and −3. The residual dot plot is symmetric (1,3,4,4,4,3,1).
- Items: each part of CUR-ST.19 and CUR-ST.20 has an item. Owners are correct (1 to 3 in 9.1, 4 in 9.2). Each wrong answer maps to a register letter that describes it. Every teacher-judged item has look-fors and a meets and a does-not-meet sample. Nothing is assessed before it is taught.
- Facts: Mendel 5,474/1,850 of 7,324 from 253 plants; the geyser series has 299 rows (August 1985) and is paired as the frame says; Abalone has 4,177 records (CC BY 4.0); OpenStax 2020 section numbers 11.1 to 11.8 and 12.3; NIST table pages; invented cases are labeled.
- Time: 147 totals 5+6+8+8+16+5+2 = 50; 148 totals 5+12+6+20+4+3 = 50; teaching days total 5+30+10+5 and 5+22+18+5; 90 rolls per pair fit.
- Safety and sensitivity: dice in trays, no stakes, random-digit substitute; microdata by region only, with identity, income and household fields stripped; adult students get the note directly; the cost of $29 matches the frame.
- APPROACH-MATH fields: progression cited, carried model, kinds, exits (goal map), errors, fluency ("neither code sets a fluency", which agrees with the frame), practices, language goals and accommodations.
- unitplan.py check statistics: PASS s09.md.

Not checked: section plans, days, items.

The read found 0 FIRM. Fixed in the unit plan and re-checked: none
unitplan.py check: 0 failures on s09.md. Result after fixes: PASS.

<!-- read-hashes {"unit:statistics:9": {"docs/courses/statistics/s09.md": "8c0141dd964dc162"}} -->
