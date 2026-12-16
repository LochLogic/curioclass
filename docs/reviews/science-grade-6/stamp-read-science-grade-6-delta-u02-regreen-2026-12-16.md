STATUS: PASS
Line: delta unit:science-grade-6:2
RIPPLE: none

The change splits readiness, M1, E1, E2, E3 into labeled parts, recasts M2 as a plan grid and E4 as one planned comparison, reorders day 43 so M2 and M3 are written and collected before the groups of five, moves day 42's third-input prediction to an independent ticket, adds a three-minute independent faster-transfer decision to day 50 (and points the Limits line at it), rewrites the five section exits as single decisions, and updates the day 50 exit shape. Minutes, points and codes still agree with days.csv days 22, 28, 34, 39, 42 to 44 and 49 to 51 and with the scope; the parent diff touches only unit 6. No hard fault found; the file was not edited. Verdict: PASS.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| docs/courses/science-grade-6/s02.md:112 | SOFT | Day 39 exit's key column never states the chosen pair (A/C); "B/B" is a nonsense option. | Add "Pair: A/C" to the key; replace B/B with C/B. |
| docs/courses/science-grade-6/s02.md:83 | SOFT | The day 50 faster-transfer card sits after the day 51 sentences, away from the day 50 minutes that introduce it. | Move the card text directly after "three for an independent faster-transfer decision". |
| docs/courses/science-grade-6/s02.md:67 | SOFT | "Reserve the third-input row with three contrast labels" is opaque to a teacher. | Say "Leave a third-input row unworked; students predict it and justify each comparison as the independent ticket." |
| docs/courses/science-grade-6/s02.md:93 | SOFT | E4 says "the chosen feature" without first asking students to choose one. | "Choose one feature; plan one comparison ..." |

Counts: 0 FIRM, 4 SOFT.
For the layer above: none
For the lower layers: none
Checked:
- Day 42: 15 + 30 + 5 = 50; ticket inside the 30; goal map exit "Predicts a third input and justifies each comparison" still matches.
- Day 43: 10 + 30 (M2 18 + M3 12) + 10 = 50; days.csv reserves ten minutes for simultaneous groups of five, one minute each plus challenges: 5 + challenges fits in 10 with six groups of five. Day 44: 30 revision + 20 response matches days.csv.
- Day 50: 7 + 3 + 10 + 30 (E1 14 + E2 12 + E4 4) = 50. Day 51: 30 (E1 12 + E2 10 + E4 4 + E3 4) + 10 + 10 readiness = 50, matches days.csv.
- E1 points 2+1+1+1+1+1+1 = 8; E1 to E4 = 8 + 8 + 4 + 2 = 22; 18/22 about 82 percent, unchanged.
- Faster-transfer card: greater absorption of the same incoming light with matched losses gives more energy gained per minute, faster warming; absorption taught days 32 to 33. Correct.
- EP-style physics in exits: day 39 A fastest, C more total than B; day 34 net transfer warmer to cooler; correct.
- Readiness R1/R2 identical to unit 3's item 1 (day two; rose then fell).
Fixed and re-checked: none. unitplan.py check: PASS docs/courses/science-grade-6/s02.md (not edited).

<!-- read-hashes {"unit:science-grade-6:2": {"docs/courses/science-grade-6/s02.md": "58cf5fad33475df0"}} -->
<!-- read-kind delta -->
