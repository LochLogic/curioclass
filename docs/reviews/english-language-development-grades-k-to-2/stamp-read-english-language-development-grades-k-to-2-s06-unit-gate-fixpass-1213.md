STATUS: PASS
RIPPLE: none

Line read: delta unit:english-language-development-grades-k-to-2:6 (fix pass: unitplan.py gate)

## Changes made
Gate error "assessment day 158: no item for ~WIDA.ELD-SI.K-3.Argue": in the field 5 item table, the Day cells of the item 3 (MA Inform Expressive) and item 4 (~SI Argue) rows went from "157 and 158" to "158". The check reads only a bare day number. Other units (for example s05) give the first check day alone in this cell. The field 5 prose still says about ten children are heard on day 157 with the day 158 card, which matches days.csv 157-159 and the frame's "How a check runs in 30 minutes". The day 159 rows are unchanged. Word count 1572, already under the cap.

## Checked (unitplan.py result; nothing required lost)
`python -X utf8 scripts/unitplan.py check english-language-development-grades-k-to-2`: s06.md PASS. s06 PASS. days.csv, item content, keys, codes and minutes are unchanged.

## Late leans

None of the flagged late leans fall in the changed lines.

<!-- read-kind delta -->

<!-- read-hashes {"unit:english-language-development-grades-k-to-2:6": {"docs/courses/english-language-development-grades-k-to-2/s06.md": "8eeee80a14e48830"}} -->
