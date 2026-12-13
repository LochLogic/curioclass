STATUS: PASS
RIPPLE: none

Line read: delta unit:english-language-development-grades-k-to-2:8 (final re-check of the fix)

## Findings
| Where | FIRM or SOFT | What | Fix proposed |
|---|---|---|---|

## Checked
- The fault is resolved. Day 203 now reads 2 + 4 + 1 + 20 + 3 = 30. It used to read 2 + 4 + 1 + 20 + 2 = 29, which fell short of the 30-minute day.
- The other blocks still hold. Each visit is 10+50+10+25+25 s = 2 min, and ten visits take 20 min. Day 204 is 7+1+20+2=30 and day 205 is 3+20+5+2=30. The 20-minute-session paragraph is unchanged and adds up on every day.
- The day 203 schedule still matches the days.csv row for 203 and the frame: about ten children take the heard part in a small group (the fable read twice, then items 1 and 2, about four minutes) and are then heard while the others rehearse in pairs with the picture bank. It also matches section 5's opening paragraph, the 203 item rows and the 203 goal-map row.
- No Day or code cell changed. The check does not test less, because only the closing minutes changed.

## Late leans

None of the flagged late leans fall in the changed lines.

<!-- read-kind delta -->

<!-- read-hashes {"unit:english-language-development-grades-k-to-2:8": {"docs/courses/english-language-development-grades-k-to-2/s08.md": "b38b2eb5ff78792f"}} -->
