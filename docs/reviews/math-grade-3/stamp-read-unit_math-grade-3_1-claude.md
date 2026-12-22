STATUS: PASS
Line: delta unit:math-grade-3:1
RIPPLE: none

The only change is the day 21 lead line in field 5 of docs/courses/math-grade-3/s01.md (line 77). It used to say "Use the saved scaled graphs for short comparison questions". It now says: score the saved scaled graphs for construction, use the fresh item 2 graph for comparisons, then explain an equal-group situation with an array and product. I read it against the unchanged lines in the same file. Item 1 (line 82) is the saved day 6 construction, scored on day 21. Item 2 (line 83) is a fresh bar graph from 0 to 24 by twos for the one-step and two-step comparisons. Item 3 (line 84) is the 7 times 4 array task. The sitting note (line 92) reserves item 2's data set, and line 78 says no graph is redrawn. The new line agrees with every one of these, and it removes the old contradiction where the comparisons used the saved graphs while item 2 supplied a fresh graph. Section 1.5 (u01-5.md lines 18 to 26 and 89) already scores the saved graphs and gives item 2 as a fresh Classroom Choices graph, so the section below agrees and needs no look. Section 1.2 (u01-2.md) owns item 1 and the day 6 to 8 construction, feedback and revision, and the change does not touch them. The change sets no minutes, codes or days. The wording is plain, age-fit and has no em dashes. `scripts/unitplan.py check math-grade-3` gives PASS for s01.md and for every other plan. No FIRM; no edit made.

| File:line | Severity | What | Fix |
|---|---|---|---|
| docs/courses/math-grade-3/s01.md:190 (days.csv day list) | SOFT | The day 21 goal in days.csv still reads "Use the saved scaled graphs for short comparison questions", which is the old wording. The day's note in the same row matches the new line: score the retained graphs, then solve short questions. | not fixed (data/, see below) |

For the layer above: none.

Data fixes for the lead: data/plans/math-grade-3/days.csv day 21 goal. Change "Use the saved scaled graphs for short comparison questions, then explain an equal-group situation with an array and product." to something like "Score the saved scaled graphs, solve short comparison questions on a fresh graph, then explain an equal-group situation with an array and product." so the goal matches field 5 and section 1.5.

<!-- read-kind delta -->

<!-- read-kind delta -->
<!-- read-hashes {"unit:math-grade-3:1": {"docs/courses/math-grade-3/s01.md": "e050dea2fd7de75d"}} -->
