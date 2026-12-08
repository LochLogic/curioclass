STATUS: PASS
Line: unit math-grade-7 05 (trusted final read)

Read docs/courses/math-grade-7/s05.md in full, cold, against the frame's unit 5 row, seams and cross-subject lines, the scope and sequence's unit 5 section, prerequisites and focus paragraph, days.csv days 68 to 91 (and the return days it names), the four m7 number-system rows, the rubric, the lens, DEFAULTS.md and the 7.NS.A and 7.EE.B.3 standards text. All keys are right: M1 to M5, N1 to N8, S1 ($24.75), every exit, the retrievals and the error contrasts. Every day sums to 50 minutes, and kinds, codes, assessment days, the day 68 readiness and day 71 refresher, and S1's production, revision and scoring sequence match days.csv. As found, there were three hard faults. (1) The same stale "Section 5.1 remains the recorded section" claim, with every item owned by section 5.1, while days.csv lists 5.1 to 5.6. (2) The instructional-minute figure removed day 88's S1 production but not day 89's five S1 revision minutes, which the scope's focus paragraph tells unit plans to remove from both totals. (3) The handoffs called unlike-fraction addition "strong from unit 4", which no unit 4 day supports; the scope records its last use as grade 5, and the plan's own readiness check treats it that way. All three are now fixed. Verdict as found: FAIL on three FIRMs. After the fixes: PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/math-grade-7/s05.md:7, 21, 64-69, 76-85 | FIRM | contradicts days.csv and itself | "Section 5.1 remains the recorded section", "Section 5.1 completes..." and every M and N item owned by section 5.1. Days.csv (and line 5) list 5.1 to 5.6. | Line 7: six-section statement; line 21: "Sections 5.1 to 5.6 complete..."; owners set to the teaching section (1a, 1b, 1d 5.1; 1c 5.2; 2a 5.3; 2b, 2c, 2d 5.4; parent rows span). Done. |
| s05.md:20 | FIRM | contradicts the scope (focus count) | Day 89's five S1 revision minutes are not removed from either total. The scope says the unit plans fix those minutes and remove them. | "Excluding day 88's 25 production minutes and day 89's five S1 revision minutes gives 852 of 920 instructional minutes, 92.6 percent." Done. |
| s05.md:26 | FIRM | unsupported claim | "Unlike-fraction addition ... strong from unit 4." No unit 4 day uses m5-add-sub-unlike; the scope gives its last use as grade 5 and the plan checks its readiness on day 68. | Now reads "Grade 5 unlike-fraction addition and fraction word problems were last used in grade 5. Fraction division, ... are strong from unit 4." Done. |
| s05.md:22 | SOFT | tools | Tapes are used on days 75, 84 and 87, but days.csv lists only number-line (and calculator and place-value chart) for unit 5. The frame's models table does carry the tape into unit 5, so this is a data gap, not a fault. | For the layer above: add tape-diagram to the tools of days 75, 84 and 87. |
| s05.md:83 | SOFT | coverage | N6 covers sign placement, zero divisors and a contextual quotient, but never asks that every integer quotient with a nonzero divisor is rational (7.NS.A.2b). | Add one clause: "Explain why (-15)/6 is a rational number." |
| s05.md:204 | SOFT | wording | The day 75 exit (a), "the final signed difference from its starting record", is ambiguous between -2 and -6. | Ask for "the final record and its change from the start". |
| s05.md:104 | SOFT | goal map | The day 74 exit kind is "recognize", but the exit asks students to produce a difference and a distance. | Change to "produce". |

Counts: 3 FIRM, 4 SOFT.

For the layer above: (1) scope-and-sequence.md line 5's "each unit temporarily uses `<unit>.1`" is stale against days.csv (5.1 to 5.6). (2) Optional: add tape-diagram to the days.csv tools of days 75, 84 and 87 to match the frame's models table.
For the layers below: no section plans exist; with six sections in days.csv, the merged U3 to U11 document needs section plans 5.1 to 5.6 or a lead ruling that the merged fields stand in.

Checked:
- Day span, sections, kinds (9/4/6/2/2), codes and assessment days against days.csv.
- Day 68 readiness item and day 71 ten-minute use.
- Retrieval rows against the scope's prerequisites (days 69, 75, 76, 77, 83, 84, 85).
- Every key and error contrast, recomputed, including bar notation and remainder reasoning.
- U6 minutes for days 69 to 91, including day 69's 5/25/20 split and day 89's 5/10/5/25/2/3.
- Day 78 = 40 and day 90 = 40 item minutes.
- Focus: 882/950, and the corrected 852/920.
- 7.EE.B.4a is not claimed on days 85 to 87; social studies clock bridge on day 75; credit and debit and asset contexts stay neutral.
- The NS Progression citation is plausible; it was not fetched.
- unitplan.py check: PASS.

Not checked: section plans, days, items.

The read found 3 FIRM. Fixed in the unit plan and re-checked:
1. s05.md lines 7, 21, 64 to 69 and 76 to 85: section statements and owner cells now match days.csv sections 5.1 to 5.6.
2. s05.md line 20: day 89's five S1 revision minutes are removed from both totals: 852 of 920, 92.6 percent.
3. s05.md line 26: unlike-fraction addition is moved from "strong from unit 4" to "last used in grade 5".
unitplan.py check: 0 failures on s05.md. Result after fixes: PASS.

<!-- read-hashes {"unit:math-grade-7:5": {"docs/courses/math-grade-7/s05.md": "26410eb884566856"}} -->
