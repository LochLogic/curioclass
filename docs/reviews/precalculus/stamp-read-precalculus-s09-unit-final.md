STATUS: PASS
Line: unit precalculus 09

Read docs/courses/precalculus/s09.md in full, rendered with its facts (plan_facts.py), against the frame's unit 9 row, Seams, Cross-subject, Source map and readiness lines, the scope's unit 9 section, earlier-rows table and course-level checks, days.csv days 132 to 143 (tools, supplies, safety), the progression rows pc-conics, geo-circle-parabola-equations, alg1-completing-square and geo-circle-angle-relationships, and the standards G-C.A.2, G-C.A.4, G-GPE.A.3 and CUR-PC.13. Day span, sections, kinds, codes, assessed days, readiness (day 132, 10 minutes, both items for 9.1), retrievals (day 133, Physics on day 137), practices (MP3 day 134, MP5 day 136, MP7 day 140), language goals, seams, safety and cost all agree with the layers above. Every worked number and key was recomputed and is right (the retrieval circle and parabola, Mercury's a, c and b squared from the NASA fact sheet values, the ship branch x^2 - y^2/8 = 1 with x <= -1, every end-of-unit assessment key and sample answer, including both derivations and the tangent lines y = 12.5 -/+ 3x/4). Every day's minutes add to 50. Verdict as found: PASS, no FIRM.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/precalculus/s09.md:66 | SOFT | time | Items 1 and 2 each get 7 minutes for a full focal derivation, which took 22 minutes when modeled on day 136. The elimination route in the sample answers is about 10 lines, so it fits for a prepared student, but only just. | Optional: take 2 minutes from item 4 (11 to 9) and give item 1 and item 2 8 minutes each. |
| docs/courses/precalculus/s09.md:77 | SOFT | item | 4a bundles three asks (write the equation, label four ends, decide the fit). 3c (line 76) does the same. Marking each action separately keeps the evidence usable. | Optional: split the fit question into its own row, 4a(ii). |
| docs/courses/precalculus/s09.md:146 | SOFT | layers | The plan puts compasses on desks for construction retries on day 143. days.csv day 143 lists no compass supplies and no safety line. The plan states the compass rule itself, so the day is safe as planned. | See For the layer above. |
| docs/courses/precalculus/s09.md:141 | SOFT | field 8 | Field 8 has no link to a course TOOL-ASKS.md, and none exists for precalculus. | Add the link once docs/courses/precalculus/TOOL-ASKS.md exists. |
| docs/courses/precalculus/s09.md:21 | SOFT | field 2 | CUR-PC.13's parts by verb (write and graph, complete the square, name) are only in the prose. The rendered skeleton line says "code not found" because plan_facts.py does not read data/standards/curio-math-electives.txt, where the code exists (line 18). | Tool fix for the lead: plan_facts.py should read the electives file. No plan edit. |

Counts: 0 FIRM, 5 SOFT.

For the layer above: data/plans/precalculus/days.csv day 143: set supplies to "compass; straightedge" and safety to "Keep the compass point on the work surface while drawing. Close the compass and cover its point before passing or carrying it." to match the construction retries (optional, the plan already carries the rule).
For the layers below: none (no u09 section plans exist yet). Tooling: scripts/plan_facts.py renders "code not found" for CUR-PC codes.

Checked:
- Header, sections, kinds and weight against the frame, scope and days.csv. The day list was checked against days.csv by the gate.
- Readiness check: day 132, the last 10 minutes (1 + 3 + 3 + 3), G-C.A.2 items serving 9.1, the reteach on day 133 by the one-third rule, and the cited Geometry days 128 and 129 (which match geometry days.csv).
- Retrieval tasks for day 133 and the Physics lean on day 137, with the minutes on earlier courses (70).
- The math in every worked example, key, sample answer and error label.
- Mercury's values: perihelion 46.000, aphelion 69.818 and semimajor axis 57.909 million km, from the NASA Mercury fact sheet (the named source).
- Time arithmetic for days 133 to 139, 142 and 143, and for the readiness check.
- Rule 4 reuse, assessed-after-taught, look-fors and two samples on every teacher-judged item, and one letter per error.
- Safety: the compass rule and the fixed blunt pegs. Sensitivity: civilian ships only. Cost: $25 plus $5.
- APPROACH-MATH fields: progression cited, model tied and withdrawn, kinds, practices with tasks, fluency line ("none new").
- unitplan.py check.

Not checked: section plans, days, items.

The read found 0 FIRM. Fixed in the unit plan and re-checked: none
unitplan.py check: 0 failures on s09.md. Result after fixes: PASS.

<!-- read-hashes {"unit:precalculus:9": {"docs/courses/precalculus/s09.md": "414a5d86c232791f"}} -->
