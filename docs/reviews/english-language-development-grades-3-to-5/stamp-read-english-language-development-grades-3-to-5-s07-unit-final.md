STATUS: FAIL
Line: unit english-language-development-grades-3-to-5 7

Read cold: s07.md in full with its facts view (plan_facts.py), the frame row for unit 7 and every frame line naming it (handoffs from g2-ma-argue and to g4-ma-argue, the claim chart, the grade 3 year-end check, cross-subject hosts), the scope's unit 7 section, the grade 3 year map and retrieval table, the course-level checks and the shorter path, days.csv rows 114 to 132, the progression rows g2-ma-argue, g3-ma-argue, g3-si-argue and g4-ma-argue, the ELD K to 2 days that hand the row on (404 to 425, 453 to 455), the math grade 3 days.csv rows 92 to 133 behind the host claims and error C, APPROACH, the lens, UNIT-PLAN and the WIDA planning words for the three codes. The plan agrees with the layers above on day span, kinds (5, 3, 8, 2, 1), codes, retrieval days 115 and 118, withdrawal days, the end test, the carried-unscored record and safety. The fraction content, keys and samples are correct (7/6 and 11/6 beat 7/8 and 11/8 on same-whole lines; 481 has eight tens to 418's one). As found it had two FIRMs: a shorter-path line that contradicts the scope's five-minute fold-in, and a sources line that sends the course logic model (C16) to the approach page's "Daily evidence" section, which is not a logic model, with no statement that the plan is untried, which APPROACH field 10 requires.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s07.md:21 | FIRM | contradicts layer above | Shorter path says "use three of day 123's model minutes for day 122's oral card build"; the scope folds a Fluency day's rehearsal into the first five minutes of the next teaching day. | Replaced with "day 122's oral card build takes the first five minutes of day 123, setup included, and day 123's modeling drops to three minutes (5 + 3 + 6 + 12 + 4 = 30)." |
| s07.md:151 | FIRM | false pointer; field missing | Points to the approach's "Daily evidence" as the course logic model (C16); no line says the plan is untried and claims no effect (APPROACH field 10, C16). | Replaced with "See the course logic model (C16) for the planned link between rehearsal and an independent argument. The plan has not been tried with students, and no claim of effect is made." |
| s07.md:140 | SOFT | frame mismatch | Family note frame "I think ___ because the line shows ___" differs from the class frame "I claim ___ because the model shows ___". | Optional: use the class frame in both languages. |
| s07.md:52 | SOFT | timing | Day 118 "group retrieval six minutes" is not tied to a named block of the day budget. | Say it takes the 6 modeling or recall minutes. |
| s07.md:67 | SOFT | item | 1b has two speakers only, so a pick is a coin flip; the look-for (a model feature) carries it. | None needed; keep the look-for strict. |
| s07.md:147-150 | SOFT | house rule | Source links carry a publisher domain; fine in sources, but keep publisher names out of the body. | None. |

Counts: 2 FIRM, 4 SOFT.

For the layer above: none required. Generator notes (scripts/unit_skeleton.py facts view, not the unit): (1) the "Owned codes on no assessment day" line lists WIDA.ELD-SI.K-3.Argue, which is a review id here (owned in unit 3, frame row 254), so the line should exclude ids the frame marks as review; (2) field 5 prints two "Time" lines ("2 rows below to sample" and "1 row below to sample"); one line per unit would do. Scope typo: unit 7 Host bullet reads "M.ath"; suggest "Math".
For the layers below: none (section plans not opened).

Late leans: none fall in unit 7.

Checked:
- Day list against days.csv rows 114 to 132, cell by cell: identical.
- Header counts, weeks 23 to 27, host and cross-subject rows against frame and scope.
- Retrieval days 115 (g2-ma-argue, 10 minutes after the opener) and 118 (g3-si-argue through use); handoff days 453 and 455 in ELD K to 2 days.csv; unit 9 retrieval on day 162.
- Withdrawal days per entry point against scope (5 and 6 after 118, 3 and 4 from 127, 1 and 2 before 130).
- End test items, keys, look-fors and two samples per item per entry point; each part taught before day 130; timing 2 + 5 + 4 + 17 + 2 and 2 + 3 + 23 + 2; marking 15 + 30 minutes; respond day 3 + 4 + 16 + 5 + 2.
- Fraction facts and the host lesson titles against math grade 3 days.csv base numbers 3.5.12, 3.5.15, 3.5.16 and 3.6.4.
- APPROACH fields 1 to 10, sensitivity line, Spanish family note, US spelling, no em dashes, "Curio Class" in full.
- unitplan.py check: PASS on s07.md before and after.

Not checked: section plans, days, items.

The read found 2 FIRM. Fixed in the unit plan and re-checked:
1. s07.md line 21: shorter-path fold-in set to the first five minutes of day 123, with the day's arithmetic.
2. s07.md line 151: C16 pointer corrected and the untried, no-effect statement added.
unitplan.py check: 0 failures on s07.md. Result after fixes: PASS.

As read, the unit failed on the FIRM(s) above; the fixes are filed as a fix-pass read with a final re-check.

<!-- read-hashes {"unit:english-language-development-grades-3-to-5:7": {"docs/courses/english-language-development-grades-3-to-5/s07.md": "108f280b89285f9d"}} -->
