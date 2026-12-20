STATUS: PASS
Line: days math-grade-2 137-140

Read cold: d137, d138, d139 and d140 in full (teacher and student pages) against the section plan block, the days.csv rows, items.csv, the exit and fact pieces, and DEFAULTS.md and ENGINES.md. Every day runs the explicit shape: Warm-up with items every child marks (I1), a `Show:` line from the closed list with a real teacher move (I2), a 25-minute Independent with named solo work and a small group named from the last exit (I3), and a 5-minute exit every child marks alone with a Tomorrow hand-off (I4). Part minutes add to 60 on each day (137-139: 5+5+6+14+25+5; 140: 5+5+20+25+5). No FIRM found. daycheck shows no failures in the day files; its only FAIL lines are the four days.csv `shows` mismatches, which are data.

Arithmetic:
- Independent: F hearing 8 x 120 s = 16 min (days 137, 138); 7 x 120 s = 14 min (days 139, 140). Each turn is 4 x 25 s + 20 s = 120 s. The waiting-exit group is 6 x 45 s = 4.5 min. Totals 21 min (137, 138) and 19 min (139, 140), within the 25 minutes.
- Pairs: 15 pairs x 2 x 45 s = 22.5 min is NOT used. Pair turns run at the same time, so a day needs 45 s per child (1.5 min for both) inside the 14- or 20-minute Together.
- Exit: 2 min marks + 6 x 20 s = 2 min confirmations + 1 min collect = 5 min.
- Marking: 30 x 20 s = 10 min after class, as the unit plan allows.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d137, d138, d139, d140, `Show:` lines in Together | SOFT | engine | The teacher move is "check every sheet, trace the missing group" but gives no count (fewer than most) at which the whole class is retaught. Reteaching is held back for observation, which fits the plan. | None. A real move is present on every day. |
| d137-d140, Exit ticket | SOFT | other | Six private "confirmations" are pointing or signing, so they cannot raise or lower the score. The exit marks are the evidence. | None. The page already says first marks stand. |
| d140 Warm-up (s08-P140-a/b) | SOFT | other | Repeats the day 138 calculations (74-43, 33+26) in new words, so some children may remember answers. | Data fault, listed below. |
| d139 Independent | SOFT | other | P139-1/2 repeat the exact sums taught in Together (4+4+4, 3+3+3+3 on the same mat). | None. The exit uses new numbers, and the plan allows it. |

Counts: 0 FIRM, 4 SOFT (d137 0 FIRM 1 SOFT; d138 0 FIRM 1 SOFT; d139 0 FIRM 2 SOFT; d140 0 FIRM 2 SOFT).
Items whose printed task or key changed: none
Data fixes for the lead:
1. data/plans/math-grade-2/days.csv rows 137-140, column `shows`: remove the clause "; Add and subtract mentally within 20 = s08-F1xx-1 s08-F1xx-2 s08-F1xx-3 s08-F1xx-4". Daycheck FAILs "shows phrase ... is not in the goal" on all four days. Each goal is array-only and the F slips are owned as observed facts. The day pages cannot fix this.
2. items.csv s08-P140-a/b repeat s08-P138-b/a. Change to new numbers, for example "Take 52 from 87." (35) and "What is 46 plus 28?" (74).
For the layer above:
1. docs/courses/math-grade-2/s08.md F table (about lines 66-69) lists different fact sets than items.csv (for example day 137: 8+7, 6+9, 15-8, 16-9 against items.csv 6+9, 19-5, 2+0, 12-4). The day pages follow items.csv, which the plan and keys copy. Regenerate or edit the unit plan table to match.
For the layers below: n/a
Checked / not checked:
- Checked: minutes and arithmetic; Show lines against the closed list; small groups against handbacks.csv; hand-offs (136 to 137 through 140 to 141); safety (large paper dots, adult-cut slips, no food, no child disclosure; levels private); exit pictures against keys; key-practice and key-checks are teacher-only; the student pages hold no key or right-answer line.
- Not checked: art; every warm-up key (computed in items.csv, each checked by hand and right); days outside 137-140.
The read found 0 FIRM. Fixed and re-checked: none
Checks after fixes: no edits. daycheck: 4 FAIL lines, all days.csv `shows`; dayshape triage: none naming 137-140; unitplan check: PASS.

<!-- read-hashes {"day:math-grade-2:137": {"courses/math-grade-2/u08-2/d137.md": "fc12c789bb5b2a44"}, "day:math-grade-2:138": {"courses/math-grade-2/u08-2/d138.md": "c044f94c3d9533e8"}, "day:math-grade-2:139": {"courses/math-grade-2/u08-2/d139.md": "ed72ff0fea2ec0e9"}, "day:math-grade-2:140": {"courses/math-grade-2/u08-2/d140.md": "82b8cb963d3382c1"}} -->
