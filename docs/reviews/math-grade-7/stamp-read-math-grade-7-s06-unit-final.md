STATUS: PASS
Line: unit math-grade-7 06 (trusted final read)

Read docs/courses/math-grade-7/s06.md in full, cold, against the frame's unit 6 row, seams and models, the scope and sequence's unit 6 section and course-check lines, days.csv days 92 to 118 (and days 119, 120, 124 and 159 as named returns), the m7-two-step-equations, m7-two-step-inequalities and m7-linear-expressions rows, the rubric, the lens, DEFAULTS.md and the 7.EE standards text. Every key and wrong answer checks: M1 to M3, N1 to N3, I1 and I2, R1, all exits (for example 76/7 on day 110 and -17/4 in M2), the retrievals and error contrasts A to K. Every U6 day sums to 50; the day 104 and 117 sittings are 40 minutes each; kinds (10/6/7/2/2), codes, MP2 on day 98, MP7 on day 112, the day 110 fee extension and the saved-work reuse match days.csv. The focus figures are right: 1,120 of 1,150, and 1,080 of 1,110 after the 40 saved-work minutes. The only hard fault, as found, was the same stale section claim: "Section 6.1 remains the recorded section", "End-of-unit items belong to section 6.1", and every item owned by section 6.1, while days.csv and the header list 6.1 to 6.6. That is now fixed. Verdict as found: FAIL on one FIRM. After the fix: PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/math-grade-7/s06.md:7, 62-64, 72-77, 202 | FIRM | contradicts days.csv and itself | Section 6.1 is called the recorded section and owns every assessment item; days.csv (and line 5) list 6.1 to 6.6. | Line 7: six-section statement; U3 intro: "End-of-unit items are written in field 5, each owned by the section named there"; owners set to the teaching section (M1 6.1 and 6.2; M2 6.2; M3 6.2 and 6.3; 7.EE.B.4 6.1 to 6.4; N1 6.1 and 6.3; N2 6.2 and 6.3; I1 and I2 6.4; N3 6.5 and 6.6; R1 6.6). Done. |
| s06.md:77, 229 | SOFT | placement | The R1 7.EE.A.2 draft is made on day 115, whose days.csv codes are 7.EE.A.1 and 7.G.B.4, and it is revised on 116. Days.csv attaches the retained rewrite to day 116. Earlier teaching (unit 4 days 52 and 55, days 103 and 111) supports it, so it is not assessed before it is taught. | Section plan: draft R1 inside day 116 after the order comparison, or add ~7.EE.A.2 to day 115's row. |
| s06.md:44 | SOFT | labeling | The mixed-retrieval day list includes 112, then says 112 uses its own opening. | Drop 112 from the list. |
| s06.md:47-48 | SOFT | order | The field 4 retrieval rows run 111 before 109. | Reorder by day. |
| s06.md:28 | SOFT | handoff | "Protractor use [is] strong from units 1 and 3": unit 3 uses no protractor, and the line is not needed for unit 6. | Drop "and protractor use" or say "unit 1". |

Counts: 1 FIRM, 4 SOFT.

For the layer above: scope-and-sequence.md line 5's "each unit temporarily uses `<unit>.1`" is stale against days.csv (6.1 to 6.6).
For the layers below: no section plans exist; with six sections in days.csv, section plans 6.1 to 6.6 are due or the lead confirms the merged U3 to U11 fields stand in. R1's draft placement (day 115 against day 116), as above.

Checked:
- Day span 92 to 118, sections, kinds, codes, mid and end assessment days, respond days 105 and 118, and no unit 7 readiness inside the unit (day 120 is outside).
- Retrieval rows against the scope (days 92, 99, 106, 111) and days.csv openings (109 scale, 112 proportional, 115 circle).
- Every equation, inequality and expression key recomputed, including the endpoints, rays and whole-count domains.
- U6 minutes for every day.
- 7.EE.B.4a, 7.EE.B.4b, 7.EE.A.1 and 7.EE.A.2 coverage across N1 to N3, I1, I2 and R1.
- Focus arithmetic.
- Hangers only for positive masses; no countdown timer; neutral fee contexts.
- The EE Progression citation is plausible; it was not fetched.
- unitplan.py check: PASS.

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. s06.md line 7, the U3 intro (line 202) and owner cells on lines 62 to 64 and 72 to 77 now match days.csv sections 6.1 to 6.6.
unitplan.py check: 0 failures on s06.md. Result after fixes: PASS.

<!-- read-hashes {"unit:math-grade-7:6": {"docs/courses/math-grade-7/s06.md": "6d288b596b4092f6"}} -->
