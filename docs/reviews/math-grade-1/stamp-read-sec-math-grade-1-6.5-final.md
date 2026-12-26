STATUS: PASS
Line: section math-grade-1 6.5

Read cold: the section plan docs/courses/math-grade-1/u06-5.md in full, all 31 pieces in courses/math-grade-1/u06-5/, and days 126 to 128 for how they use them. Judged against s06.md, the days.csv rows 126 to 128, items.csv, wrongs.csv, handbacks.csv, materials.csv, errors.csv, DEFAULTS.md and ENGINES.md, with u06-4.md for the S items and the L pieces for the hand-over. Drawings counted by script: exit 126 (11 tied tens of 10 cells, 3 singles; strip 4 units), puppy path 12 units, transfer strips 11 and 16, M rectangle 9, row 1 (8 pieces, one gap of one unit after the fourth), row 2 (10 pieces, two half overlaps), row 3 (7 singles, 1 double), inventories 112 (8 by 14), 107 (8 tens and 27), 120 (12 tens), leaves 6 and 2. All match their keys, at one unit size (32). Every answer and wrong answer agrees with items.csv and wrongs.csv. Plan part minutes sum to 60 on each day. Four FIRM faults found, all fixed. Verdict: PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/math-grade-1/u06-5.md, section 3, E127b | FIRM | key | The stem was not the one in items.csv, the slip and the key ("Draw bars: how long is it?"), and the plan key required 12 − 3 = □, which items.csv says is welcome, not required. | Stem and key now follow items.csv. Fixed. |
| docs/courses/math-grade-1/u06-5.md, day 126, length record | FIRM | timing | Block one was eight minutes for eight one-minute turns plus a first minute of reading aloud, and it disagreed with the day (nine and seven). | Now nine minutes and seven minutes, still 16. Fixed. |
| courses/math-grade-1/u06-5/story-record-10.md to story-record-15.md, teacher_note | FIRM | timing | Each sheet said "its three minutes"; six at three is 18 minutes in a 15 minute part. The unit plan, section plan and day say two and a half. | "two and a half minutes" on all six. Fixed. |
| courses/math-grade-1/u06-5/number-observation.md | FIRM | materials | One row for each cue and no place for a name, printed once for the teacher, yet it must hold 30 children's actual words and be handed back child by child on day 128. | Added a Child and Day line and "Print one sheet for each child"; the print and materials lines of days 126 and 127 now say so. Fixed. |
| docs/courses/math-grade-1/u06-5.md, section 8 | SOFT | other | Says the Warm-up holds within-ten facts with one place-value or story idea; the Warm-ups of days 126 and 127 hold only the return and one repair. | Say "from day 129" or add one spoken fact. |
| docs/courses/math-grade-1/u06-5.md, section 11 | SOFT | other | "Repairs happen in unit 7's Centers, not here", but the Warm-ups of days 126 and 127 repair E125 and E126. | "Repairs of E127 and F happen in unit 7's Centers." |
| docs/courses/math-grade-1/u06-5.md, day 126, block two | SOFT | other | "The rest write the familiar cards": children 1 to 16, 17 to 24 and 25 to 30 are already everyone. | "Children who finish early write the familiar cards." |
| docs/courses/math-grade-1/u06-5.md, days 126 and 127 | SOFT | engine | Teach and Together run 4 and 3 minutes; dayshape.py asks 15 to 21. The minutes come from days.csv and hold the unit's evidence, but the plan gives no reason. | Add one line saying these are evidence days. |
| courses/math-grade-1/u06-5/numeral-card-1.md to numeral-card-3.md | SOFT | other | The title line is an empty heading. | Remove the empty heading mark if the build allows. |

