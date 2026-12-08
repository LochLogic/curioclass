STATUS: PASS
Line: unit math-grade-5 09 (trusted final read)

Read docs/courses/math-grade-5/s09.md in full (days 119 to 134, unlike fractions, line plots and scaling) against the frame's unit 9 row and science line-plot line, the scope and sequence's unit 9 section and focus table, days.csv rows 119 to 134, and progression rows m5-add-sub-unlike, m5-fraction-add-sub-problems, m5-line-plots and m5-scaling. Day span, sections, kinds (9/1/4/1/1), codes, warm-up days, retrieval days 119, 123, 125 and 127, assessment windows 123, 125, 126 and 132, original day 131, the day 124 extension and MP2/MP3 placements all match. Every fraction key checks, and every budget totals 60. As found there were two FIRMs. First, the plan stated 795 of 840 major minutes, contradicting the scope's allocation of 800 of 840, which unit plans are told to preserve. Second, it listed M1 (5.NBT.B.5) as a day 133 end-of-unit item, but days.csv gives day 133 no 5.NBT.B.5 code. Both are fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s09.md:23 | FIRM | contradicts scope | "Major work takes 795 of 840 minutes (94.6 percent)"; scope: 800 of 840, only the 40 construction minutes excluded, "preserve these allocations" | "Major work takes 800 of 840 minutes (95.2 percent), as the scope and sequence allocates: only the 40 construction minutes on days 125 and 126 are excluded." |
| s09.md:61, 71, 75 | FIRM | codes per day vs days.csv | M1 row dated day 133 with code 5.NBT.B.5 and "Reuse M1 on day 133"; day 133 carries no 5.NBT.B.5 | Row dated day 130 (which carries the code), marked as maintenance outside day 133's record; "Reuse M1 on day 133" removed; "end-of-unit fluency evidence" became "maintenance fluency evidence" |
| s09.md:25 | SOFT | supplies vs days.csv | Strips are withdrawn on day 123, but days.csv supplies fraction strips again on day 131 | Add "restore strips on day 131 for repartitioning" |
| s09.md | SOFT | exit shape | Days 123, 126 and 132 exits carry several asks or two parts | Trim to one ask |
| s09.md:70 | SOFT | self-consistency | "No scored work is made on its scoring day", yet S1 and C1 are revised and scored on the same day | Reword or score a day later |
| s09.md | SOFT | talk norm | "Hands up by item sets the groups" | Sort from marked papers |
| s09.md:77 | SOFT | time | Day 133 holds 20 minutes of "independent checking" against 24 minutes of new work; the time is usable but thin | Allow access time there explicitly |

Counts: 2 FIRM, 5 SOFT.

For the layer above: none
For the layers below: Section 9.4 should date M1 to day 130 as maintenance and not list it in the day 133 record.

Checked:
- Header, kinds, minutes (540/60/240), focus allocation against the scope table
- Retrieval rows and days against scope; progression limits (common denominator need not be least; halves, fourths, eighths; positive quantities for scaling; zero case)
- Every key: C1, P1, P2, S1a/b, M1, warm-ups, 14 exits, 12 day 134 alternates, the extension
- Items taught before assessed (P1 after days 120 and 122; P2 after day 125; S1 after days 127 to 131)
- Day budgets (all 60), revision and scoring windows
- Contexts all invented; no home measurements
- unitplan.py check

Not checked: section plans, days, items.

The read found 2 FIRM. Fixed in the unit plan and re-checked:
1. s09.md Rigor line: major minutes set to 800 of 840 (95.2 percent), matching the scope.
2. s09.md M1: day moved from 133 to 130, marked maintenance outside day 133's record; the day 133 reuse wording was removed in the M1 judgment and fluency lines.
unitplan.py check: 0 failures on s09.md. Result after fixes: PASS.

<!-- read-hashes {"unit:math-grade-5:9": {"docs/courses/math-grade-5/s09.md": "2b19c85e8fce5fee"}} -->
