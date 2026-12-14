STATUS: PASS
Line: section math-grade-1 3.5

Read in full: the section plan docs/courses/math-grade-1/u03-5.md and its 16 pieces (opener, key-exits, exit-58 to exit-63, two-addition-records, pattern-row, tag-story-cards, deck-60, two-stage-removal, difference-records, count-up-record, s63-strip), against s03.md, the days.csv rows 58 to 63, items.csv, wrongs.csv and errors.csv rows for S63, E58 to E63 and every practice row of these days, DEFAULTS.md, LESSON-DAY.md and the math lens. As found, the plan's day blocks for days 58, 60 and 61 named practice cases that items.csv and the days had replaced (stale copies of data): 3 FIRM, all fixed in the plan. Item data, keys, exit pieces and the key copy agree word for word with items.csv and wrongs.csv; the math on every piece is right.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/math-grade-1/u03-5.md:72 | FIRM | content | Day 58 Together says "3 + 8 ... Keys: 11, 11"; items.csv s03-P58-1 and the day use 3 + 9, key 12. | Now "3 + 9, then 9 + 2 ... Keys: 12, 11". |
| docs/courses/math-grade-1/u03-5.md:99-101 | FIRM | content | Day 60 Teach "shown once with 8 + 3", Together "3 + 8 ... 11", On your own "8 + 3" and keys order: the deck (deck-60.md), s03-Make60-5 and -8 and the day use 5 + 5 + 1 and 3 + 9 (key 12). | Teach "5 + 5 + 1"; Together "3 + 9 ... Keys: 15, 15, 17, 12"; On your own "5 + 5 + 1, 2 + 7 + 8, 6 + 1 + 9, 7 + 4, 9 + 2, 9 + 5 (keys 11, 17, 16, 11, 11, 14)". |
| docs/courses/math-grade-1/u03-5.md:115 | FIRM | content | Day 61 On your own lists 13 − 4, 12 − 5; s03-P61-5 and -6, the day and two-stage-removal.md use 15 − 6, 15 − 8 (keys 9, 7 unchanged). | Now "14 − 9, 11 − 5, 15 − 6, 15 − 8 (keys 5, 6, 9, 7)". |
| courses/math-grade-1/u03-5/opener.md:15 | SOFT | other | "cross out the loose dots, open the strip, cross out the rest"; days 61 to 63 fold marks under on the personal strip and cross out only on paper pictures. | Say: on the strip fold marks under; on a drawn strip cross them out. |
| courses/math-grade-1/u03-5/s63-strip.md:12 | SOFT | key | Key says "total 15" but the strip has no total box; the last box is the total. Five empty boxes follow 12 (fine, not a giveaway). | Leave, or let the key read "15 in the last box filled". |
| docs/courses/math-grade-1/u03-5.md:37 | SOFT | other | S63 is coded "1.OA.C.6, 1.OA.C.5"; items.csv codes s03-S63 1.OA.C.5 only (the unit plan places it on both rows). | None needed; noted. |

Counts: 3 FIRM, 3 SOFT.
Items whose printed task or key changed: none
Data fixes for the lead: days.csv rows 58 to 63, note column, still say "Synthesis hears roster ... ; everyone else marks the Synthesis response card ... with the next Practice return" (old day shape); suggest "Partners hears roster N to M, six 45-second turns; everyone else marks the Synthesis response card, returned privately in the next Warm-up". Not blocking.
For the layer above: s03.md exit table (line 230) has day 62's exit as 14 - 8 (key 6); items.csv s03-X62 and the section use 14 − 7 (key 7). Align s03.md line 230 to 14 - 7 = 7 ("14 - 4 - 3 = 7 or 10 - 7 + 4 = 7; removing seven again after reaching ten gives three (G)"), or record that items.csv overruled it. Also s03.md line 227 puts the MP.8 prediction in E59; items.csv s03-X59 and the plan keep it in day 59 Together (SOFT).
For the layers below: the days did not use the Synthesis response card that the days.csv rows and section 3.1 field 6 (cited by this plan's field 6) prescribe, and day 64 hands back the day 63 card; fixed in days 58 to 63 (see days report).
Checked / not checked:
- Checked: days, kinds (4/1/1), goals, codes, exits and owned item S63 against s03.md and days.csv; every exit piece and key-exits copy against items.csv and wrongs.csv; error register against errors.csv; math on every piece; safety; reading load.
- Not checked: build output (lesson.py build), other sections' pieces beyond leans_on use; every check item not solved (blind key read follows).
The read found 3 FIRM. Fixed and re-checked:
1. u03-5.md day 58 Together: 3 + 8 to 3 + 9, keys 12, 11.
2. u03-5.md day 60 Teach, Together, On your own: cases and keys aligned to deck-60.md and items.csv.
3. u03-5.md day 61 On your own: 13 − 4, 12 − 5 to 15 − 6, 15 − 8.
daycheck.py after fixes: clean

<!-- read-hashes {"section:math-grade-1:3.5": {"courses/math-grade-1/u03-5/count-up-record.md": "8f9ffa9f2eebbd02", "courses/math-grade-1/u03-5/deck-60.md": "7995f9c6de48b0db", "courses/math-grade-1/u03-5/difference-records.md": "a5e36a43356f3f16", "courses/math-grade-1/u03-5/exit-58.md": "48ba410cd927bdc3", "courses/math-grade-1/u03-5/exit-59.md": "43531cb219fb7fbd", "courses/math-grade-1/u03-5/exit-60.md": "b4074608640698e2", "courses/math-grade-1/u03-5/exit-61.md": "25a647ccb1f63e22", "courses/math-grade-1/u03-5/exit-62.md": "d520fb3b37658104", "courses/math-grade-1/u03-5/exit-63.md": "a4aa01b0e85b7004", "courses/math-grade-1/u03-5/key-exits.md": "0c8040f05b336bd2", "courses/math-grade-1/u03-5/opener.md": "428b1a93ae3c79b4", "courses/math-grade-1/u03-5/pattern-row.md": "68984d9d026024b8", "courses/math-grade-1/u03-5/s63-strip.md": "06e29678110c52db", "courses/math-grade-1/u03-5/tag-story-cards.md": "3fc15e4e354f6c02", "courses/math-grade-1/u03-5/two-addition-records.md": "4dcc602b39594b18", "courses/math-grade-1/u03-5/two-stage-removal.md": "91293486398ff59a", "docs/courses/math-grade-1/u03-5.md": "55a2a12200a79907"}} -->
