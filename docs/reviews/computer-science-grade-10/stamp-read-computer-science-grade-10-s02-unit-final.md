STATUS: PASS
Line: unit computer-science-grade-10 2

Read docs/courses/computer-science-grade-10/s02.md in full with its plan_facts view, against the frame's unit 2 row, Seams and carried-model lines, the scope's unit 2 section, course-level checks and shorter path, days.csv days 11 to 20, the progression rows g10-evaluate-algorithms and g10-choose-ai-type (one hop to g9-design-with-structures, g9-optimize-procedures, g9-ai-tour and the grade 11 handoffs), APPROACH.md, the lens and the CSTA statements for HS-ALG-PS-03 and HS-ALG-ML-06. The day list matches days.csv word for word. Every count and key was checked: the halving counts 4, 5, 6 and 4, 7, 10, 14 (simulated with the stated lower-middle rule), the day 15 `low < high` bug and its repair, the scan total of 11, the 4/8 and 20/72 comparison counts, all A2 outputs and the repair. Days 18, 19 (including the 40-minute version) and 20 add up to their minutes, and the 25 and 10 minute parts on day 19 match the days.csv note. No FIRM. PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/computer-science-grade-10/s02.md:37 | SOFT | item | Readiness R1 asks for an arrow "from the call for Birch to the definition", which only version B has, so the stem gives away which version uses a procedure | Ask first "Which version uses a procedure?", then for the arrow |
| s02.md:81 | SOFT | item | B's stem (labeled rows, "one of those labels", "show the readings") makes the choice among three options passable by elimination; the justification still carries the measure | Offer a closer option, for example supervised numerical prediction, among the choices |
| s02.md:121 | SOFT | wording | "Tools: None on days 12, 13 and 16 to 20" sits beside an optional editor on day 16 and leaves out day 15, whose print path is the default | "Tools: None on days 12, 13 and 17 to 20; days 15 and 16 on the print path by default" |
| s02.md:79 | SOFT | timing | A2 asks for 8 hand traces (4 lists, 2 versions), Candidate flags taking up to 12 comparisons each, in about 14 minutes; it fits, but only just | Print the Running largest outputs, so students trace only Candidate flags |
| s02.md:127 | SOFT | wording | The family note does not name what a school leaving out the unit leaves out (unit 1 does) | Add "If the school leaves out this unit, it leaves out HS-ALG-PS-03 and HS-ALG-ML-06." |

Counts: 0 FIRM, 5 SOFT.

For the layer above: none
For the layers below: none (unitplan.py check shows no section-file lines for unit 2). Generator note: plan_facts.py reads day 19's 25- and 10-minute parts as a budget for the readiness note, which is harmless here.

Checked:
- Day list against days.csv (script compare, all columns identical).
- Days 12 to 20: kinds, end assessment day 19, readiness day 11 (given) and day 20 (unit 3 items, packet strip for all), retrieval days 12, 13 to 16, 17 and 18, against frame, scope and days.csv.
- Seams to g9 rows and unit 1; handoffs to days 30, 33 and 63 and to grade 11.
- Every key traced: R1, R2, day 13 opener, halving and scan counts, day 15 key, A1 to A3, B and the day 18 practice.
- Minutes: day 13 worked conversion, day 17 opening 10, day 18 45, day 19 45 and 40, day 20 45; marking time.
- APPROACH fields 2, 5, 6, 8, 10; unplugged days 12, 13 and 17 named; device safety on day 14 and optional 15 and 16; no logarithm or notation (frame limit).
- Codes grepped in csta-2026-statements.txt; practices CT7, CT9, IC3, IC5 match frame.
- unitplan.py check.

Not checked: section plans, days, items.

The read found 0 FIRM. Fixed in the unit plan and re-checked: none
unitplan.py check: 0 failures on s02.md. Result after fixes: PASS.

<!-- read-hashes {"unit:computer-science-grade-10:2": {"docs/courses/computer-science-grade-10/s02.md": "351a4a2efa764e6b"}} -->
