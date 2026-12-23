STATUS: PASS
Line: delta unit:physical-education-grades-k-to-2:10
RIPPLE: none

The two conduct marks now sit on day 109, the feeling question sits on days 110 and 111, the toss request states the waist to chest window, and the clocks are rewritten. All of it runs in its minutes and agrees with the frame and days.csv.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| docs/courses/physical-education-grades-k-to-2/s10.md:57 | SOFT | The plan reuses item 5 (“How might your partner feel?”) and the day asks “How might this partner feel?”. The unit does not mention the one-word change. | Old: “Item 5, asked today of this group.” New: “Item 5, asked today of this group as “How might this partner feel?”” |

Counts: 0 FIRM, 1 SOFT.
For the layer above: none
For the lower layers: none in the unit files. One small gap in the plan data: the days.csv day 109 row does not list s10-E6 and s10-E7, which items.csv puts on day 109.
Checked:
- Day 109: 4 + 4 + 4 + 6 + 7 = 25 seconds, plus 7 = 32. Thirty turns = 16 minutes, changes 1 minute, one of 18 spare.
- Days 110 and 111: 30 + 60 + 5 x 45 = 315 seconds, 5:15 a group, 15:45 for three, 75 seconds spare of 17. Time outside the group: 17:00 less 5:15 = 11:45. Ten brisk plus five in warm-up = 15.
- The day list matches days.csv, with the conduct codes on day 109.
- One watched lane only, others on personal spots facing away. Field 8 safety text is not changed.
- The waist to chest wording states the scored window and does not give away the step or swing.

Fixed and re-checked: none, the reader edits nothing. unitplan.py and the gate were not run.

<!-- read-hashes {"unit:physical-education-grades-k-to-2:10": {"docs/courses/physical-education-grades-k-to-2/s10.md": "9572e4a852486fd7"}} -->
<!-- read-kind delta -->
