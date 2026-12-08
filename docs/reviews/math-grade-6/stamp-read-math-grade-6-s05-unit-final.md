STATUS: PASS
Line: unit math-grade-6 05 (trusted final read)

Read docs/courses/math-grade-6/s05.md in full against the frame's unit 5 row, seams, models and source map rows 6.5, the scope's unit 5 section and its check 2 and 3 lines, days.csv days 82 to 95, and progression rows m6-decimal-operations and m6-long-division with their five assumed grade 5 rows. Span, sections, kinds (7/4/1/1/1), codes, the end window (93 product, 94 prompts, 95 respond), retrieval on days 82 and 88, MP6 and MP8 on day 89, and focus (55 of 550 minutes) all match. Every computation, wrong answer and error example was recomputed and is correct, and the minute splits fit. One FIRM was found: the judging note said the E95 sharing card checks a decimal dividend shared among a whole number, but that card is the whole-number division 42,773 ÷ 84. It is fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s05.md:61 | FIRM | claim not supported by the plan's own items | "Day 91's case ... is checked by ... the E95 sharing cards", but the E95 sharing card is 42,773 ÷ 84, a whole-number dividend | Replace with "the scaled step of the E95 decimal-division card (2678.4 ÷ 72)" (done) |
| s05.md:139-147 | SOFT | exit shape | E82, E83 and E90 each have two parts | Keep one ask per exit |
| s05.md:104 | SOFT | supplies | days.csv lists a ruler and area-model for day 93; field 8 names area-model days as 85, 86 and 88 only, and says day 93 "has no measuring" without naming the ruler | Add "ruler for drawing the day 93 plan; area model also on day 93" |
| s05.md:59 | SOFT | table label | The S5 and S6 owner cell reads "reused from day 93 ...", though S5 and S6 are new items | Owner "section 5.3" |

Counts: 1 FIRM, 3 SOFT.

For the layer above: none
For the layers below: Day 95's E95 cards need a printed decimal-dividend sharing card if the team wants error H rechecked directly.

Checked:
- Header, sections, kinds, codes, generated day list and focus minutes against days.csv
- Retrieval on days 82 and 88 against the assumes of both rows; no readiness owed
- End-window coverage: all four decimal algorithms, long division with a zero quotient digit, and remainder forms suited to the context; no digit ceiling (progression limit)
- All arithmetic in P1, P2, S1 to S6, E82 to E95 and errors A to I
- Minute budgets for days 82, 89, 93, 94 and 95
- Tools, supplies and paper path; no timer; sensitivity; sources
- unitplan.py check

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. s05.md field 5 Judging: "and by the E95 sharing cards" became "and by the scaled step of the E95 decimal-division card (2678.4 ÷ 72)".
unitplan.py check: 0 failures on s05.md. Result after fixes: PASS.

<!-- read-hashes {"unit:math-grade-6:5": {"docs/courses/math-grade-6/s05.md": "b0b56d5e86b99164"}} -->
