STATUS: PASS
Line: unit precalculus 10

Read docs/courses/precalculus/s10.md in full, rendered with its facts (plan_facts.py), against the frame's unit 10 row, Seams, Calculus handoffs and the line "Unit 10 ... has no readiness day", the scope's unit 10 section, earlier-rows table, course-level checks and Calculus table, days.csv days 143 to 158, the progression rows pc-sequences-series-binomial, pc-rates-of-change and pc-informal-limits with the six rows they assume, and A-APR.C.5 and CUR-PC.14 to CUR-PC.16. Day span, sections, kinds, codes, assessed days, retrieval-only field 4 (days 144, 147, 149 and 152, 65 minutes), practices (MP1 day 155, MP6 day 154, MP8 days 146 and 150), language goals, extensions, tools and cost all agree with the layers above. Every number was recomputed and is right: the retrieval keys, the ball (20 m), 0.999... = 1, the harmonic and reciprocal-square partial sums, the cooling slopes, and every end-of-unit assessment key and wrong answer (including (2x - 3y)^3, 35u^3v^4, 20 + 5h giving 25 and 21, and the cart's 7.5, 8.5, 7.9 and 8.1). The sitting fits 50 minutes and the 45-minute variant. Verdict as found: PASS, no FIRM.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/precalculus/s10.md:50 | SOFT | time | The day 144 hook (strip shading and predictions) shares 5 minutes with the mixed opening. That is tight, though the 15 minutes of retrieval can absorb it. | Optional: "5 for the mixed opening, 3 for the hook, 12 for retrieval and repair". |
| docs/courses/precalculus/s10.md:158 | SOFT | sources | The kept Candidate Progressions checks are described as done against data/progressions/math.csv. The named high school Progressions documents were unseen, which the line says honestly, but the check against them is not yet done. | Keep as is until the scope's For the lead 1 loads the documents. |
| docs/courses/precalculus/s10.md:144 | SOFT | field 8 | Field 8 has no link to a course TOOL-ASKS.md, and none exists for precalculus. | Add the link once the file exists. |
| docs/courses/precalculus/s10.md:80 | SOFT | item | 3b (y = x^2) and 3c (a distance table with d = t^2) use the same function. A student who spots the squares can check 3c against 3b, so the two items are less independent. | Optional: change 3c's table to a different smooth rule. |
| rendered field 2 | SOFT | tooling | The skeleton lines for CUR-PC.14 to 16 say "code not found". The codes are in data/standards/curio-math-electives.txt (lines 19 to 21). | Tool fix for the lead: plan_facts.py should read the electives file. No plan edit. |

Counts: 0 FIRM, 5 SOFT.

For the layer above: none
For the layers below: none (no u10 section plans exist yet). Tooling: scripts/plan_facts.py renders "code not found" for CUR-PC codes.

Checked:
- Header, sections, kinds and weight against the frame, scope and days.csv. The day list was checked against days.csv by the gate.
- Field 4 is retrieval only, as the frame sets. The four retrieval prompts and keys, and the minutes count of 65.
- The math in every worked example, key, sample answer and error label.
- Time arithmetic for days 144 and 145, the sitting (50 and 45) and respond day 157 (50).
- Rule 4 reuse, assessed-after-taught, look-fors and two samples on every teacher-judged item (1b, 1c, 3b, 3c, 4a, 4b and 4d), and one letter per error.
- Invented data labeled so. No sensitivity topics. Cost about $32.
- Seams to check 3 (days 158 to 160) and the Calculus days 2, 10, 15, 67 and 134.
- APPROACH-MATH fields: progression cited, models tied and withdrawn, kinds, practices with tasks, fluency line ("none new").
- unitplan.py check.

Not checked: section plans, days, items.

The read found 0 FIRM. Fixed in the unit plan and re-checked: none
unitplan.py check: 0 failures on s10.md. Result after fixes: PASS.

<!-- read-hashes {"unit:precalculus:10": {"docs/courses/precalculus/s10.md": "8b6693570dd2dd00"}} -->
