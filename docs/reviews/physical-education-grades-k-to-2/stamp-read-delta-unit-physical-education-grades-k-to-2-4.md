STATUS: PASS
Line: delta unit:physical-education-grades-k-to-2:4
RIPPLE: none

The requests for items 1, 2, 4 and 5 ask for the practiced form without naming the cue. Day 41 agrees with the scope.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| s04.md:47 | SOFT | The unit says "Trade turns at the goal." while the section, record, items.csv and page d040 say "Trade turns at this goal." Same task and key. | Old: "Trade turns at the goal." New: "Trade turns at this goal." |

Counts: 0 FIRM, 1 SOFT.

For the layer above: none.

For the lower layers: d040.md has no `assessment: observe` in its front matter, while days.csv row 40 says observe. Add the line.

Checked:
- Changed scope row 41: day list row, kind, goal, codes and note against days.csv. All the same, no change needed.
- Row 40 (assessment is now observe): the plan treats it as observed; only the page header lacks it.
- Day 41 minutes: 1+3+4+18+2+1+1 = 30, and six groups at 150 seconds plus 180 make the 18.
- Items 2, 4 and 5 against items.csv, the section plan and the record: same words, and no cue given away.
- Second set of changes read in place: s04.md:42 and s04.md:81 (none in a fair try).
- Item 1 (s04-E1), "Kick the still ball toward the goal the way we practiced.": same words in items.csv, s04.md, u04-1.md and u04-1/record.md; page d041 calls it by item id. It does not name the step beside or the swing through.

Fixed and re-checked: none

<!-- read-kind delta -->
<!-- read-hashes {"unit:physical-education-grades-k-to-2:4": {"docs/courses/physical-education-grades-k-to-2/s04.md": "93e10fc2c548ec99"}} -->
