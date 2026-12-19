STATUS: PASS
Line: delta unit:physical-education-grades-k-to-2:9
RIPPLE: none

The diff switches the marking line in field 7 to shown (unaided), shown with help (partial or prompted), not yet seen, and the D sample now reads "jump shown". The day 96 retrieval repair now says to stop and straighten the rope, watch a tiny two-foot jump on a soft spot, and reopen the still crossing only after a steady landing. That is safer and still on task. The scale matches DEFAULTS.md, frame.md and days.csv rows 99 and 100. No FIRM.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| s09.md:80 | SOFT | Each feature is marked, but the plan does not say how feature marks combine into one item mark. | Optional one clause. |
| s09.md:30 | SOFT | The repair is a jump retrieval on a day (96) whose new skill is a rope swing. It fits as retrieval but leans on unit 1's landing. | none |

Counts: 0 FIRM, 2 SOFT.
For the layer above: none
For the lower layers: none
Checked:
- Check-day timing is unchanged: 3+3+4+17+2+1 = 30. Three groups x (5 x 30 s + 30 s) = 9 min, plus 8 for movement = 17.
- The scale wording matches DEFAULTS.md, frame.md line 68 and days.csv rows 99 and 100.
- "Leave unavailable opportunities blank with a reason" agrees with line 49 (restricted observation left open).
Fixed and re-checked: none. unitplan.py check: PASS docs/courses/physical-education-grades-k-to-2/s09.md

<!-- read-hashes {"unit:physical-education-grades-k-to-2:9": {"docs/courses/physical-education-grades-k-to-2/s09.md": "2c7b0b5eac2bb3c4"}} -->
<!-- read-kind delta -->
