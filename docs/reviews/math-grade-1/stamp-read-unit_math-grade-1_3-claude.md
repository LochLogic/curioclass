STATUS: PASS
Line: delta unit:math-grade-1:3
RIPPLE: none

The parent diff (scope and sequence) changes four things: retrieval now happens in the opening day's warm-up (day shape, 2026-12-14) rather than after its hook; the observation total rises from 411 to 414 (days 53 and 54 now 18 minutes each, day 67 12 minutes); unit 3's major and instructional minutes fall from 1,525 to 1,522 and the course totals to 7,008 / 8,111 (still 86.4 percent); and the day 66 to 67 closing fluency records now run 15, 12 and the last three in day 68's first three minutes. Unit 3 leans directly on the changed lines: its focus row quoted 1,525 / 1,525 and sixty observation minutes, field 5 and the day tables gave M1 fifteen minutes on each of days 53 and 54 and M3 fifteen minutes on each of days 66 and 67, and U8 closed the observation groups on day 67. Each now contradicted the parent (and the day pages and section plans 3.3, 3.4 and 3.6, which already follow it: M1 about 70 seconds a child, 18 minutes; M3 roster 16 to 27 in 12 minutes on day 67 and 28 to 30 in day 68's first three minutes). These were FIRM (a unit plan contradicting the layer above, with minute plans that do not match what the days run); I fixed all ten lines in s03.md and re-ran unitplan.py check math-grade-1 (44 PASS, 0 FAIL). Minute sums inside the changed day rows stay at their old totals (day 53: 6 + 21 + 18; day 54: 4 + 4 + 10 + 9 + 18; day 67: 12 + 6 + 4 + 12 + 11). The sections below already match, so nothing below needs a look. The day 40 retrieval row's "After the hook" against the parent's "in its warm-up" is SOFT wording. Verdict: pass after fixes.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/math-grade-1/s03.md:20 | FIRM | minutes | 1,525 instructional and sixty observation minutes; parent now 1,522 and 63 (18 + 18 + 15 + 12). | Fixed (below). |
| docs/courses/math-grade-1/s03.md:55 | FIRM | minutes | M1 fifteen minutes each day, one minute a child; parent and days now 18 minutes, about 70 seconds. | Fixed. |
| docs/courses/math-grade-1/s03.md:63 | FIRM | minutes | M3 fifteen minutes on each of days 66 and 67; parent now 15, 12 and three in day 68. | Fixed. |
| docs/courses/math-grade-1/s03.md:186, 200, 266, 267, 280, 281, 289 | FIRM | minutes | Day rows repeat the old M1/M3 budgets and rosters. | Fixed. |
| docs/courses/math-grade-1/s03.md:40 | SOFT | parent wording | Day 40 retrieval row says "After the hook"; parent now puts retrieval in the warm-up. | Replace "After the hook," with "In the warm-up," at the next edit. |

Counts: 0 FIRM, 1 SOFT (9 FIRM found and fixed).
Fixed and re-checked: docs/courses/math-grade-1/s03.md (backup of the old file at _scratch/burn-reads-2026-12-19/fx-m2-bak/s03.md.before); unitplan.py check math-grade-1: 0 FAIL.
- line 20: "1,525 of 1,525 instructional minutes ... sixty observation minutes" -> "1,522 of 1,522 instructional minutes ... sixty-three observation minutes"
- line 55: "M1: days 53 and 54, fifteen minutes each for fifteen children, about one minute each." -> "M1: days 53 and 54, eighteen minutes each for fifteen children, about 70 seconds each."
- line 63: "M3: days 66 and 67, fifteen minutes each for fifteen children, use" -> "M3: fifteen minutes on day 66 for roster 1 to 15, twelve on day 67 for roster 16 to 27 and day 68's first three minutes for roster 28 to 30, one minute each; use"
- line 186: "Private M1 for roster 1 to 15, one minute each, roughly 30 seconds for six facts, 15 for a method sample and 15 to record and switch." -> "Private M1 for roster 1 to 15 in eighteen minutes, about 70 seconds each: roughly 30 seconds for six facts, 10 for a method sample and 30 while the child marks the panel and the teacher records."
- line 200: "Private M3 for roster 16 to 30 in fifteen minutes." -> "Private M3 for roster 16 to 27 in twelve minutes; roster 28 to 30 in day 68's first three minutes."
- line 266: "24 for familiar teen and fact routines, and 15 to observe" -> "21 for familiar teen and fact routines, and 18 to observe"
- line 267: "equations for 12; observe the other half one child at a time for 15" -> "equations for 9; observe the other half one child at a time for 18"
- line 280: "15 for the remaining mental observations ... and 8 for invented story exchanges" -> "12 for mental observations of roster 16 to 27 ... and 11 for invented story exchanges"
- line 281: "Follow field 5's sixty-minute allocation. Reuse" -> "Follow field 5's sixty-minute allocation; hear M3 for roster 28 to 30 in the first three minutes. Reuse"
- line 289: "once on days 66 to 67." -> "once on days 66 to 68."
For the layer above: none

<!-- read-kind delta -->
<!-- read-hashes {"unit:math-grade-1:3": {"docs/courses/math-grade-1/s03.md": "8e98e8cec1e379bb"}} -->
