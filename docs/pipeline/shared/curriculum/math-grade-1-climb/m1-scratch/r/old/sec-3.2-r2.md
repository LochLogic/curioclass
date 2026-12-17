STATUS: PASS
Line: section math-grade-1 3.2

Second, independent cold read of the section plan docs/courses/math-grade-1/u03-2.md and its 15 pieces (opener, flag-retrieval, cover-flap, story-cards-45, teen-retrieval, double-ten-frame, foldable-ten-strip, ten-build-record, teen-equation-cards, exit-45 to exit-49, key-exits), judged against s03.md, days.csv rows 45 to 49, items.csv, wrongs.csv, errors.csv, handbacks.csv and materials.csv rows of the section, DEFAULTS.md, UNIT-PLAN.md and LESSON-DAY.md. As found, the plan had 4 FIRM faults: three stale copies of the day 48 model (five ones, fifteen) that the data now gives as eight ones, eighteen (items s03-K48-1, s03-K48-2, s03-X48 steps; errors.csv B), and a Reading load line contradicting the exit pieces. All four are fixed in the plan. Pieces are mathematically right (every printed count checked: 8 cups, 16 hearts, 7 + 12 dots, 10-cell sticks, 20-cell double frame, 10-mark strips, card equations), carry no key on a child's page, and agree with the plan. The section verdict is PASS; day 46 has an unfixed FIRM that only a CSV change can fix (days report).

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/math-grade-1/u03-2.md:36 | FIRM | content | E48 shape copy says the day 48 model "uses fifteen and sixteen"; items.csv s03-X48 steps (and key-exits.md:69) say "eighteen and sixteen", and d048 models 18. Copy of data not word for word. | Changed to "only the day 48 model covers ones, and it uses eighteen and sixteen." (fixed) |
| docs/courses/math-grade-1/u03-2.md:45 | FIRM | content | Error B row: 'Day 48, puppet: one stick and five ones, "six". Right: fifteen.' contradicts errors.csv B example and item s03-K48-2 (eight ones, "nine", eighteen) and the day 48 page. | Row now reads 'Day 48, puppet: one stick and eight ones, "nine". Right: eighteen.' (fixed) |
| docs/courses/math-grade-1/u03-2.md:107 | FIRM | content | Day 48 block: "One stick and five dots: fifteen." contradicts s03-K48-1 (one stick and 8 dots, 18) and d048.md:36. | Now "One stick and eight dots: eighteen." (fixed) |
| docs/courses/math-grade-1/u03-2.md:147 | FIRM | other | Reading load: "the exits print numerals only" is false: exit-45 to exit-49 print the spoken stem and picture words (cups, shelf, flap, "10 now", routine names, "13 in all"). Plan contradicts its pieces. | Now "None alone: every printed stem and picture word is read aloud; children write only numerals, rings and marks." (fixed) |
| docs/courses/math-grade-1/u03-2.md:34 | SOFT | rule4 | E47 shape (copied from s03-X47) says "no practice prints a loose teen picture to ring", but R47b/c (practice rows, same day, teen-retrieval.md) print twelve loose dots and ask to ring ten. Required by s03 field 4, so not the plan's to drop. | Data fix 4 below; then copy the new wording here. |
| docs/courses/math-grade-1/u03-2.md:157 | SOFT | other | Field 11 still lists the flap card, story cards, strips, half slips and routine pictures as "to make"; they exist as pieces. | Replace "Make the flap card, ... routine pictures." with "Made as pieces: flap card, story cards, ten-mark strips, E45 to E49 half slips, routine pictures." |
| courses/math-grade-1/u03-2/flag-retrieval.md:7 | SOFT | other | teacher_note said R45a is "heard at the side table"; d045 says the teacher listens at two tables. | Now "R45a is told to a partner; the teacher listens at two tables." (fixed) |

