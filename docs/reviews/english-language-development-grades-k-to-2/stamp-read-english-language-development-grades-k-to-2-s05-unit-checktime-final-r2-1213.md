STATUS: PASS
RIPPLE: none

Line read: delta unit:english-language-development-grades-k-to-2:5 (final re-check of the fix)

## Findings
| Where | FIRM or SOFT | What | Fix proposed |
|---|---|---|---|
| s05.md section 5, item table, item 3 and 4 rows for 133 | SOFT | Now that the Day cell reads 133 alone, the table does not show that about ten children take these two items early on day 132. The paragraph above the table states it ("On day 132 hear about ten children with the bike and boot scenes"), and the days.csv row for 133 says "about ten were heard the day before", so nothing contradicts. A reader who looks only at the table could still miss the early start. | Optional: add "(about ten heard on 132)" in the item 3 cell, as s08 does with "about ten were heard on 203". |

## Checked
- The fault is resolved. The days.csv row for day 132 lists only WIDA.ELD-SS.K.Inform.Interpretive and WIDA.ELD-SS.K.Inform.Expressive. A "132 and 133" Day cell on the ~WIDA.ELD-SI.K-3.Argue row therefore claimed a code on day 132 that days.csv does not give it. With 133 alone, the code matches day 133's codes (SS Inform Interpretive; SS Inform Expressive; ~SI Argue), and the item 3 row is treated the same way.
- No contradiction with the day-before schedule. The frame ("How a check runs in 30 minutes") and the days.csv row for day 132 ("the unseen talk task of the next day's check") make the day-132 visits an early start of day 133's check. So the items belong to day 133, and the section 5 paragraph, the day-132 goal-map row and section 7 all still schedule the 132 visits with the bike and boot scenes.
- The talk task does not tell about item 1's text, so the day-132 ten correctly take items 1 and 2 with the class on 133. This matches the frame.
- Minutes are untouched and still add up: day 132 is 3+20+5+2=30, day 133 is 5+3+20+2=30, day 134 is 3+20+5+2=30. Each visit is 20+40+20+40 s = 2 min, and ten visits take 20 min.
- The check does not test less. Items 1 to 4 still cover each part of each code in the days.csv rows for 133 and 134, and the 134 rows are unchanged.

## Late leans

None of the flagged late leans fall in the changed lines.

<!-- read-kind delta -->

<!-- read-hashes {"unit:english-language-development-grades-k-to-2:5": {"docs/courses/english-language-development-grades-k-to-2/s05.md": "d72e3f09ebbe567d"}} -->
