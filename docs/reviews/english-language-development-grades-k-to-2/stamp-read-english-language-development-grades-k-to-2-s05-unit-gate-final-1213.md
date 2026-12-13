STATUS: PASS
RIPPLE: none

Line read: delta unit:english-language-development-grades-k-to-2:5

## Findings
| Where (file:line) | FIRM or SOFT | What is wrong | The fix (made, or proposed) |
|---|---|---|---|
| docs/courses/english-language-development-grades-k-to-2/s05.md:13 | SOFT | The cut drops field 2's line on days 132 to 134 (hear each child's description and vote once; collect the page begun on day 133). Nothing above is lost: field 5 (line 41), the items for days 133 and 134, field 7 (line 106) and the day list still carry it, matching days.csv days 132 to 134. | None needed. |
| docs/courses/english-language-development-grades-k-to-2/s05.md:106 | SOFT | The per-visit breakdown (20 + 40 + 20 + 40 seconds) was cut from field 7. It is still stated in field 5, line 41, and the two lines agree (2 minutes; ten × 2 = 20). | None needed. |
| docs/courses/english-language-development-grades-k-to-2/s05.md:16-17 | SOFT | Levels 3 and 4 now read "put the frames away for the independent task", and levels 5 and 6 drop "starting with the next practice of each". The meaning is kept: day 130 is still the last framed day for 3 and 4, as days.csv day 130 has it, and "after day 118/125" still marks when the frames come off. Only some precision in the wording is lost. | None needed. |
| docs/courses/english-language-development-grades-k-to-2/s05.md:124,126 | SOFT | Cut: "The frame describes the path used here...", "from these directions" and (at line 106) "Keep materials at the teacher's side". These are cuts only. No claim, source or requirement from above is lost, and "Course logic model (C16), source to check" stays. | None needed. |

## Fixed and re-checked
none (no FIRM found). Re-added the day minutes the cuts touch: day 132 3+20+5+2 = 30; day 133 5+3+20+2 = 30; day 134 3+20+5+2 = 30. Day 135 is 3 + 4×6 + 3 = 30 (unchanged). The visit length is still stated (up to about two minutes; breakdown on line 41 = 120 s). No ids, keys, codes or day-list rows changed. `python -X utf8 scripts/unitplan.py check english-language-development-grades-k-to-2`: "PASS docs/courses/english-language-development-grades-k-to-2/s05.md" (u05-1.md also PASS).

## For the layer above
none

## For the layers below
none

## Late leans
None of the flagged late leans fall in the changed lines. The overlap note k-ss-inform on ssk-goods-services-money is in line 11 (day 122), which did not change.

## Checked / not checked
Checked: all four hunks of the node's diff, in context (field 2 including the entry-point list, fields 5 and 7, field 10 and the day list rows 130 to 135), against days.csv days 130 to 135 (copied in the day list). Checked the owner's talk-task rule: ten heard on day 132, ten on day 133 and the last ten on day 134. The talk task does not tell about item 1's text, so those ten take items 1 and 2 with the class (line 41). The parent diff is empty. Not checked: the unchanged lines beyond the hunks, and the item keys (not changed).

<!-- read-kind delta -->

<!-- read-hashes {"unit:english-language-development-grades-k-to-2:5": {"docs/courses/english-language-development-grades-k-to-2/s05.md": "d71e5193c73b28ec"}} -->
