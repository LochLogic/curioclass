STATUS: PASS
Line: unit precalculus 8

Read docs/courses/precalculus/s08.md in full with its facts from data (plan_facts.py), against the frame (unit 8 row, Seams, Models carried, Modeling, Cross-subject Physics lean, Calculus handoff), the scope (unit 8 section, minutes account, check 3, Calculus table), days.csv days 115 to 132, the progression rows pc-polar-graphs, pc-complex-polar, pc-parametric and one hop to alg2-unit-circle-radians and alg2-complex-numbers, CUR-PC.8 and CUR-PC.10 to 12 in curio-math-electives.txt, N-CN.B.4 to B.6 in the standards file, plus RUBRIC-MATH-HS, the math lens, APPROACH-MATH, UNIT-PLAN and DEFAULTS. Verdict as found: the plan agrees with every layer above, every worked number and key is correct, every part fits its minutes, and no FIRM fault was found. Tooling note for the lead (not this plan's fault): plan_facts.py prints "code not found" for CUR-PC.8 and CUR-PC.10 to 12, because it does not read curio-math-electives.txt. It also renders the base-text line as "Illustrative Mathematics K-12".

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/precalculus/s08.md:62 | SOFT | time | The 40 sitting minutes add up (6 + 10 + 5 + 7 + 2 + 10) but are tight: five prompts with a plot and an explanation in 6, five arrow drawings in 7, five parametric prompts with a table in 10. | Take one minute from strips (90 seconds is generous for 2a and 2b) and give it to group 1, or drop 1e (1d already tests equation conversion). |
| docs/courses/precalculus/s08.md:80 | SOFT | item measures goal | The 5b midpoint −2+5i is the same number as w in items 4a to 4c, so a student who copies w is right by coincidence. | Change item 4's w to −1+5i (z+w = 3+2i, z−w = 5−8i, conjugate −1−5i, wrong answer 1+5i), keeping 5b. |
| docs/courses/precalculus/s08.md:20-24 | SOFT | field shape | The polar-grid model's tie (day 115) and withdrawal days (projection guides 117, overlays 125, table scaffolds 128) are spread across four bullets, with no single "Carried" line as in unit 7. | Add one line: "Carried. Polar grid tied to unit-circle angles on day 115; projection guides withdrawn day 117; arrow guides and polar overlays day 125; table scaffolds day 128." |

Counts: 0 FIRM, 3 SOFT.

For the layer above: none.
For the layers below: none.

Checked:
- Header: days 115 to 132, weeks 23 to 27, sections 8.1 to 8.4 and their days, kinds (11 understanding, 2 fluency, 3 application, 1 check, 1 respond) all match days.csv and the scope.
- Day list matches days.csv word for word (18 rows; script compare).
- "Retrieval only" is correct: the frame places no readiness check before unit 8. Retrieval days 115, 122, 126 and the Physics bridge on 128 match days.csv and the frame's If not met line. Unit 9's check stays in day 132's last ten minutes.
- Math: r = 4 cos θ becomes (x−2)²+y² = 4. The rose petal rule holds. The two circles meet at (1,1) from π/4 and 5π/4. (−1+√3 i)³ = 8 and the cube roots of 8 are correct. Retrieval keys check: (−√3/2, 1/2); 5−11i, 5+12i, 13, 169. Ball model x = 6t, y = 8t−5t² gives the rows (2.4,2.4), (0.8,4.8,3.2) and (1.2,7.2,2.4), clears by 0.4 m, and lands at t = 1.6. Day 121 transfer: radii 2 to 10, (8,π/3) and (8,5π/3). Items 1a to 6e and strips 2a to 2f were all recomputed, including the tables for 2c to 2f.
- Minutes: retrieval 5 each, 20 on earlier courses. Days 128, 130 (25 + 25), 131 (5 + 2 + 40 + 3) and 132 (40 + 10) all total 50.
- Error register: one mistake per letter, and each wrong answer is filed under a matching letter. Teacher-judged 1b, 3b and the report have look-fors and two samples. The plot strips have keyed features and a named miss each.
- Modeling cycle: all seven steps, draft on day 128, feedback over two evenings on the one-page form, revision on day 130 (Application), scored after.
- days.csv day 131's note asks a prompt for each part of N-CN.B.5: 4a to 4d give addition, subtraction, conjugation and multiplication, with 4e the computation.
- Language goals, practices (MP2 124, MP4 128, MP5 119, MP8 120), the extension (cube roots, day 124), the dropped rolling wheel, the microphone with no product names, and the N-CN no-Progressions note all match the scope.
- Tools, supplies and day 132's compass safety line match days.csv. Cost about $41.
- APPROACH-MATH fields: progression cited, model days (see SOFT), 15 percent count, accommodations, family note, sources with the credit line.
- unitplan.py check precalculus: PASS on s08.md, no lines naming u08-*.md.

Not checked: section plans, days, items.

The read found 0 FIRM. Fixed in the unit plan and re-checked: none
unitplan.py check: 0 failures on s08.md. Result after fixes: PASS.

<!-- read-hashes {"unit:precalculus:8": {"docs/courses/precalculus/s08.md": "1ab173feeda28247"}} -->