Counts: 4 FIRM, 3 SOFT.
Items whose printed task or key changed: none
Data fixes for the lead:
1. items.csv s03-P46r-1 (FIRM for day 46, see days report): stem "Rin had some paper stars. Rin made 4 more. Now there are 9. How many at the start?", compute 9-4, value 5, answer 5 (unchanged), raise version; wrongs.csv s03-P46r-1: shown "13, adding both numbers", compute 9+4, value 13. The current 5 + 3 = 8 is the E46a fact on the same day. d046.md "Expect: 5." then stays right.
2. days.csv day 48 note: "The model covers ones only for fifteen and sixteen." -> "The model shows eighteen and covers the ones only for sixteen."
3. items.csv steps of s03-P48w-1, s03-P48w-2, s03-P48w-3, s03-P48r-1, s03-P48r-2, s03-P48r-3, s03-P48-12, s03-P48-14: "(15 and 16)" -> "(18 and 16)", to match s03-K48-1 to -4 and s03-X48.
4. (SOFT, optional) items.csv s03-X47 steps shape: "no practice prints a loose teen picture to ring" -> "Bundle practice prints no loose teen picture to ring (only the R47 kindergarten retrieval rings ten in twelve dots)".
For the layer above:
1. s03.md field 6 error register B: "Day 48: wrong one stick and five ones total six, right fifteen." -> "Day 48: wrong one stick and eight ones total nine, right eighteen." Evidence: errors.csv B example, items s03-K48-1/K48-2, d048.md:36-37.
2. s03.md U3 rows 45 to 49 no longer match items.csv: 45 (boats, three arrive, now nine) vs s03-X45 (cups, 8 more, now 10); 46 (2 + 2 and 10 - 5) vs s03-X46a/b (5 + 3 and a routine mark); 48 (visible three ones, 10 + __ = 13) vs s03-X48 (hidden ones under a card); 49 (two parts, __ + 7 = 17 and 17 - 10 = __) vs s03-X49 (one part). Replace those rows with the items.csv stems and keys, or mark U3 as superseded by items.csv. Note the day 49 change drops U3's 17 - 10 part: the owner should confirm that is intended.
3. s03.md U6 rows 45, 47, 48 and 49 give middle allocations days.csv shows does not (day 45 U6: model 10, act 25, compare 10 vs days.csv Practice return 10, Model 10, Story rounds 25; day 48 U6: model 10, build 25, explain 10 vs Practice return 15, Model 10, Teen builds 20; day 49 U6 "match drawings to unknowns" vs bare cards). Align U6 to days.csv.
4. s03.md U10: a thirty-five-minute home path exceeds DEFAULTS.md At home 15 to 30 minutes. Change to "a twenty-minute path: fifteen for the day's practice cards with an adult listening, five for the exit".
5. s03.md field 4 day 47 retrieval (ring ten in twelve loose dots) gives E47's shape on the same day (SOFT). Consider a retrieval that writes 12 = 10 + □ from a full frame and two, without ringing a loose picture.
For the layers below: day 46 FIRM: d046.md:28 uses s03-P46r-1 (□ + 3 = 8, start 5), the E46a fact 5 + 3, same day; fixable only by data fix 1. Day 47 FIRM (At home asks for 17 with fifteen objects) fixed in the day. Details in days-3.2-r2.md.
Checked / not checked:
- Checked: plan fields 1 to 11 against s03 fields 2 to 9, U3, U6, U7, U10; days.csv rows 45 to 49 (kinds, codes, minutes by part, notes, supplies, safety, retrieves); items, wrongs, errors, handbacks and materials rows of 3.2; exit copies and shapes word for word; every count and equation on every piece; kindergarten review references (math-kindergarten days 97 and 108 exist and match).
- Checked: no key or right answer on a child's page; key-exits is teacher only.
- Not checked: the gate; standards quotations beyond the quoted phrases; the base text (unreachable).
The read found 4 FIRM. Fixed and re-checked:
1. u03-2.md:36 E48 shape: fifteen -> eighteen.
2. u03-2.md:45 error B row: five ones, "six", fifteen -> eight ones, "nine", eighteen.
3. u03-2.md:107 day 48 model: five dots, fifteen -> eight dots, eighteen.
4. u03-2.md:147 Reading load rewritten to match the printed exits.
daycheck.py after fixes: clean
