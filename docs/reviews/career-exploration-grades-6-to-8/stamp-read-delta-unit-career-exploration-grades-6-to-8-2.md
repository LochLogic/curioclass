STATUS: PASS
Line: delta unit:career-exploration-grades-6-to-8:2
RIPPLE: none

The day 18 repair, the folded feedback days, items Q1, Q2, Q3 and Q5, the exit shapes for days 17 to 27 and errors O and T changed. The keys hold and the parts agree with each other and with the days. The change passes.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| docs/courses/career-exploration-grades-6-to-8/s02.md:95 | SOFT | Q1b looks for a numerical comparison, but this prompt asks only about the pattern and its limits. The student item s02-Q1b already asks for one. | Old: "What warning about automatic ordering follows from this school's pattern and its limits?" New: "What warning about automatic ordering follows from this school's pattern and its limits? Use a numerical comparison." |

Counts: 0 FIRM, 1 SOFT.
For the layer above: none
For the lower layers: none
Checked:
- Q2: $3 at 17 sales is $51, short of $63. $4 at 17 is $68. At $4, 15 sales are $60 and 16 are $64. Key $4 and 16 holds.
- Q3a: pads 13 less 4 is 9 short, notebooks 9 less 7 is 2 short.
- Q1b: 77 and 79 both exceed 62 and 68.
- Q5: a trade-off asks for both the benefit and the risk, as days.csv does. Its miss is now error T, which is in the register and in a day 30 group.
- Error O (supplies all get used) matches the day 24 exit and the day 25 return.
- Day 18 repair: 10 less 6 is 4, and 2 + 2 + 6 = 10 minutes. The example does not reuse the readiness figures.
- Day 28: 4 + 11 + 11 + 12 + 7 = 45. Day 29: 3 + 8 + 7 + 8 + 4 + 4 + 3 + 5 + 3 = 45. Day 30: 5 + 18 + 9 + 3 = 35, plus 10 for readiness.
- Folded days 17, 20 and 25 match the shorter path paragraph.
- New exit shapes for days 17 to 27 match the items.csv exits.

Fixed and re-checked: none. Gate and unitplan.py check: not run (the read rules bar the gate).

<!-- read-kind delta -->
<!-- read-hashes {"unit:career-exploration-grades-6-to-8:2": {"docs/courses/career-exploration-grades-6-to-8/s02.md": "35087f6f872764ab"}} -->