Counts: 4 FIRM, 5 SOFT.
Items whose printed task or key changed: none (the plan's copy of E127b now matches items.csv).

## For the lower layers

See the days report for days 126 to 128.

For the layers above, none blocking:
- s06.md section 5, S10 and S11 still print the old numbers (14 and 9; 8 and 13). items.csv, u06-4.md and the slips use 16 and 10 (6) and 7 and 11 (4), changed on purpose on 2026-12-14.
- days.csv 126 note: gives the two length groups eight minutes each and puts a group of six first; the plan and day run children 17 to 24 first (nine minutes with the reading), then 25 to 30 (seven).
- days.csv 127 note: "Use the difference row of two, three and four units on the second slip" describes an older slip; exit 127 panel 2 is now a blank bar space.
- items.csv s06-P128-cover: the stem never says the other cards are triangles. Suggest "A tray holds 12 cards. Eight are circles. The rest are triangles. How many are triangles?"
- items.csv s06-P128-ten: 10 more than 105 is coded 1.NBT.C.5, which is limited to two-digit numbers. Suggest 1.NBT.A.1 or a two-digit number.
- materials.csv, short number observation record: per "room" could become "student", since it is one sheet a child.

## Fixed and re-checked

1. u06-5.md E127b stem and key: re-read against items.csv, exit-127-2.md and key-exits.md; they agree.
2. u06-5.md day 126 blocks: 9 + 7 = 16, the same as day 126.
3. story-record-10.md to story-record-15.md: 6 times 2.5 = 15 minutes.
4. number-observation.md: name line and one sheet a child, matched in days 126 and 127.
5. dayshape.py lists 6.5 only for the short Teach and Together (SOFT above). lesson.py check: see the days report for one gate failure on day 127 that these fixes did not cause.

Not checked: rendered print pages; unit sections outside 6.5 beyond the hand-over pieces.

<!-- read-hashes {"section:math-grade-1:6.5": {"courses/math-grade-1/u06-5/animal-plant-practice.md": "adbf4da7dd2a2473", "courses/math-grade-1/u06-5/closing-practice.md": "0af2e63f419a8efd", "courses/math-grade-1/u06-5/exit-126.md": "15224d8df3175b9a", "courses/math-grade-1/u06-5/exit-127-1.md": "01a612332aa64392", "courses/math-grade-1/u06-5/exit-127-2.md": "ba55c7c90a7fa261", "courses/math-grade-1/u06-5/inventory-1.md": "26f9cfbfe654ebf3", "courses/math-grade-1/u06-5/inventory-2.md": "4bd061edee68e1a7", "courses/math-grade-1/u06-5/inventory-3.md": "349a66b88cfbd461", "courses/math-grade-1/u06-5/key-af.md": "f9739913a962b13e", "courses/math-grade-1/u06-5/key-am.md": "c65749455d524750", "courses/math-grade-1/u06-5/key-an.md": "9d442f1243b82a6e", "courses/math-grade-1/u06-5/key-exits.md": "4258cbfc719947d2", "courses/math-grade-1/u06-5/key-practice.md": "501697c1cbac4171", "courses/math-grade-1/u06-5/measurement-length.md": "d57dac12651ac45a", "courses/math-grade-1/u06-5/measurement-mixed.md": "b85659fcacd88f3f", "courses/math-grade-1/u06-5/measurement-overlap.md": "40960e9fa5db975c", "courses/math-grade-1/u06-5/measurement-space.md": "5c07df8f98d11e6c", "courses/math-grade-1/u06-5/number-observation.md": "0fbedd327be2a8bc", "courses/math-grade-1/u06-5/numeral-card-1.md": "a9390a99164b0e30", "courses/math-grade-1/u06-5/numeral-card-2.md": "7298d1027295a662", "courses/math-grade-1/u06-5/numeral-card-3.md": "0f4745b122a59124", "courses/math-grade-1/u06-5/opener.md": "332ebb4415f2df12", "courses/math-grade-1/u06-5/story-record-10.md": "be5185078038f8b8", "courses/math-grade-1/u06-5/story-record-11.md": "75937e30344a813c", "courses/math-grade-1/u06-5/story-record-12.md": "3639eb079944ed43", "courses/math-grade-1/u06-5/story-record-13.md": "4c2040d01997219a", "courses/math-grade-1/u06-5/story-record-14.md": "0c39b8201b338230", "courses/math-grade-1/u06-5/story-record-15.md": "de47c3acf6d0494e", "courses/math-grade-1/u06-5/transfer-extend.md": "fac2fe06b32d1390", "courses/math-grade-1/u06-5/transfer-long.md": "50ce819ebcf1ec52", "courses/math-grade-1/u06-5/transfer-short.md": "452883918a194373", "docs/courses/math-grade-1/u06-5.md": "30184c99873b2224"}} -->
