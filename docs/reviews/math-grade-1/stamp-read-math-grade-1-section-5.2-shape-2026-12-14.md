STATUS: PASS
Line: section math-grade-1 5.2

Read cold in full: the section plan docs/courses/math-grade-1/u05-2.md and its eleven pieces (opener, frame-stages, completed-trades, sort-cards, exchange-movement-cards, exit-100 to exit-103, key-exits, key-practice), against s05.md, the days.csv rows of days 100 to 103 (all columns), the items, wrongs, parts, materials and errors rows they use, DEFAULTS.md, UNIT-PLAN.md, LESSON-DAY.md (with "The day shape") and the math lens; the 5.1 pieces day 103 leans on (no-exchange-cards, whole-tens-card, partner-record) where used. Days, kinds, goals, codes, minutes, exits, keys and wrong answers copy the data faithfully; every SVG count was checked (completed trades 34 and 43, sort and exchange cards, exit pictures 37 + 6, 39 + 9 with 9 + 8 + 1 singles and an arrow, 45 with four and five added, 72 + 9). As found, the plan had two FIRMs: a repair length that contradicted itself and LESSON-DAY, and a case list that excluded day 103 items the data owns. Both fixed; the section passes.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/math-grade-1/u05-2.md:43 | FIRM | timing | "Each Warm-up or small group is 10 minutes" contradicts the field 4 table ("Next day's Warm-up or small group, 5 minutes"), LESSON-DAY's day shape (one Warm-up repair, 5 minutes at most) and every day page (repair 3 + retry 2 = 5 minutes). | Now: "A Warm-up repair is 5 minutes at most with its retry; a small group is 10 minutes, five for the move and five for the retry; ..." (done) |
| docs/courses/math-grade-1/u05-2.md:22, :10, :104 | FIRM | other | The case list says practice cases are "only" eleven sums and line 104 says "of the taught one-digit kind", but items.csv owns s05-P103-c2, c3 and c4 (24 + 3, 24 + 30, 32 + 15, the 5.1 No-exchange cards) on day 103, and day 103's supplies list those cards. Line 10 also said two two-digit addends wait for 5.3, though 5.1 (day 97) already did them without a new ten. | Line 22 adds "with the section 5.1 No-exchange cards (24 + 3, 24 + 30, 32 + 15) for day 103 early finishers"; line 104 adds "A child who finishes takes the section 5.1 No-exchange cards."; line 10 now reads "Two two-digit addends with a new ten wait for section 5.3." (done) |
| docs/courses/math-grade-1/u05-2.md:103 | SOFT | other | "Printed cards, one at a time: No-exchange 83 + 6" but the item (s05-P103-c9) and the day write 83 + 6 on the board in a card's frame. | "Cards, one at a time: No-exchange 83 + 6 = 89 (written on the board), ..." |
| courses/math-grade-1/u05-2/key-practice.md | SOFT | key | Keys only a few practice items (P100-frame, P101-trade, P102 below/at/above, plus the 5.1 card keys); the other practice keys live only in each day's "Check:" lines. | Add the remaining 5.2 practice rows, or say at the top that each day's Check lines key the rest. |

Counts: 2 FIRM, 2 SOFT.
Items whose printed task or key changed: none
Data fixes for the lead:
- days.csv day 103 `supplies`: add "Unit 5 marked ten-sticks and large singles (adult-precut paper strips and squares or drawn strips and dots)" (Partners checks a card with a pair's half tray; Together's repair rebuilds with pieces); `safety`: use the day 100 to 102 text ("Keep loose pieces on trays and out of mouths. An adult precuts paper strips and counts pieces back in. Draw the units if movable pieces are unsuitable.").
- items.csv s05-P103-c9 (83 + 6) and s05-P103-c10 (32 + 6): `part` make-ten -> add-ones, `skill` m1-add-within-100 -> m1-add-no-new-ten (neither makes a new ten; compare s05-P102-s4).
For the layer above:
- s05.md U3 day 101 exit reads "69 + 4 ... 83 is B"; items.csv s05-X101 is 39 + 9 (48; A 38, B 58). Change U3 row 101 to the item's text.
- s05.md field 6 row A: "Day 100: contrast 35 + 8 = 33 with 43"; errors.csv row A and the section use 26 + 8 (24 beside 34). Align one to the other.
- s05.md U6 intro ("five minutes mixed retrieval, forty-five middle minutes ... five synthesis and five exit") and its per-day middle-minute splits predate the 2026-12-14 day shape; days.csv check_min (for example day 100: 10, 10, 8, 19, 8, 5) is what the days follow. Re-time U6.
For the layers below: the day faults are in days-5.2.md (seven FIRMs, all fixed).
Checked / not checked:
- Checked: every plan field against s05.md and data; every piece's text and SVG counts; exits and keys against items and wrongs; materials rows; error letters and repairs; the case list and reserve (47 + 6 and 43 + 8 appear nowhere).
- Not checked: other sections' pieces beyond those day 103 uses; the blind key solve (keyread's job).
The read found 2 FIRM. Fixed and re-checked:
1. u05-2.md:43, the repair length now matches the table, LESSON-DAY and the days.
2. u05-2.md:10, :22, :104, the case list and limits now include the day 103 early-finisher cards the data owns.
daycheck.py after fixes: clean

<!-- read-hashes {"section:math-grade-1:5.2": {"courses/math-grade-1/u05-2/completed-trades.md": "f8aa33728e1301d2", "courses/math-grade-1/u05-2/exchange-movement-cards.md": "2b56b3892ac7b2ea", "courses/math-grade-1/u05-2/exit-100.md": "f209f214676a8854", "courses/math-grade-1/u05-2/exit-101.md": "d244df5af4d6cb72", "courses/math-grade-1/u05-2/exit-102.md": "47a3a03a524f1e7b", "courses/math-grade-1/u05-2/exit-103.md": "361234be7f7a9b99", "courses/math-grade-1/u05-2/frame-stages.md": "4ff7407bccc5a34a", "courses/math-grade-1/u05-2/key-exits.md": "6115abd46e6612cb", "courses/math-grade-1/u05-2/key-practice.md": "1e34fffac51a80c8", "courses/math-grade-1/u05-2/opener.md": "1fa64c5a682fbaf0", "courses/math-grade-1/u05-2/sort-cards.md": "1d7e80aeda242d46", "docs/courses/math-grade-1/u05-2.md": "e5d8e7003b5826e3"}} -->
