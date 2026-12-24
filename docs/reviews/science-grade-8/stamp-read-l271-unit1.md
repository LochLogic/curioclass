STATUS: PASS
Line: delta unit:science-grade-8:1
RIPPLE: none

Second read, at commit 73b4bde85. It covers the whole change since the piece last passed.

M3, point by point (item steps, s01.md, days 17 and 19 agree). Each graph: axes with units and the thing kept the same 1, equal steps and three right points 1, pattern 1, prediction 1. That is 4 and 4, total 8.
Three made-up papers:
- One plotting slip, rest right: loses 1 of 8.
- Energy doubled when speed doubles, graph B plotted right: a doubled number alone loses the prediction point. A pattern line that also says "double" does not match the student's own curved graph or its key, so it loses the pattern point too.
- Numbers one to a grid line: loses the equal-steps point once for each graph so drawn. "Straight" for graph B then stands as the student's own graph.

E3, point by point (item steps, s01.md, day 25 agree). Each graph: axes with units 2, equal steps 1, right points 1, kept the same 1, pattern 1, prediction 1. That is 7 and 7, and the comparison is 1, total 15.
Three made-up papers:
- One plotting slip, rest right: loses 1 of 15.
- Energy doubled when speed doubles: the doubled pattern and the 16 joules each lose their point. No credit.
- Numbers one to a grid line on graph B: loses the equal-steps point; right points, pattern and prediction can stand. See the comparison line below.

- Nothing awards credit for energy that doubles with speed. One step could shut the door more firmly, below.
- Ranking on day 22 and mending on day 24, and error J on day 12, agree across s01.md, the days, the openers and errors.csv.
- X8 and E5 steps agree with exit-8, d024 and d025.
- The light item now uses the dark card in both unit plans.
- The cards (M9, K13, R15, B23), the PC medians and the day 22 to 24 minutes were recalculated in the first read and have not changed.
- kit21.py check: 26 days, 0 failures.

| file:line | FIRM or SOFT | issue | exact words |
|---|---|---|---|
| data/plans/science-grade-8/items.csv, s01-M3 and s01-E3, graph B pattern step | SOFT | The prediction step shuts out doubling, and the pattern step does not. If uneven steps make graph B look straight, a marker might pass "twice the speed, twice the energy". The graph's own numbers (1, 4, 9) do not say that, and the wrong-answer sample and s01.md reject it, so no credit is really given. Add: "but not twice the energy". | "or the pattern of the student's own graph (1 point)" |
| data/plans/science-grade-8/items.csv, s01-E3 comparison step | SOFT | No own-graph note. A student whose uneven steps make graph B straight, and who truly reports two straight graphs, loses this point as well as the equal-steps point. | "compares a straight pattern with a curved one, or equal rises with growing rises (1 point)" |
| courses/science-grade-8/u01-2/d008.md:106 | SOFT | The X8 step also accepts a time over a set distance; the sorting line names only speed. Not scored. | "measures speed with a unit" |

<!-- read-kind delta -->
<!-- read-hashes {"unit:science-grade-8:1": {"docs/courses/science-grade-8/s01.md": "360c6003f2f8e231"}} -->
