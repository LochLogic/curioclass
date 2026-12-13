STATUS: PASS
RIPPLE: none

Line read: delta unit:english-language-development-grades-k-to-2:8

## Findings
| Where (file:line) | FIRM or SOFT | What is wrong | The fix (made, or proposed) |
|---|---|---|---|
| docs/courses/english-language-development-grades-k-to-2/s08.md:14 | none | The only change is a word-cap cut: "On 202 they make a story alone." was removed from the "What helps a younger listener?" paragraph. Day 202 (days.csv: "Make alone: draw and write an own story with time words and a closing line.") is still covered in the file: line 24 ("On 202 children make a page alone without the filled map"), the entry-point table (lines 28-29, frames through 202 / turned over on 202), the practice table row 202 (line 129) and the day list (line 203). Nothing above requires the sentence. | none needed |

No minutes, ids, keys, codes or day-list rows changed. The day 203, 204, 205 timings and the 20-minute-session alternative (lines 100-106) are untouched and still add to 30 / 20.

## Fixed and re-checked
none (no FIRM found).

## For the layer above
None.

## For the layers below
None.

## Late leans
None of the flagged late leans fall in the changed lines.

## Checked / not checked
Checked: the node diff (one sentence removed) against days.csv rows 196-206 (goals, notes, withdrawal on 202) and the rest of s08.md for day 202 coverage. `python -X utf8 scripts/unitplan.py check english-language-development-grades-k-to-2`: "PASS docs/courses/english-language-development-grades-k-to-2/s08.md" (and u08-1.md PASS). Parent diff was empty, so scope-and-sequence and frame were not re-read. Not checked: unchanged lines of s08.md.

<!-- read-kind delta -->

<!-- read-hashes {"unit:english-language-development-grades-k-to-2:8": {"docs/courses/english-language-development-grades-k-to-2/s08.md": "86a78955c5c11df3"}} -->
