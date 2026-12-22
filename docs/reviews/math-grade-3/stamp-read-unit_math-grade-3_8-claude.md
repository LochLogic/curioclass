STATUS: PASS
Line: delta unit:math-grade-3:8
RIPPLE: none

One line changed in docs/courses/math-grade-3/s08.md:138, the "Still to make" note. The cleanup swapped "Each exit uses one unseen question with at most two parts and measures its whole goal" for the newer course wording: one ask on an unseen case for one response, a labeled construction can show several features, and separate independent evidence saved as needed for the full goal. That wording matches s06.md:163 word for word. I checked it against the rest of s08.md, especially the goal map at lines 85 to 98. The rule is now stricter than before, so I also checked all 13 unit 8 exit items for days 134 to 146 in data/plans/math-grade-3/items.csv. Each is a single ask on a new case with one response. Day 146 (one labeled rectangle design showing perimeter and area) is the labeled-construction case the new sentence allows. Day 140 asks for one drawing that holds two polygons, which is still one response. The note sits on the teacher-facing plan page, so it is fit for that reader. It uses US spelling and has no em dashes or product names. I re-derived the exit keys I could check without the figures. Day 140: a 12 by 10 rectangle has perimeter 44, and cutting a 2 by 3 notch from a corner keeps it at 44. Day 145: 45 tiles as 15 by 3 has perimeter 36 and as 9 by 5 has 28, so the half-runs drop from 18 to 14. Day 144: 90 versus 88 square units, a net loss of 2. Day 146: 15 square units, with 3 by 5 giving perimeter 16 and 1 by 15 giving 32. All agree. The parent is unchanged. `python -X utf8 scripts/unitplan.py check math-grade-3` passes on every file, s08.md included. Verdict: the change is correct and fits both the layers above and below it.

| File:line | Severity | What | Fix |
|---|---|---|---|
| none | | No fault found | |

For the layer above: none.

Data fixes for the lead: none.

<!-- read-kind delta -->
<!-- read-hashes {"unit:math-grade-3:8": {"docs/courses/math-grade-3/s08.md": "cb3b2edd687a0658"}} -->
