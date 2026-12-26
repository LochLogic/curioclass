STATUS: PASS
Line: delta unit:physical-education-grades-k-to-2:6
RIPPLE: none

The late stop, the incomplete set and the honest no-change report are now marked one way in the unit, section, record, items and day page. "Body clues" is taught on day 60 before any request uses it.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| none | | No finding. | |

Counts: 0 FIRM, 0 SOFT.

For the layer above: The minutes cell of days.csv row 66 says set-up 1 and warm-up 5; s06.md says 2 and 4. Both give 6 minutes, so nothing breaks.

For the lower layers: d065.md has no `assessment: observe` in its front matter, while days.csv row 65 says observe. Add the line.

Checked:
- Changed scope row 66: day list row, kind, goal, codes and note against days.csv. All the same, no change needed.
- Row 66 end items: s06-E1, E2a, E2b, E2c and E3b cover items 1 to 3. Day 66 minutes: 2+4+18+4+2 = 30, and each visit is 50+60+50+20 = 180 seconds.
- Row 65 (assessment is now observe): conduct is watched once that day in the plan.
- "Think of one of our body clues" does not name breath, warmth or heartbeat, so it gives no answer away.
- Second set of changes read in place: s06.md:42 now asks the same two face questions as u06-1.md:27, items s06-E2a and E2b and page d066. s06.md:43 now ties error D only to the second signal, as the register does.
- Last change, read in place by a second final reader: s06.md:42 now asks the first face question after the first move, the second after the second move, then the body question. That is the order in u06-1.md item 2, items s06-E2a, E2b and E2c and d066.md. The words are the same in all of them.
- The same reader checked the rest of this report against the current s06.md and days.csv rows 60 to 67. It still holds.

Fixed and re-checked: none

<!-- read-kind delta -->
<!-- read-hashes {"unit:physical-education-grades-k-to-2:6": {"docs/courses/physical-education-grades-k-to-2/s06.md": "586d66c4fb28c8e9"}} -->
