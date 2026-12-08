STATUS: PASS
Line: unit math-grade-4 02 (trusted final read)

Read docs/courses/math-grade-4/s02.md in full against the frame (unit 2 row, seams, models, W.4.1 bridge, course checks), the scope and sequence (unit 2 section and focus ledger), days.csv days 9 to 25, progression rows m4-equivalent-fractions and m4-compare-fractions (one hop to the grade 3 fraction rows and m4-factors-multiples), 4.NF.A.1 and 4.NF.A.2. Day span, sections, kinds, codes, assessed day 24, respond day 25, retrievals (days 9, 10, 11, 13, 14), the W.4.1 bridge on days 19 and 21, the 660-minute ledger (12 lessons at 55), the denominator limit and the no-multiply-by-one rule all match. Every item and exit checks (for example 13/10 = 26/20, 15/6 = 5/2, 4/10 < 1/2 < 7/12, 28/40 < 30/40, 14/8 > 14/10, 9/15 < 10/15, 55/60 > 48/60, 8/5 = 24/15 < 25/15). Day 24 items fill 45 minutes and day 25 fills 60. Two FIRMs, both contradictions of the layers above or of the plan itself, are fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/math-grade-4/s02.md:19 | FIRM | contradicts days.csv and scope | Places the reverse grouping (dividing both counts) on day 16; days.csv and the scope put it on day 18 (base 2.11), and day 16 is the critique. The same line then called day 18 "consolidating established methods" | "Model subdivision on day 14; step back for the critique on day 16. Model the reverse, grouping parts and dividing both counts, on day 18." and "Days 17 and 22 consolidate established methods; day 18 practices after that model." (done) |
| docs/courses/math-grade-4/s02.md:26 | FIRM | self-contradiction / supplies | Says supplied strips are withdrawn on day 19, but the plan's own day 19 practice compares on strips and days.csv supplies strips on days 19 to 23 | "Keep strips on hand through day 23, as days.csv supplies them; withdraw supplied area diagrams on day 20 and partitioned lines on day 23" (done) |
| docs/courses/math-grade-4/s02.md:22 | SOFT | practices | MP7 is placed on day 14; days.csv names MP7 on day 16 | Name day 16 (or days 14 and 16) for MP7 |
| docs/courses/math-grade-4/s02.md:57 | SOFT | item | Item 2 holds two asks, (a) and (b) | Split into two items within its 8 minutes |
| docs/courses/math-grade-4/s02.md:83 | SOFT | time | Day 9 exit (two rectangles in sixths, rename in thirds, plus a number line with explanation) is heavy for five minutes | Drop part (b) or the drawing of the second rectangle |
| docs/courses/math-grade-4/s02.md:61 | SOFT | wording | Assessment item 6 is labeled "Invented for practice" | "Invented context" |
| docs/courses/math-grade-4/s02.md:26 | SOFT | supplies | Models are restored for day 25 repair, but days.csv day 25 lists no supplies | Days.csv day 25 could list fraction strips |

Counts: 2 FIRM, 5 SOFT.

For the layer above: none required. Optional: days.csv day 25 supplies could list "fraction strips (no-kit: folded paper)" to match the repair.
For the layers below: day 18's days.csv kind is Fluency, but its note introduces the reverse grouping explanation for the first time. Section 2.2 should teach the reverse explicitly before practice. Section plans keep the reserved item and exit instances out of practice.

Checked:
- Header, sections, kinds and day list against days.csv; unitplan.py check.
- Frame unit 2 row (merge of 2.1 and 2.2 on day 9, expected error, limits), seams, models, MP3/MP7, W.4.1 bridge, check-set decision.
- Scope unit 2 section (days 18, 19 and 21 directions), focus ledger 660 of 900, returns to days 26, 45, 56 and 153.
- Arithmetic of every retrieval, item and exit; minute totals for days 9, 24 and 25.
- Full coverage of 4.NF.A.1 and 4.NF.A.2 on day 24 (model explanation, generation, benchmark, common denominator, common numerator, same whole, symbols).
- Exit kinds against goal verbs; new cases; taught before assessed.
- Contexts: paper strips and jugs only; no real-world facts or named people.

Not checked: section plans, days, items.

The read found 2 FIRM. Fixed in the unit plan and re-checked:
1. s02.md line 19: reverse grouping placed on day 18, matching days.csv and scope; consolidation days corrected.
2. s02.md line 26: strip withdrawal made consistent with day 19 practice and days.csv supplies.
unitplan.py check: 0 failures on s02.md. Result after fixes: PASS.

<!-- read-hashes {"unit:math-grade-4:2": {"docs/courses/math-grade-4/s02.md": "534286fd5100bd4f"}} -->
