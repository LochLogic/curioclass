STATUS: PASS
RIPPLE: yes: section 13.2 (u13-2.md) should carry the screened parallel T1 method and the weekly two-wave timing that s13 now points to.

Line read: delta unit:social-and-emotional-learning-grades-k-to-2:13

## Findings
| Where (file:line) | FIRM or SOFT | What is wrong | The fix (made, or proposed) |
|---|---|---|---|
| s13.md:63 | SOFT | "Verify ... from the retained strip" and "Leave unwitnessed steps blank" sit side by side, so a teacher may wonder whether a strip alone can count as evidence. The line works if read as "mark only what was watched, and use the strip to confirm it". | Proposed: "Mark only steps you watched; use the strip to confirm them." |
| s13.md:110 | SOFT | The weekly session runs "two waves of five trios" in 11 minutes. That is the same rate as before, but how the teacher watches five trios at once is left to section 13.2. | Proposed: have the section spell out what the teacher watches in each wave. |
| s13.md:106 | SOFT | The marks are now three-way (shown / shown with help / not yet seen). Day 136 reteaches the "most missed" step, but days.csv says the step most marked "not yet", and the line does not say whether "with help" counts as missed. | Proposed: add "count shown with help as not yet". |

Checked and found consistent: the day 129 hook (the library worker was dropped, so the hook no longer previews the P1 helper; the days.csv day 129 goal still has the crossing guard and the library card). The day 134 wording ("observing six of ten trios") still adds to 4+3+10+3 = 20 and matches the "first groups" in days.csv. Item 4's new setup (the friend is first in line and the game starts while the brush needs washing) supports its meets sample, "the friend may miss the first turn". Section 7 minutes: 7 on day 134 and 5 on day 135 fit the day budgets. Day 136 = 4+12+4 = 20. Weekly session three = 4+2+11+2+1 = 20.

## Fixed and re-checked
none (no FIRM found)

## For the layer above
none

## For the layers below
- u13-2.md: check that the section's T1 runs the parallel screened exchanges with a blank strip and loose symbols as s13.md:63 now says (line 110 of the section already mentions screened talk positions). Also check the weekly two waves of five trios.

## Checked / not checked
Checked: every hunk in the s13 diff, read in context (sections 2, 5 and 7), against the days.csv rows for days 129 and 134 to 136. The parent diff is empty. Not checked: unchanged lines, and the section and day files beyond a grep.

<!-- read-kind delta -->

<!-- read-hashes {"unit:social-and-emotional-learning-grades-k-to-2:13": {"docs/courses/social-and-emotional-learning-grades-k-to-2/s13.md": "cbb9b81f81388900"}} -->
