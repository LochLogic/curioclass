STATUS: PASS
Line: unit math-grade-7 04 (trusted final read)

Read docs/courses/math-grade-7/s04.md in full, cold, against the frame's unit 4 row, seams, models and cross-subject lines, the scope and sequence's unit 4 section, prerequisites and focus counts, days.csv days 47 to 68 (and the return days it names), the m7-unit-rate-fractions and m7-percent-problems progression rows, the rubric, the math lens, DEFAULTS.md and the standards text for 7.RP.A.1, 7.RP.A.3 and 7.EE.A.2. Every worked number, item key, exit key, error-register contrast, retrieval answer and minute budget checks out; kinds, codes, assessment days, readiness day 68, the day 62 interest extension and the focus arithmetic (810 of 900; 771 of 876, 88.0 percent) match the layers above. As found, the plan had one hard fault: it said section 4.1 is "the recorded section" and gave every assessment item to section 4.1, while days.csv and the plan's own header list six sections, 4.1 to 4.6. That is now fixed. Verdict as found: FAIL on one FIRM. After the fix: PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/math-grade-7/s04.md:7, 23, 59, 73-78 | FIRM | contradicts days.csv and itself | "Section 4.1 remains the recorded section", "Section 4.1 carries the listed work" and owner "section 4.1" on day 57 and 67 items. Days.csv (and line 5) split the unit into 4.1 to 4.6. | Line 7: say days.csv records six sections and the U3 to U11 fields carry all six until section plans exist; line 23: "Sections 4.1 to 4.6 carry the listed work"; owners set to the section that teaches each item (M2 4.2 and 4.3; N2 4.4 and 4.5; N3, N4 4.4; N5 4.1 and 4.3; N6 4.2; N7 4.2 and 4.3). Done. |
| s04.md:76 | SOFT | codes | N5 (5 of the 40 day 67 minutes) assesses 7.RP.A.2b and 2c, which are not in day 67's days.csv codes and are not among the item types its note lists. The codes are on days 48, 50 and 55, so this is defensible. | Optional: put the minutes into another short 7.RP.A.1 or 7.RP.A.3 prompt, or keep N5 and label it as a spaced-retrieval sample. |
| s04.md:189 | SOFT | codes | The day 51 exit is labeled 7.EE.A.2 (no "~"). Day 51's days.csv codes are 7.RP.A.3 only, and the plan's own convention marks the begun part as ~7.EE.A.2. | Label it "7.RP.A.3; ~7.EE.A.2" or drop 7.EE.A.2. |
| s04.md:50 | SOFT | opening | The day 50 opening retrieves m6-dependent-variables. Days.csv names spaced mixed practice of taught proportional reasoning, and the scope places that row's retrieval on day 17. A = 3L is proportional, so the conflict is small. | Call it mixed proportional retrieval (A = 3L) rather than grade 6 row retrieval. |
| s04.md:43, 45 | SOFT | labeling | The day 47 fraction-division and day 51 equivalent-expression retrievals sit under the "(days.csv)" column but come from the plan, not from days.csv. | Mark them "added by the plan". |
| s04.md:104 | SOFT | goal map | The day 63 exit kind is "recognize", but the exit asks students to produce two errors and a denominator. | Change to "produce". |

Counts: 1 FIRM, 5 SOFT.

For the layer above: scope-and-sequence.md line 5, "Section planning has not begun: each unit temporarily uses `<unit>.1`", is stale: days.csv now splits unit 4 into 4.1 to 4.6. Suggested change: "Days.csv records each unit's sections; section plans are not yet written."
For the layers below: no section plans exist (u04-*.md). UNIT-PLAN.md reserves the merged U3 to U11 document for one-section units, so section plans 4.1 to 4.6 are now due, or the lead confirms the merged fields stand in.

Checked:
- Header, day span 47 to 68, sections, kinds (7/2/9/2/2), codes and assessment days against days.csv.
- Retrieval rows against the scope's prerequisites table (m6-percent, ratio parts, unit rate, conversion, fraction division, long division, equivalent expressions, GCF).
- Every key: M1, M2, S1, S2, N1 to N7, exits 47 to 68, retrieval answers and error contrasts (A to J), all recomputed.
- Every U6 day sums to 50 minutes. Day 57 M1+M2 = 40, day 67 N1 to N7 = 40, day 62 = 5+16+4+15+5+5, day 68 = 40+10.
- Coverage of every 7.RP.A.3 context (interest via the saved S2, tax, tip, markup, markdown, commission, fees, change, error) and 7.RP.A.1 (like and different units, lengths, areas).
- Focus figures: 810/900, and 771/876 = 88.0 percent.
- Day 66 science and Roman-economy bridge, calculators only after estimates, no compound interest, no family finances.
- The Ratio Progression citation is plausible; it was not fetched.
- unitplan.py check: PASS.

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. s04.md line 7: the false "recorded section" sentence was replaced with the six-section statement. Line 23 now reads "Sections 4.1 to 4.6". Owner cells on lines 59 and 73 to 78 now name the teaching sections.
unitplan.py check: 0 failures on s04.md. Result after fixes: PASS.

<!-- read-hashes {"unit:math-grade-7:4": {"docs/courses/math-grade-7/s04.md": "287f190ecdf04c62"}} -->
