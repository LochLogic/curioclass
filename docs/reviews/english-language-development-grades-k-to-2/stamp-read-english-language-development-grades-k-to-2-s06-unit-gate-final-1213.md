STATUS: PASS
RIPPLE: none

Line read: delta unit:english-language-development-grades-k-to-2:6

## Findings
| Where (file:line) | FIRM or SOFT | What is wrong | The fix (made, or proposed) |
|---|---|---|---|
| docs/courses/english-language-development-grades-k-to-2/s06.md:51-52 | SOFT | The Day cell of items 3 and 4 now reads "158" only, while the day-157 group also takes them (on the day-158 card). The field 5 prose (line 44: "about ten on day 157 ... Days 157 and 158 use the day 158 card"), the timing paragraph (line 72) and goal-map row 157 (line 96) all still say this, so a teacher is not misled. The change also matches days.csv: ~WIDA.ELD-SI.K-3.Argue is on 158 and 159 only, not on 157. | None needed. If wanted, add "(given first to the day-157 group)" to the item 3 cell. |

## Fixed and re-checked
None. No FIRM found.

## For the layer above
None.

## For the layers below
None. Days 157 and 158 should go on showing that the day-157 visits use the day-158 card for items 3 and 4.

## Late leans
None of the flagged late leans fall in the changed lines. Unit 6 has no flagged lean.

## Checked / not checked
- Checked: the diff (only the Day cell of items 3 and 4 changed, from "157 and 158" to "158"; the codes, part wording, prompts, cards and requirements are unchanged, so no key changed). Days.csv rows 155 to 160 (codes, goal, notes, assess "end" on 158 and 159). The field 5 prose, the item and look-for tables, the timing paragraph and goal-map row 157 against the change. Minutes are unchanged and still add up: 157 is 3+20+5+2=30, 158 is 3+5+20+2=30, 159 is 3+20+5+2=30. Visit: 15s+45s+15s+45s=2 min, ten visits take 20 min. Parent diff is empty.
- `python -X utf8 scripts/unitplan.py check english-language-development-grades-k-to-2`: `PASS docs/courses/english-language-development-grades-k-to-2/s06.md`.
- Not checked: the parts of the file the diff did not touch (read and passed before).

<!-- read-kind delta -->

<!-- read-hashes {"unit:english-language-development-grades-k-to-2:6": {"docs/courses/english-language-development-grades-k-to-2/s06.md": "8eeee80a14e48830"}} -->
