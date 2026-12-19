STATUS: PASS
Line: section math-grade-1 4.1

Read cold in full: the section plan docs/courses/math-grade-1/u04-1.md and its 18 pieces (opener, teen-retrieval, collection-record, repair-brushes, repair-stamps, whole-ten-cards, tens-move-cards, removal-cards, fact-cards, family, record, exit-69 to exit-73, key-exits, key-practice). I judged them against s04.md, the days.csv rows 69 to 73, the items.csv, wrongs.csv, materials.csv and handbacks.csv rows for the section, DEFAULTS.md, UNIT-PLAN.md, LESSON-DAY.md and the math lens. The plan agrees with the data on days, kinds, codes, roster, exit stems, keys and owned unit items (P decade, P differences, Fresh subtraction). Every block keeps the day shape in 60 minutes. Every piece's math is right: the exit 69 scatter has 70 squares, exit 70 has 9 towers of 10, exit 71 two panels of 60, and the strips, cards and keys all check. One FIRM: in the day 71 block, the plan's copy of the practice keys did not match items.csv. It is fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/math-grade-1/u04-1.md:104 | FIRM | content | Day 71 On your own lists the keys as "a ten more gives 30, 40, 50", but items.csv (s04-P71-1 to P71-5), tens-move-cards.md and d071 hold back card 5 (40 + 10 = 50), which keeps 40 with 50 for E72. The plan contradicts the data and the day. | Now reads "Keys: a ten more gives 30, 40; a ten less gives 10, 20, 30 (the 40 + 10 card is held back: 40 with 50 is kept for E72)." Fixed. |
| docs/courses/math-grade-1/u04-1.md:118 | SOFT | other | Day 72 puts the five marked strips "on the student page", but they are on the per-child Marked tens sheet (removal-cards.md), as in d072. | Now reads "on the Marked tens sheet". Fixed. |
| docs/courses/math-grade-1/u04-1.md:45 | SOFT | other | The E73 shape says day 73 uses "no strip", yet day 73 checks the deck on the day 72 Marked tens strips. Items say "no strip of 60". | Now reads "no ticket strip". Fixed. |
| courses/math-grade-1/u04-1/tens-move-cards.md:11-21 | SOFT | key | The Check column on the child's sheet shows the answer picture, folded back. This is the plan's designed self-check after an answer (field 6, day 71), not an exit. | None needed. Keep the fold-back. |
| courses/math-grade-1/u04-1/opener.md:18 | SOFT | other | The opener says an adult counts pieces back in "during the last partner turn". The days count them in during the last minutes of On your own. | Optional: change the opener to "at the end of On your own". |

Counts: 1 FIRM, 4 SOFT.
Items whose printed task or key changed: none
Data fixes for the lead:
- materials.csv: the `per` value for "Whole tens match", "Whole ten moves", "Marked tens" and "Counted paper-square bags" should change from pair to student. The re-timed days give one to each child for solo On your own (30 bags, ten each of 32, 44 and 54).
- items.csv: s04-T73-1 to T73-4 have n 14 to 17, which collides with s04-P73-10 (14) and P73-11 (15). Renumber the T73 rows to n 16 to 19, or follow the lead's scheme.
- handbacks.csv: rows 67>69 and 69>70 through 73>74 say `where` own, with minutes 5 or 10. The plan's re-timed blocks hand each return back in the Warm-up (at most a 5-minute repair) and send the rest to the On your own small group. Set `where` to warm-up with minutes 5, or split the row.
For the layer above:
- s04.md, the U3 exit table: rows 70, 72 and 73 disagree with items.csv, which the section and the days follow. Row 70 offers the choices 9, 19 and 90, but s04-X70 prints no choices. Row 72 uses 70 − 20 and 30 − 30; the data uses 90 − 40 (s04-X72a) and 30 − 30. Row 73 adds 8 + 7 and 1.OA.C.6; s04-X73 is 60 − 40 only. Fix: copy the X69 to X73 stems and keys from items.csv into U3.
- s04.md, U6 lead-in and field 4, day 69: "Day 69's five-minute hook precedes retrieval" and "five minutes of mixed retrieval, forty-five middle minutes ... five synthesis" predate the LESSON-DAY day shape (2026-12-14). The re-timed plan runs the Warm-up first and the hook in Teach. Fix: restate U6 in the day-shape slots.
For the layers below: day 71's warm-up could not run as written (the drawings it points to were not kept from day 70). Fixed in d070 and d071; see days-4.1.md.
Checked / not checked:
- Checked: every plan field against s04.md and the data; all piece math (I counted the squares in the exit pictures); keys against wrongs.csv; rule 4 and the shape lines; safety and family note; daycheck.
- Not checked: whether a blind key read solves every item (that is the key read's job); unit 3 pieces beyond the letters used.
The read found 1 FIRM. Fixed and re-checked:
1. u04-1.md:104, the day 71 practice keys now match items.csv and d071.
daycheck.py after fixes: clean

<!-- read-hashes {"section:math-grade-1:4.1": {"courses/math-grade-1/u04-1/collection-record.md": "19f80fffd94afa98", "courses/math-grade-1/u04-1/exit-69.md": "150a502a357fa06f", "courses/math-grade-1/u04-1/exit-70.md": "49ef0499fe426766", "courses/math-grade-1/u04-1/exit-71.md": "c7915c2c6d1d56b1", "courses/math-grade-1/u04-1/exit-72.md": "66625b7e6678e7fc", "courses/math-grade-1/u04-1/exit-73.md": "e594d2749a429218", "courses/math-grade-1/u04-1/fact-cards.md": "bb183b5ada63fd15", "courses/math-grade-1/u04-1/family.md": "965694d1d5ac17e7", "courses/math-grade-1/u04-1/key-exits.md": "5f3b5251ca54b2a6", "courses/math-grade-1/u04-1/key-practice.md": "30943f264c95265b", "courses/math-grade-1/u04-1/opener.md": "8c30f6e107e058d8", "courses/math-grade-1/u04-1/record.md": "450b072bd6ad2534", "courses/math-grade-1/u04-1/removal-cards.md": "d8ff0a9ee1a9b867", "courses/math-grade-1/u04-1/repair-brushes.md": "aa39b6d06766f00b", "courses/math-grade-1/u04-1/repair-stamps.md": "1c1ef211fd49604e", "courses/math-grade-1/u04-1/teen-retrieval.md": "aa697b9d8423c6b1", "courses/math-grade-1/u04-1/tens-move-cards.md": "2a4dc28ba5f52690", "courses/math-grade-1/u04-1/whole-ten-cards.md": "de2fc385e45966f1", "docs/courses/math-grade-1/u04-1.md": "5bd61cf6c9f7bfa5"}} -->
