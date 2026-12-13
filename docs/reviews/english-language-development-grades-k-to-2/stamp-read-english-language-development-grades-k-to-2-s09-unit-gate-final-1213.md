STATUS: PASS
RIPPLE: none

Line read: delta unit:english-language-development-grades-k-to-2:9

## Findings
| Where (file:line) | FIRM or SOFT | What is wrong | The fix (made, or proposed) |
|---|---|---|---|
| s09.md:3 | none | Header cut: course full name and "Fields follow UNIT-PLAN.md" removed. Days 207 to 226, school days, weeks, section 9.1 and day-kind counts unchanged; unitplan.py still passes. | none needed |
| s09.md:13 | none | Cut "On 224 everyone draws and writes a claim on new evidence. Each also gives a reason to a listener, once on 223, 224 or 225." The check is still fully specified in field 5 (lines 46-62: item 2 towel message for all children, item 3 tray reply heard once per child on 223, 224 or 225) and line 152. | none needed |
| s09.md:17 | none | Cut "Withdrawal: the text map is withdrawn on day 215 after the joint chart." Line 11 still says on 215 "Fold the text map away"; days.csv 215 note requires nothing more. | none needed |
| s09.md:21 | none | Cut "They stay available on 223 and at the check." "Offer pictures and individual words through 225" still keeps the bank on 223-225, matching days.csv 223 (picture word bank only) and 224 ("Picture supports and word bank kept"). | none needed |
| s09.md:152 | none | Visit breakdown (20 + 10 + 60 + 10) and the per-day sums were cut from this line. The visit length (up to about 1 minute 40 seconds) and each day's parts are still stated, and the visit breakdown still appears in field 5 line 54 (20 + 10 + 60 + 10 = 100 seconds). Re-added: 223 3+17+6+4 = 30; 224 1+9+2+17+1 = 30; 225 3+17+8+2 = 30. Ten visits x 100 s = 16.7 min, within 17. | none needed |
| s09.md:158 | SOFT | Cut "Fields 2 and 5 give the texts and data." A cross-reference only. | none |
| s09.md:174 | none | "For the lead" note reworded; same suggested break (207-215 / 216-226), still states all work is section 9.1. | none needed |

No minutes, ids, keys, codes or day-list rows changed.

## Fixed and re-checked
none (no FIRM found).

## For the layer above
None.

## For the layers below
None.

## Late leans
None of the flagged late leans fall in the changed lines.

## Checked / not checked
Checked: every hunk of the node diff in context, against days.csv rows 215 and 221-226 (goals, notes, withdrawal, check and respond days). Day minutes re-added. `python -X utf8 scripts/unitplan.py check english-language-development-grades-k-to-2`: "PASS docs/courses/english-language-development-grades-k-to-2/s09.md" (and u09-1.md PASS). Parent diff was empty, so scope-and-sequence and frame were not re-read. Not checked: unchanged lines of s09.md, item keys (unchanged).

<!-- read-kind delta -->

<!-- read-hashes {"unit:english-language-development-grades-k-to-2:9": {"docs/courses/english-language-development-grades-k-to-2/s09.md": "af029231a14049ed"}} -->
