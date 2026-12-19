STATUS: PASS
Line: delta unit:physical-education-grades-k-to-2:11
RIPPLE: none

The diff switches the day 121 marks and the day 122 grouping to shown, shown with help, not yet seen. It compresses the day 120 and 121 timing prose and adds a 20-minute variant for when all three practice days fold (practice 9, closure 6, three waves of five pairs, a straight-pass kindness watch by gesture). It also rewords the day 115 and 117 exit shapes and marks the handoffs "(planned only)". Every schedule adds up, and the scale matches DEFAULTS.md, frame.md and days.csv row 121. No FIRM.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| s11.md:84 | SOFT | In the folded 20-minute closure, one adult scans five pairs at once for 20 seconds a task. That is workable for movement, but tight. | none |
| s11.md:78,84 | SOFT | "Straight passes" is unclear next to day 118's bounce pass (the exit counts a direct toss as a miss). | Say "bounce passes". |
| s11.md:78,82,84 | SOFT | The prose is terse and list-like ("Start 2, warm-up 3 ..."), and "On 121" drops the word "day". | Optional wording. |
| s11.md:84 | SOFT | The kindness watch over three pairs at once relies on gestures. That is allowed (a thumbs-up counts, line 45), but a spoken kind word could not be heard from three pairs at once. | Optional: "by gesture". |

Counts: 0 FIRM, 4 SOFT.
For the layer above: none
For the lower layers: none
Checked:
- Day 120: 2+3+12+2+10+1 = 30. Closure: 15 pairs x 40 s = 10 min. The 64-session folds are 3 x 3 = 9 of the 12 practice minutes.
- Day 121: 2+4+18+6 = 30. Group: 5 x 30 + 30 = 180 s, x 6 = 18.
- 20-minute day 120: 1+2+7+2+8 = 20. Closure: 15 pairs x 4 x 8 s = 480 s. With all three folds: 1+2+9+2+6 = 20. Folded practice: 3 x 3 = 9, and the 118 watch is 5 x 36 s = 3 min. Closure: 3 waves x 2 min = 6.
- 20-minute day 121: 1+2+2+12+2+1 = 20. Watch: 2 x 30 + 50 + 10 = 120 s, x 6 = 12. Day 122: 2+2+10+2+4 = 20. Full day 122: 2+3+18+3+4 = 30.
- The scale matches DEFAULTS.md, frame.md line 68 and days.csv row 121. The day 115 and 117 exits still test a calm step (S4.2.9, days.csv rows 115 and 117).
Fixed and re-checked: none. unitplan.py check: PASS docs/courses/physical-education-grades-k-to-2/s11.md

<!-- read-hashes {"unit:physical-education-grades-k-to-2:11": {"docs/courses/physical-education-grades-k-to-2/s11.md": "d1248b669ed75b6a"}} -->
<!-- read-kind delta -->
