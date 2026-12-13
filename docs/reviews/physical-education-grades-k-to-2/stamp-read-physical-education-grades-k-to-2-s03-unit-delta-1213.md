STATUS: PASS
RIPPLE: yes (the day 26 section and day page need a look: the covered balloon is back, with the soft ball for latex concerns or a missing cover)

Line read: delta unit:physical-education-grades-k-to-2:3

## Findings
| Where (file:line) | FIRM or SOFT | What is wrong | The fix (made, or proposed) |
|---|---|---|---|
| docs/courses/physical-education-grades-k-to-2/s03.md:17, :100 | FIRM | The changed lines dropped the balloon from day 26 ("Keep balloons out of this activity"). The days.csv day 26 goal is "Show catching a scarf and a balloon with \"eyes on it, hands out, hug it\", then a ball bounced by the teacher." That goal is copied at s03.md:127. The scope's safety rule allows a cloth-covered balloon after a latex check. | Made. Lines 17 and 100 now use only a fully cloth-covered balloon, never a bare one, after the scarf. The balloon is stopped and removed if it breaks or the cover opens. The light latex-free soft ball replaces it for latex concerns or a missing cover. This matches the days.csv note word for word in substance. |
| docs/courses/physical-education-grades-k-to-2/s03.md:52 | SOFT | Each group now takes 3 min 15 s (three minutes plus a separate 15-second position watch). The days.csv check note says "two to three minutes a group". The minutes still add up: 3 x 195 + 150 + 225 = 960 s = focus 16. | Proposed: put the 15-second watch inside the three minutes by cutting the reason window from 45 s to 30 s. |
| docs/courses/physical-education-grades-k-to-2/s03.md:43 | SOFT | Item 3 accepts "a clear mime of receiving the scarf". That lets a child meet "say its job" with a gesture that sits close to pointing. | Proposed: when a child mimes, ask what the mime shows the hands are ready for. |
| docs/courses/physical-education-grades-k-to-2/s03.md:52 | SOFT | The paragraph is long and holds two time budgets. It is hard to scan. | Proposed: split the group visit and the leftover-time budget. |

## Fixed and re-checked
- Day 26 balloon (s03.md:17 and :100). Re-checked against the days.csv day 26 goal and note. All the note's safety controls are present: cloth cover only, never bare, the latex allergy check first, and a soft ball instead. Line 60 ("the selected light object") still reads correctly. Nothing else in the file names day 26 equipment. Minutes are not affected.
- The days 32 and 33 timings the change touched add up: 2+3+4+16+2+2+1 = 30. Each group is 30+30+75+15+45 = 195 s, three groups make 585 s, and 585+150+225 = 960 s.

## For the layer above
- If the fix job dropped the balloon on purpose for safety (I read cold and cannot tell), that is an owner call on days.csv. In that case the day 26 goal and the unit 3 notes should name "a light object (cloth-covered balloon or soft ball)", and the plan should not diverge on its own.

## For the layers below
- The day 26 page and section should match the restored line: covered balloon after the scarf, soft ball for latex concerns or a missing cover.
- The day 32 and 33 pages should match the new 15-second position watch, the simultaneous signed reasons, and the per-part recording of item 3.

## Checked / not checked
Checked: every changed hunk in context (lines 17, 43, 52, 100), the days.csv rows for days 24 to 34, the copied day table, and the day 32 and 33 minutes. Not checked: the scope-and-sequence and frame beyond the days.csv rows (the parent diff is empty), unchanged lines, and the day files.

<!-- read-kind delta -->

<!-- read-hashes {"unit:physical-education-grades-k-to-2:3": {"docs/courses/physical-education-grades-k-to-2/s03.md": "c4d9461a0391a5bc"}} -->
