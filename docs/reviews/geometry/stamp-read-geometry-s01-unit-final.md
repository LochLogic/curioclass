STATUS: PASS
Line: unit geometry 01 (trusted final read)

Read docs/courses/geometry/s01.md in full against the frame's unit 1 row and seams, the scope and sequence's unit 1 section, course checks and readiness table, days.csv days 1 to 26 (and 46 to 48 for returns), the four unit 1 progression rows, DEFAULTS.md, the math lens and the HS rubric context. The mathematics is sound: every readiness item, retrieval item, mid-unit item (M1, M2), end item (E1 to E9), the day 24 wall model and the unit 2 readiness items were worked and are correct, and the E8/E9 proof diagram is consistent. As found, the plan was a FAIL: much of its prose was written against an older day layout (the practice day placed late, proofs starting on day 19), so the section header, goal map, day 14 description, focus account and many day cross-references contradicted days.csv, and the readiness check sat in the last ten minutes of day 1 where the frame, scope and days.csv place it in the five-minute openings of days 2 and 3. All FIRMs were fixable in the unit plan and are fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s01.md:5 | FIRM | mechanical field vs data | Sections header said 1.2 days 10 to 18 and 1.3 days 19 to 26; days.csv has 1.2 = days 10 to 19, 1.3 = days 20 to 26. | "1.2 (days 10 to 19); 1.3 (days 20 to 26)". |
| s01.md:42 | FIRM | contradicts frame, scope, days.csv | Readiness "Given: day 1, the last ten minutes"; frame, scope and days.csv days 1 to 3 say no readiness on day 1, part 1 in day 2's five-minute opening, part 2 in day 3's. | Given line rewritten: items 1 and 2 in day 2's opening, items 3 and 4 in day 3's opening. |
| s01.md:48, 51 | FIRM | cannot run in its minutes | Items 3 and 4 took 4 + 2 = 6 minutes in a 5-minute opening. | Item 3 is three minutes; parts total 4 and 5 minutes; "They occupy ten minutes" replaced. |
| s01.md:53 | FIRM | contradicts days.csv / cannot run | Repair used "the first ten minutes" of days 2 and 3, which hold the readiness parts and cannot act on unmarked results; days.csv puts the construction rebuild inside day 3's core. Angle recheck pointed to day 19 (a motion day). | J: five-minute reminder inside day 3's core; K/M: day 20's opening before the vertical-angle proof; recheck day 21; L/AC/item 4 stay at day 10. |
| s01.md:62 | FIRM | self-contradiction | Day 1 retrieval said item 4 is given "that day" (day 1). | "on day 3". |
| s01.md:76, 80, 117 | FIRM | contradicts days.csv | Day 14 described as rotation teaching ("Define rotation by center and angle", "25 minutes rotation teaching", rotation "new today"); days.csv day 14 is 25 minutes of paper construction practice, rotation taught day 15. | Day 14 heading copies the days.csv goal; Sitting says "25 minutes paper construction practice"; M1 says rotation "is taught on day 15". |
| s01.md:84 | FIRM | self-contradiction | Time line split 15/25/10; Sitting, item minutes (E2+E3 = 22, E1+E4..E7 = 13) and days.csv say 15/22/13. | "22 minutes for constructions and 13 minutes for definitions, motions and symmetry". |
| s01.md:138-146 | FIRM | contradicts days.csv | Goal map rows 15 to 22 were shifted one day early, day 15 (rotation) was missing and a "23 repair and connect" row matched no day. | Added day 15 rotation row; renumbered rows to 16 to 23 so each matches its days.csv goal; removed the phantom row. |
| s01.md:17, 19, 21, 24, 26, 32 | FIRM | contradicts days.csv | Off-by-one day references: proof contrast day 19 (is 20), pattern day 22 (is 23), argument repair day 23 (is 14), MP3 on day 23 (scope: day 20), fluency days 2, 13, 18, 23 (are 2, 13, 14, 19), "Day 15 reflects; day 16 classifies rotations", tracing and grid withdrawn day 19. | Each day number corrected to the days.csv day; MP3 tied to day 20's critique and day 14's repair. |
| s01.md:30 | FIRM | claim the data do not support | Focus parenthetical: direct major work on "days 3, 9, 19 to 21, 23 and 24 holds 330 of 1,140, 28.95 percent"; G-CO.C/G-MG.A days are 3, 9, 20 to 22, 24, and their allocations sum to 220. Day ranges in the same sentence were also shifted. | "days 3, 9, 20 to 22 and 24, holds 220 of these qualifying minutes, 19.30 percent of the 1,140"; ranges 10 to 19, 20 to 22, day 23. 820/1,140 = 71.93 percent verified. |
| s01.md:207 | FIRM | contradicts days.csv | "Keep days 23, 25 and 26 original"; day 23 is base Geo.1.22, the original days are 14, 25, 26. | "Keep days 14, 25 and 26 original." |
| s01.md:93 | SOFT | exit one ask | E6 asks three things (mirror, translation image, rotation definition). | Split or accept as a short prompt cluster. |
| s01.md:131-147 | SOFT | completeness | Goal map has no row for day 14 (fluency practice plus mid-unit). | Add a day 14 row. |
| s01.md:55 | SOFT | empty field | "Earlier rows this unit assumes" heading has no table under it. | Regenerate or delete the heading. |
| s01.md:199 | SOFT | supplies | "days 11 and 12 add compass"; days.csv also gives compasses on days 14 and 15. "Calculators follow estimates" though no unit 1 day lists a calculator. | Name days 11, 12, 14 and 15; drop the calculator clause. |
| s01.md:53 | SOFT | load | Day 10's opening carries both the 1.2 reteach and the warm-up for others; tight at five minutes. | Allow the reteach to spill into day 10's practice. |

