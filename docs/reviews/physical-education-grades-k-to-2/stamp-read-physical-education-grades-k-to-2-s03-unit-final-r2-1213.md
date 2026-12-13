STATUS: PASS
RIPPLE: none

Line read: delta unit:physical-education-grades-k-to-2:3 (final re-check of the fix)

## Findings
| Where | FIRM or SOFT | What | Fix proposed |
|---|---|---|---|
| s03.md, "Days 32 and 33, 30 minutes each" | SOFT | The group-scan window for signed or acted ready-hands reasons drops from 45 to 30 seconds for five children (about 6 seconds a child). It is tight, but misses go to the 270-second private-answer pool (six 45-second answers) and to closure (two more), so nobody goes unseen. | None needed. Watch it at the first run. |

## Checked
- Day minutes: 2 + 3 + 4 + 16 + 2 + 2 + 1 = 30. Focus is 16 minutes, 960 seconds.
- Per group: roll 30 + collect 30 + three tosses each 75 + ready-hands watch 15 + reasons 30 = 180 seconds, which is the stated "three minutes per group, including a separate 15-second position watch". Three groups take 540 seconds, matching the text. 540 + 150 + 270 = 960. That adds up.
- The fault fixed: the old text gave 195 seconds a group ("three minutes ... plus a separate 15-second" watch, with a 45-second reason window). That broke days.csv days 32 and 33, which say "two to three minutes a group". It is now exactly three minutes, so the fault is resolved. The old 585 + 150 + 225 also summed to 960, so the fix moved time to the end pool instead of losing it.
- The fix leaves the item 3 look-fors (open hands in front plus the reason), item 1 and 2 tasks, the day 31 carried tasks and the days.csv goals unchanged. The check tests no less than before. The 15-second watch still covers all five children's hand position.
- Equipment counts (5 balls for rolls, 15 for feeds) and the safety stops (stop all sends, collect on signal, loose-ball stop) are untouched.

<!-- read-kind delta -->

<!-- read-hashes {"unit:physical-education-grades-k-to-2:3": {"docs/courses/physical-education-grades-k-to-2/s03.md": "cc9d3f4896956647"}} -->
