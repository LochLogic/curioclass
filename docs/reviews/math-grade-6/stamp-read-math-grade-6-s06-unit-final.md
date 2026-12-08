STATUS: PASS
Line: unit math-grade-6 06 (trusted final read)

Read docs/courses/math-grade-6/s06.md in full against the frame's unit 6 row, seams, models, source map row 6.6 and check 2, the scope's unit 6 section, days.csv days 96 to 117, the five progression rows (m6-one-step-equations, m6-expressions-variables, m6-equivalent-expressions, m6-exponents, m6-dependent-variables) and their seven assumed grade 5 rows, plus science 6 day 19 for the day 112 data handoff. Span, sections, kinds (13/3/3/2/1), codes per day, the mid check on 103 with response openings on 104 and 105, the end window 115 to 117, MP7 on days 101 and 107, MP3 on day 111, and focus (842 of 890 minutes, matching the days.csv notes) all match. Every item, exit, E117 card and error example was recomputed and is correct. Day 116's 10/10/10/10 split matches its items. One FIRM was found: field 8 claimed grid paper and a ruler on days 112 and 117, which days.csv does not list. It is fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s06.md:150 | FIRM | mechanical field against data | "grid paper and ruler also on days 112 and 117" contradicts days.csv, which lists grid paper on days 104 and 113 to 115, a ruler on 113 to 115 and colored pencils on 113 | "(grid paper on days 104 and 113 to 115, ruler on days 113 to 115), and optional colored pencils on day 113" (done) |
| s06.md:149 | SOFT | tools list | "tape diagram (96, 99 to 103)" includes day 101, which has no tool in days.csv, and leaves out 116 and 117 | "tape diagram (96, 99, 100, 102, 103, 116, 117)" |
| s06.md:53-81 | SOFT | table column | The "Part (own words)" cells copy the standard text verbatim | Paraphrase, or rename the column |
| s06.md:195-211 | SOFT | exit shape | E97, E99, E101, E104, E109, E110 and E114 have two parts | Keep one ask per exit |
| s06.md:72 | SOFT | time | S2 has 2 minutes for a definition, an expression and two value sets | Take 1 minute from S5 |

Counts: 1 FIRM, 4 SOFT.

For the layer above: none
For the layers below: Day 112 depends on the science day 19 record being kept; the section plan should print the fallback table.

Checked:
- Header, sections, kinds, codes, generated day list and focus minutes against days.csv
- Retrieval on days 96, 104, 108 and 112 against the rows' assumes; no readiness owed
- Coverage of 6.EE.B.5 to B.7, A.1, A.2a to c, A.3, A.4 and C.9 per the scope (non-whole-number bases, factoring, all-values equivalence, y = kx and y = x + c), within limits (nonnegative, one-step, no exponent laws)
- All arithmetic in fields 4, 5 and 6, U3 and E117
- Minute budgets for days 96, 103, 115, 116 and 117
- Hourly-pay sensitivity (fictional rates), the science handoff, sources
- unitplan.py check

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. s06.md field 8: the supplies parenthesis now matches days.csv (grid paper on days 104 and 113 to 115, ruler on days 113 to 115, colored pencils on day 113).
unitplan.py check: 0 failures on s06.md. Result after fixes: PASS.

<!-- read-hashes {"unit:math-grade-6:6": {"docs/courses/math-grade-6/s06.md": "e96653271b94d669"}} -->