Counts: 11 FIRM, 5 SOFT.

For the layer above: none.
For the layers below: none (no section plans exist for unit 1). Note for tooling: scripts/unitplan.py's docstring and comment (lines 24 to 25, 194) still state a "last ten minutes of day 1" lead rule for the first unit, which the green frame and scope have replaced with the openings of days 2 and 3.

Checked:
- Day span, sections, kinds (17/4/3/1/1), codes per day and the generated day list against days.csv (all 26 rows match).
- Readiness rows, timing and repair against frame, scope table and days.csv notes for days 1 to 3, 10, 26.
- Every worked number and key: readiness 1 to 4, retrieval, M1, M2, E1 to E9 (coordinates, rotations, stretch angles, symmetry lists, E8/E9 diagram and angle chain), day 24 wall model (16, 15 short, 20), N1, N2 (36 pi).
- Sitting minutes for days 14 (5+25+20), 24 (8+20+22) and 25 (22+13+15), day 26 (10+20+10+10).
- Focus account 820/1,140 from days.csv allocations.
- Compass safety, folded-paper alternative and inclusive trapezoid definition against the frame.
- Standards text of codes named; `python -X utf8 scripts/unitplan.py check geometry`: PASS s01.md before and after.

Not checked: section plans, days, items.

The read found 11 FIRM. Fixed in the unit plan and re-checked:
1. Line 5: section day spans corrected to days.csv.
2. Line 42: readiness placed in the openings of days 2 and 3.
3. Lines 48, 51: item 3 cut to three minutes; part timings stated.
4. Line 53: repair routes moved to day 3's core, day 20's opening and day 10; recheck day 21.
5. Line 62: "on day 3".
6. Lines 76, 80, 117: day 14 is practice, rotation taught day 15.
7. Line 84: 22 and 13 minutes.
8. Lines 138 to 146: goal map rows 15 to 23 realigned; phantom row removed.
9. Lines 17, 19, 21, 24, 26, 32: day references corrected.
10. Line 30: direct-major figure recomputed (220, 19.30 percent) and ranges corrected.
11. Line 207: original days 14, 25, 26.
unitplan.py check: 0 failures on s01.md. Result after fixes: PASS.

<!-- read-hashes {"unit:geometry:1": {"docs/courses/geometry/s01.md": "129156c5646f2d6c"}} -->
