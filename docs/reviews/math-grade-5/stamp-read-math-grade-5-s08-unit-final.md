STATUS: PASS
Line: unit math-grade-5 08 (trusted final read)

Read docs/courses/math-grade-5/s08.md in full (days 110 to 118, powers of ten and measurement conversion) against the frame's unit 8 row and science cross-subject lines, the scope and sequence's unit 8 section and focus table (240 of 420 major minutes), days.csv rows 110 to 118, and progression rows m5-powers-of-ten and m5-measurement-conversion. Day span, kinds, codes, warm-up days 112 and 115, retrieval days 110 and 112, assessment windows 114 and 116, the day 114 metric-chain extension and the day 115 gram-kilogram data all match. Budgets all total 60. As found there were two FIRMs: the formative customary item C1 required 31.5 divided by 12 = 2.625, a decimal quotient in thousandths by a two-digit divisor, beyond 5.NBT.B.7's hundredths limit; and a retrieval row credited days.csv with m4-multiply-multidigit on day 112, which days.csv does not name. Both are fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s08.md:52, 61 | FIRM | beyond grade | C1 key 51 - 19.5 = 31.5 inches, 31.5 / 12 = 2.625 feet: the decimal quotient goes to thousandths (5.NBT.B.7 stops at hundredths) | Remove 21 inches: 51 - 21 = 30 inches = 2.5 feet (item and look-for) |
| s08.md:43 | FIRM | claim days.csv does not support | Row "Retrieve m4-multiply-multidigit" is labeled as a days.csv task; day 112 names m5-multiply-algorithm (warm-up), not m4-multiply-multidigit | "Maintenance: m5-multiply-algorithm in the scheduled warm-up (unit 5 methods)." |
| s08.md:52 | SOFT | layer above intent | days.csv day 117 reuses the day 116 customary multi-step product for 5.MD.A.1; the plan keeps it formative and adds fresh S1. Coverage still holds (M1 multi-step metric, S1 customary) | Optional: score C1 after its day 117 revision |
| s08.md:72 | SOFT | self-consistency | "No scored product is made on its scoring day", yet P1, P2 and S1 are revised on day 118 and scored after class on day 118 | Score after day 119, or reword |
| s08.md:111 | SOFT | exit shape | Day 111 exit has two parts with four asks | Split (b) into practice |
| s08.md:146 | SOFT | source | Cites older 2012/2015 Progressions drafts with page numbers that cannot be checked, while the frame cites compiled NBT PDF 74 (68) and GM PDF 116 (110) | Cite the compiled pages the frame names |
| s08.md | SOFT | talk norm | "Hands up by item sets the groups" makes misses public | Sort from marked papers |

Counts: 2 FIRM, 5 SOFT.

For the layer above: none
For the layers below: Section 8.2 should use the revised C1 numbers (21 inches removed; 30 inches = 2.5 feet).

Checked:
- Header, kinds, minutes (240/180), 57.1 percent major allocation against the scope table
- Retrieval rows against days.csv; progression assumes and limits (whole-number exponents, within one system)
- Every key: P1, P2, M1, C1, S1, the warm-up products, all exits and the ten day 118 alternates
- Items assessed after teaching (C1 kept formative; S1 after day 116)
- Day budgets (all 60), revision windows, marking time for 30
- Contexts: all invented; unit relationships stated in each prompt
- unitplan.py check

Not checked: section plans, days, items.

The read found 2 FIRM. Fixed in the unit plan and re-checked:
1. s08.md C1 item and look-for: 19.5 inches became 21 inches; key became 51 - 21 = 30 inches = 2.5 feet.
2. s08.md day 112 retrieval row relabeled as m5-multiply-algorithm warm-up maintenance.
unitplan.py check: 0 failures on s08.md. Result after fixes: PASS.

<!-- read-hashes {"unit:math-grade-5:8": {"docs/courses/math-grade-5/s08.md": "3115caf440095090"}} -->
