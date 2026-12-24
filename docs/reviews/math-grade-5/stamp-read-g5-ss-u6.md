STATUS: PASS

Node read: ss:math-grade-5 (small-change read; news is the unit 6 rows, days 79 to 90, of data/plans/math-grade-5/days.csv).

## What I checked

- **What changed.** In the scope columns, the only unit 6 change is `retrieves`, on days 79 to 88 and 90. Day 89 is unchanged. The written-day columns (opens, by_hand, exit, check_min, shows, holds) were read as well, against s06.md and the day pages.
- **Standard, goal, kind.** All 12 rows match the s06.md day list and section 5. Kinds are 7 understanding, 2 fluency, 1 application, 1 check, 1 respond, as s06.md says. The unit still has 12 days, 79 to 90, as the scope says.
- **Title.** days.csv has no title column. I read each page title against its goal, and none conflicts.
- **Minutes.** Every page adds to 60 and matches its row. Days 79, 83, 85 and 87: 10 + 20 + 16 + 6 + 8. Days 80, 81, 82, 84 and 86: 10 + 20 + 15 + 6 + 9. Day 88: 10 + 20 + 21 + 9. Day 89: 11 + 45 + 4. Day 90: 5 + 8 + 12 + 19 + 6 + 10.
- **Exit or check.** Half slip on days 79 to 88, a page on day 90, none on day 89. Every id in `shows` exists in items.csv, on the right day and with a code of that day. I worked the answers for X79 to X90d, E1a to E4e and the first warm-up item of each day again; all are right.
- **Retrieves.** Each changed cell matches the skill of the page's warm-up item (s06-P79 to s06-P90), apart from finding 1.
- **Exit taught.** 79: Teach strips and chart. 80: Teach count in strips, reading rule. 81: Teach say each part, Together fix one part. 82: Teach trade the cards, two places. 83: Teach line up the units, zeros at the end. 84: Teach zoom in, Together twenty steps. 85: Teach tenths, Together two coins. 86: Teach halfway, Together 5.972. 87: Teach one under the other, room between. 88: Teach nearer and different, small group name to digits, day 80 names. 90: the repair boxes and new problems 1 to 4, after the unit.
- **Answers in view.** In the lesson steps I read, no exit or check answer is printed or said. I did not open the separate slip, board and key files.

## Findings

FIRM: none.

1. SOFT. days.csv day 79, `retrieves`: the first warm-up task is multiplication (s06-P79-1, look back to day 62), but the cell names only the two grade 4 rows. Days 82, 85 and 88 name m5-multiply-algorithm for the same kind of task. Fix: `m5-multiply-algorithm; m4-place-value-ten-times; m4-decimal-notation`.
2. SOFT. days.csv day 90 retrieves m4-fraction-add-sub, while the scope's earlier-learning table gives day 119 under "first placement". The day 119 retrieval still stands, and day 90 is an extra like-denominator warm-up (as day 41 is for m4-mixed-numbers), so nothing taught is contradicted. Fix, if wanted: in that table row write "Short warm-up on day 90; retrieval on day 119".
3. SOFT. days.csv day 88, `assess` is blank, though the day saves scored evidence (E1a to E1h). Days 39, 51, 75 and 76 say `observe`; days 11 and 12 are blank like day 88. Fix, if wanted: `observe`.

## For the lower layers

- days.csv day 89, `shows`: "Read, write, compare and round thousandths" lists only E3 and E4 items, and none of them rounds. The rounding evidence is Sheet 1, improved on day 89. Add s06-E1a to s06-E1h to that part.

## Not covered

The diff also holds changes in units 1 to 5. I looked only at their non-retrieval changes: m5-volume-formulas added on days 11 and 12, day 38 now Understanding (s03.md agrees), `observe` on days 39, 51, 75 and 76. I did not check their retrieval cells against the day pages.

RIPPLE: none

<!-- read-hashes {"ss:math-grade-5": {"data/plans/math-grade-5/days.csv#-shows,tools,supplies,safety,opens,opens_min,holds,by_hand,exit,check_min,tool,mark,tool_use,tool_min,leans_on": "41d3b33a0c2e99e5", "docs/courses/math-grade-5/scope-and-sequence.md": "e40cf253ff6f273f"}} -->
<!-- read-kind delta -->

<!-- read-kind delta -->
<!-- read-hashes {"ss:math-grade-5": {"data/plans/math-grade-5/days.csv#-shows,tools,supplies,safety,opens,opens_min,holds,by_hand,exit,check_min,tool,mark,tool_use,tool_min,leans_on": "41d3b33a0c2e99e5", "docs/courses/math-grade-5/scope-and-sequence.md": "e40cf253ff6f273f"}} -->
