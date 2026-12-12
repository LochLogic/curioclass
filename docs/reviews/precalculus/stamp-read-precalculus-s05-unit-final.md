STATUS: PASS
Line: unit precalculus 05

I read docs/courses/precalculus/s05.md in full, with its facts from data (plan_facts.py). I judged it against the frame's unit 5 row, Seams and course-level lines, the scope's unit 5 section and earlier-rows table, days.csv days 65 to 80, and the progression rows pc-trig-identities, pc-trig-equations and alg2-pythagorean-identity. The verdict as found is PASS. The day span (66 to 79), sections, kinds (8/2/2/1/1), codes, tools and supplies match days.csv. The retrieval on day 66 matches the frame, scope and row. The practices match the scope (MP3 days 66 and 72, MP7 day 70, MP6 day 73). I worked every number. The retrieval (20, 21, 29), the daylight model (D = 12 − 2 cos(πm/6), m = 4 and 8), the tone model (t = 5 falling and 7 rising) and assessment items 1 to 6 all check: 77/85, 36/85, 77/36, −13/85, 84/85 and −13/84; 4 − 2 cos 2x and −cos(x/2); 1/2, 1/4 and √(2−√3)/2 = cos 75°; −π/2, π/6 and 5π/6; arcsin 0.37 ≈ 0.379009, giving 0.603 and 4.397 ms. The minutes add to 50 on days 77, 78 and 79. I found no FIRM.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/precalculus/s05.md:42-47 | SOFT | placement | Day 77's unscored application (the models, keys and minutes) sits in field 4, the readiness field, which is outside the word count. It is day content for field 2 or the section plan. | Move the "Day 77, unscored application" block under field 2 ("Carried" or the CUR-PC.8 bullet), or into u05-3's days. |
| docs/courses/precalculus/s05.md:60 | SOFT | rule 4 | Item 6 reuses day 77's story (a pure tone's relative pressure). The numbers (100 Hz, 0.37) and the twist (marked upward crossings) are new. | Recast item 6 in another periodic setting (for example, a Ferris wheel height or a spring's position), keeping the same numbers and asks. |
| docs/courses/precalculus/s05.md:58 | SOFT | one ask | Item 4 bundles three asks (reduce, rewrite the radical with its sign, three chained exact values) in 7 minutes. | Split it into 4a (reduce and rewrite) and 4b (the three values), with 3 and 4 minutes. |
| docs/courses/precalculus/s05.md:51 | SOFT | time | Item 1 (the cosine sum by chord plus five more rules and their restrictions) in 12 minutes, and item 2 (six values, about 50 s each) in 5 minutes, are tight. They fit only as written. | Note "if most are still writing at 12 minutes, item 2 may take 2 minutes of item 6's time". Or leave as is and watch on the first use. |
| docs/courses/precalculus/s05.md:108 | SOFT | field 7 wording | The marking departs from UNIT-PLAN's set wording (students mark the short items against the key, hands up sets the groups). Here the teacher marks every paper (150 minutes) and gives no reason. | Add one clause: "No self-marking: every item carries a proof or a solution set that the key alone cannot judge." |
| docs/courses/precalculus/s05.md:121-122 | SOFT | field 8 | There is no link to a course TOOL-ASKS.md (none exists for precalculus). The calculator is marked (key) here but (light) in s06. | Create TOOL-ASKS.md at course level, or say "no asks"; settle one mark for the calculator across units. |

Counts: 0 FIRM, 6 SOFT.

For the layer above: none.
For the layers below: the day 77 block and item 6's context, if moved or recast, should be mirrored in u05-3 and items.csv. Section plans were not opened.

Checked:
- Header, day span, sections, kinds and weeks against days.csv and the frame's calendar.
- The day list against days.csv (the gate agrees). Codes per day, the assessed day 78 and the respond day 79.
- The retrieval (alg2-pythagorean-identity, day 66 opening, 5 minutes on earlier rows), which matches the frame, scope and row. No readiness check, correctly.
- Practices, language goals per section, the extension (product-to-sum on day 72, 15 minutes), the dropped tan(x/2), and the out list.
- Every worked number, answer key, wrong answer and error letter. The proof samples for items 1 and 3 are valid. The domain (x ≠ kπ/2) is correct.
- Each item is assessed after it is taught, every part of F-TF.C.9 (prove, use), CUR-PC.7 and CUR-PC.8 is covered, look-fors and two samples are given for items 1 and 3, and accommodations and language evidence are named.
- Minutes on days 77, 78 and 79. Tools, supplies and devices against days.csv and the frame's Devices bullet. Cost $32. Sensitivity (invented labels).
- Comes back (days 99, 100, 121, 158), checked against the scope and days.csv. APPROACH-MATH fields (progression cited, model tied and withdrawn, practices).
- unitplan.py check.

Not checked: section plans, days, items.

The read found 0 FIRM. Fixed in the unit plan and re-checked: none.
unitplan.py check: 0 failures on s05.md. Result after fixes: PASS.

<!-- read-hashes {"unit:precalculus:5": {"docs/courses/precalculus/s05.md": "f5c7f8b9c97ef54a"}} -->
