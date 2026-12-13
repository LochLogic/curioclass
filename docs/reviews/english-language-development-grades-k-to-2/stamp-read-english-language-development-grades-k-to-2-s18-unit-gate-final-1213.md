STATUS: PASS
RIPPLE: none

Line read: delta unit:english-language-development-grades-k-to-2:18

## Findings
| Where (file:line) | FIRM or SOFT | What is wrong | The fix (made, or proposed) |
|---|---|---|---|
| docs/courses/english-language-development-grades-k-to-2/s18.md:121 | SOFT | The 424 timing no longer says what the children not being heard do during the 20 talk-task minutes ("while classmates finish and check their papers" was cut). The day list row 424 (line 173) still copies days.csv word for word ("students not being heard finish and check their page against the self-check"), so the plan still carries it and nothing contradicts. | Proposed only: if the word cap allows, add back "while the others finish and check their pages". |
| s18.md:121 | SOFT | "Use two short prompts in the same turn and hear each child once" was cut. Line 54 (one visit per child, items 3 and 4 on the same card) and the 424 day-list row ("Each student is heard once") still carry it. | None needed. |
| s18.md:9 | SOFT | The cut sentences about 423 (picking a heard claim, writing a claim with a drawing) and 422 to 424 (defending a fresh claim) now live only in field 4-6 line 54 and the day list. That is enough, but field 2 no longer names the check. | None needed. |
| s18.md:123, 125 | SOFT | "Use the notes to group students" and "Use the group time to practice the child's missed form on another pair" were cut. Grouping from "not yet seen" cells by form and entry point stays, and it matches the 425 row in days.csv. | None needed. |

## Fixed and re-checked
None: no FIRM was found. I re-added the minutes the changed lines touch: 422 is 5 + 20 + 5 = 30, 423 is 2 + 6 + 20 + 2 = 30, 424 is 3 + 20 + 5 + 2 = 30 and 425 is 5 + 20 + 3 + 2 = 30. The visit length is still stated: up to about two minutes, which is 45 + 60 + 15 = 120 seconds, with about ten visits on each of 422, 423 and 424, as days.csv says. The parenthetical sums were cut but the parts are still stated. No minutes, ids, keys, codes or day-list rows changed. Line 131 ("On 404 to 425") still covers the assessment and respond days. `python -X utf8 scripts/unitplan.py check english-language-development-grades-k-to-2` gives `PASS .../s18.md` and `PASS .../u18-1.md`.

## For the layer above
None.

## For the layers below
None. The section (u18-1) is unaffected: the cuts change no day work, timing or item.

## Checked / not checked
Checked: every hunk of the diff in context (fields 2, 7 and 8), the days.csv rows 404 to 425 (goal, codes, assess, note), the day list rows 422 to 425, the assessment field (line 54 and the items table) for coverage of the cut lines, and unitplan.py check. Parent diff empty. Not checked: unchanged lines outside the hunks, frame.md and scope-and-sequence.md (unchanged, parent_diff empty), the item keys (unchanged).

## Late leans
None of the flagged late leans fall in the changed lines. The g2-ma-argue to m2-odd-even lean sits in unchanged line 13 ("Odd and even comes later in math"), which already handles it.

<!-- read-kind delta -->

<!-- read-hashes {"unit:english-language-development-grades-k-to-2:18": {"docs/courses/english-language-development-grades-k-to-2/s18.md": "f8bdcd0ba9b2fdfe"}} -->
