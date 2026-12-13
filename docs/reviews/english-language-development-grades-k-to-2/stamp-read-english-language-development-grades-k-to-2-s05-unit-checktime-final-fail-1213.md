STATUS: FAIL
RIPPLE: yes (day 132 now holds ten end-of-unit visits on items 3 and 4; days 133 and 134 day files need the ten-a-day, 2-minute visit schedule)

Line read: delta unit:english-language-development-grades-k-to-2:5

## Findings
| Where (file:line) | FIRM or SOFT | What is wrong | The fix (made, or proposed) |
|---|---|---|---|
| s05.md:47-48 (items 3 and 4) | FIRM | Changed Day cell "132 and 133" placed items 3 and 4 on day 132, a Fluency day whose days.csv codes do not carry item 4's ~WIDA.ELD-SI.K-3.Argue and which is not an assessment day; the items belong to the check days (days.csv 133 and 134, assess end). Every other unit keeps the talk-task item on the check day and states the day-before hearing in the text. | Made: Day cell back to "133" for both rows; the paragraph above (s05.md:41) already says about ten are heard on day 132 with the bike and boot scenes. |
| s05.md:106 | SOFT | The 2-minute visit (20+40+20+40) leaves no switch time, and the old 5 minutes for transitions and access is gone; ten back-to-back visits fill the 20-minute block exactly. Runnable because each part is "about" and the 20-second opening absorbs the seat change, but there is no slack for a slow child. | Proposed: 15 s opening plus 5 s to switch, or take a minute from day 133's page introduction. |
| s05.md:52, s05.md:108 | SOFT (owner call above) | Column heads "Shown / Not yet seen" and the record "shown", "shown with help", "not yet seen" (course DEFAULTS.md) vs frame.md and the days.csv day 133 note in this plan's day table: "seen" or "not yet". Mapping not written. | Proposed (above): name the mapping. |
| s05.md:41 | SOFT | The day 132 ten see the bike and boot scenes a day before the day 133 ten get the same scenes; nothing asks them to keep the scenes to themselves (day 134 uses fresh scenes). | Proposed: a "keep it secret" cue, or use the ball and net scenes on day 132. |

## Fixed and re-checked
- Items 3 and 4 Day cell: "132 and 133" changed to "133" (two rows). Re-checked: the item table now has day 133 rows for items 1 to 4 and day 134 rows for items 3 and 4, matching days.csv assess end on 133 and 134 and their codes; the day-132 hearing is still stated in s05.md:41 and the goal map day 132 row; no "132 and 133" left.
- Minutes re-added (unchanged by the fix): visit 20+40+20+40 = 120 s; ten visits 20 min. Day 132 3+20+5+2 = 30. Day 133 5+3+20+2 = 30. Day 134 3+20+5+2 = 30. Day table rows 132 to 135 match days.csv goal, codes and note word for word (script check). Keys unchanged: item 1 key C (lunches at school). The talk task does not tell about item 1's text, so the day 132 ten correctly take items 1 and 2 with the class on day 133 (frame.md).

## For the layer above
- The day-before rows in days.csv (e.g. 132) carry a talk-task note but not the talk task's codes (~WIDA.ELD-SI.K-3.Argue is missing on day 132); the scope may want to say whether the day-before row owns the talk-task evidence.
- frame.md / days.csv "seen" or "not yet" vs the course DEFAULTS.md three-mark scale.

## For the layers below
- Day 132 day file: 3 to set pairs, 20 for ten visits with the bike and boot scenes, 5 exit, 2 close.
- Days 133 and 134: ten visits each (day 133 bike and boot, day 134 ball and net); no separate transition minutes now.

## Checked / not checked
Checked: every hunk of the s05.md diff (entry points paragraph, section 5 opening, items 3 and 4 rows, sample table header, goal map day 132, Assessment time, Marking time, day table 132 to 134) against frame.md "How a check runs in 30 minutes", the scope-and-sequence parent diff and days.csv unit 5 rows 132 to 135. Not checked: unchanged lines; day files; items.csv (not my file).

## Late leans
None of the flagged late leans fall in the changed lines.


(Filed as FAIL on the text it read: the FIRM above was found there; the fixed text is filed next as a fix pass.)

<!-- read-kind delta -->

<!-- read-hashes {"unit:english-language-development-grades-k-to-2:5": {"docs/courses/english-language-development-grades-k-to-2/s05.md": "f205a271a14c995d"}} -->
