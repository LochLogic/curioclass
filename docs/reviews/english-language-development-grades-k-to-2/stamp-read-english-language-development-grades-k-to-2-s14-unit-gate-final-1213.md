STATUS: PASS
RIPPLE: none

Line read: delta unit:english-language-development-grades-k-to-2:14

## Findings
| Where (file:line) | FIRM or SOFT | What is wrong | The fix (made, or proposed) |
|---|---|---|---|
| docs/courses/english-language-development-grades-k-to-2/s14.md:19 | none | The only change cuts "On 336, 337 or 338 each reports three facts and uses center language at one talk visit." Nothing a layer above requires is lost: field 5 (line 53, the 336/337/338 tables) and field 7 (line 135) still say that one teacher hears every child once, about ten a day on 336, 337 and 338, on items 3 (three facts) and 4 (center directions and help question). This matches the days.csv notes for 336 to 338 word for word in substance. | none needed |

No FIRM and no SOFT findings.

## Fixed and re-checked
None. No change was needed. Checked against the unchanged lines: the visit length is still stated (line 78: 5 + 40 + 40 + 10 + 10 = 105 s, ten visits 17 min 30 s inside an 18-minute block). Day minutes still add up to 30 (line 135): 336 3+18+6+3; 337 2+6+2+18+2; 338 2+18+8+2. Day 339 is 3+4x5+5+2 = 30. Teaching days are 5+10+10+5 = 30. No ids, keys, codes or day-list rows changed. `python -X utf8 scripts/unitplan.py check english-language-development-grades-k-to-2`: PASS s14.md, PASS u14-1.md.

## For the layer above
None.

## For the layers below
None.

## Late leans
None of the flagged late leans fall in the changed lines. Unit 14 leans on e2-main-topic-paragraphs, e2-sentences and e2-tell-and-record, which sit in field 3 and the day list, and those lines did not change.

## Checked / not checked
Checked: the node diff (parent_diff is empty), field 2 around the hunk, fields 5 and 7 for talk-visit coverage and minutes, the days.csv rows 336 to 338, and the unitplan.py check. Not checked: lines that did not change, beyond what the hunk touches.

<!-- read-kind delta -->

<!-- read-hashes {"unit:english-language-development-grades-k-to-2:14": {"docs/courses/english-language-development-grades-k-to-2/s14.md": "c25c41dd1cffce0f"}} -->
