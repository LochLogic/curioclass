STATUS: PASS
Line: section social-studies-grade-5 5.4 (trusted final read)

Read docs/courses/social-studies-grade-5/u05-4.md in full (days 71 to 75) against s05.md, days.csv rows 71 to 75 and the course rules. No pieces exist. As found it FAILED: it added assessment items Q8 (1789 timeline) and Q9 (via 5.1) that s05 does not hold and days.csv's day 73 and 74 codes do not list, filling s05's recheck minutes; it rewrote s05's Q6b cases; it replaced s05's X72 Hall passage with New York 1788; and it replaced s05's 0 or 1 scoring. All aligned up. Timing now matches s05 (73: 32 of 35; 74: 31 of 35). Dates in E71, E72, E72T are right.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u05-4.md:8,20,28,108,111,117,120 | FIRM | contradicts layer above | Q8 and Q9 added to the end-of-unit assessment | Removed; owned items Q6b and Q7 comparison/argument, Q1 to Q7 administered; s05's recheck minutes and word budgets restored |
| u05-4.md:24,116,150 | FIRM | contradicts layer above | Q6b cases 4, 7, 10 rewritten; "Data must apply Q5/Q6 corrections" | "Cases print as s05 writes them"; data copies Q5 and Q6 from s05 |
| u05-4.md:10,35-37,88,99 | FIRM | contradicts layer above | E72 replaced s05's X72 (Hall "In imitation") with New York 1788 | E72 restored to s05's Hall and Madison pair, ask and key |
| u05-4.md:22,73,128 | FIRM | contradicts layer above | Own scale replaces s05's 0/1 | Daily exits only; assessment and day 75 use s05's mapping |
| u05-4.md:57,60 | SOFT | retry | R10 (S, audience) served only the removed Q9 | Removed R10 and its shape |
| u05-4.md:10 | SOFT | leftover | "Government operation and amendment proposals overlap" now has no item | Cut at next edit |

Counts: 4 FIRM, 2 SOFT.

Items whose printed task or key changed: none (no item rows yet).
For the layer above: (1) s05 X72: if Hall is judged a reuse (taught on 70), replace with New York's July 26, 1788 declaration. (2) Q6b optional wording: case 4 an unsupported general warrant; case 7 a federal common-law suit; case 10 states no delegated federal power. (3) D1.1.3-5 and D2.His.1.3-5 appear in s05 field 2 but no end-of-unit item; confirm they are practiced only (frame row 5). (4) Owner column: Q6 and Q7 comparison/argument to section 5.4.
For the layers below: X71, X72, X72T captions, R75 cards, assessment masters, records, timing trial.

Checked:
- Days 71 to 75 against days.csv and s05 timing, scoring and field 7.
- E71, E72, E72T against s05; R75 retry keys; errors A, I, H, Q, P.
- Minutes: 71 to 72 and 75 sum to 40; 73 and 74 are 2 + 35 + 3.
Not checked: day files.

The read found 4 FIRM. Fixed and re-checked:
1. u05-4.md: Q8, Q9 and R10 removed; day 73 and 74 minutes and budgets restored.
2. u05-4.md: Q6b rewrites removed.
3. u05-4.md: E72 and days 71 to 72 aligned to s05's X72.
4. u05-4.md: scoring aligned to s05.
Checks: unitplan.py PASS for u05-4.md; plan.py no lines naming the file; gate.py 0 failing findings. Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-grade-5:5.4": {"docs/courses/social-studies-grade-5/u05-4.md": "ed2ee1dc6ab4cab5"}} -->
