STATUS: PASS
Line: unit math-kindergarten 02 (trusted final read)

Read docs/courses/math-kindergarten/s02.md in full against the frame's unit 2 row and the lines that name unit 2 (ten-frame model, seams, cross-subject sorting), the scope and sequence's unit 2 section and major-work table, days.csv days 19 to 46, progression rows mk-how-many, mk-one-more, mk-compare-groups, mk-compare-numerals and mk-sort-count (and mk-one-to-one for the retrieval), and the standard texts for the six codes. These all match the layers above: sections, kinds (15/6/4/1), codes, the mid-unit window (five children a day on days 34 to 39 at 4 minutes), the M3 day 35 paper, the end window (F2/F3 papers 13 minutes plus ten 2-minute turns on days 40 to 42, day 43 makeup), the F4 sort on day 42 with revision on day 43, the response slots and every U6 schedule (each sums to 60). All keys were redone and are right: M2 6, 8, 10, 9; F1 5 + 4 + 1 = 10; F2 2 and 3, 6 and 6; F3 8, 9, 3 = 3; F4 2, 4, 6. Every count and comparison stays within ten. Three FIRMs were found: the major-work minutes contradicted the scope and miscounted the observation blocks, the day 19 center minutes were misstated, and the Progressions page citation was off against the rows. All three are fixed. Verdict as found: FAIL on three FIRMs. After the fixes: PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/math-kindergarten/s02.md:23 | FIRM | focus / contradicts scope | The plan claimed "six twenty-minute observation blocks" and 1,300 of 1,320 minutes (98.5 percent). The days left after excluding 36 and 44 hold nine blocks (34, 35, 37, 38, 39 mid; 40 to 43 final), plus 26 separate paper minutes. The scope's figure is 1,440 - 100 - 80 - 26 = 1,234 instructional minutes, with 1,225 major (days 41 and 42 keep 34 and 35 minutes, 30 of each major) | Replaced with the scope's method and figures: 1,225 of 1,234, 99.3 percent (fixed) |
| docs/courses/math-kindergarten/s02.md:38 | FIRM | time / contradicts days.csv | "day 19's 25 center minutes", but day 19 has 20 Counting center minutes (days.csv timed parts and U6) | Changed to "20 center minutes" (fixed). Ten response minutes plus five retrieval repair minutes still fit |
| docs/courses/math-kindergarten/s02.md:154, 158 | FIRM | source | "PDF pages 15 to 17 (printed 10 to 12) and 79 to 80 (printed 74 to 75)" is one page off against the rows' mapping (PDF 16 = printed 10; PDF 80 = printed 74, PDF 81 = printed 75) | Changed to PDF 16 to 18 and 80 to 81 in both lines (fixed) |
| docs/courses/math-kindergarten/s02.md:22 | SOFT | sequence vs layer above | The plan teaches 5-frame structure, and joining two frames, on day 26. The scope's shorter-path line calls day 27 the "first structured 5-frame", and days.csv puts the frame note on day 27 (a Fluency day) and none on day 26. The plan's choice keeps new content off a fluency day, so this is a tension in the layer above | See "For the layer above" |
| docs/courses/math-kindergarten/s02.md:34-39 | SOFT | retrieval | The retrieval table lists only day 19, but the days.csv retrieves column also names mk-one-to-one on days 20 and 25 | Add rows for days 20 and 25 (the unit 1 response transfer; the day 25 route marks) |
| docs/courses/math-kindergarten/s02.md:64 | SOFT | assessment | Full F2 credit also requires day 23 first-application papers (Gm23, Ge23). These come from before the end window and its feedback cycle | Make the day 23 papers supporting evidence, not a credit condition |
| docs/courses/math-kindergarten/s02.md:66 | SOFT | assessment | F4 sorts circles, squares and triangles in week 8, before unit 3 teaches shape names. This only works because the mats carry example cards | State that each mat shows its example shape and that no name is required |
| docs/courses/math-kindergarten/s02.md:85, 197 | SOFT | wording / code | The goal map says "Shows seven with paper clips on a mat", but the exit draws them (no real clips: days.csv safety). Producing seven is count-out (K.CC.B.5), not K.CC.B.4b | Say "Draws seven paper clips"; consider K.CC.B.5 for X19 |
| docs/courses/math-kindergarten/s02.md:198 | SOFT | exit | The day 20 exit (spread the bears) records the move but not the day's goal, the explanation of why the count stays | Add the heard "how many now?" to the exit |
| docs/courses/math-kindergarten/s02.md:155 | SOFT | style | Names an organization ("The NSTA safety guidance page") in prose | Say "the publisher's safety guidance page" |

Counts: 3 FIRM, 7 SOFT.

For the layer above: scope-and-sequence.md, Shorter path paragraph, change "Day 27's first structured 5-frame stays" to "Day 26's first structured 5-frame and day 27's frame rehearsal stay". In days.csv, add to the day 26 note: "Teach the 5-frame structure and join two 5-frames as five and some more." Day 27 stays Fluency (rehearsal). Without this change, day 27's kind (Fluency) and its first-teaching note contradict each other.
For the layers below: no section-plan conflicts found for the fixed lines (u02-3 already teaches frame structure on day 26). The mid-unit and end-window wording in u02-5 to u02-7 was not reread.

Checked:
- Day span 19 to 44, the seven sections, kinds, goals, codes, assess flags and exits against days.csv. Every U6 timed-parts row matches check_min or the note's timed parts, and each sums to 60.
- Mid-unit turn arithmetic: 5 × 45 s + 15 s = 4 minutes, 5 a day, 6 days = 30 children. Final turns: 45 + 45 + 30 s = 2 minutes, 10 a day, 3 days = 30.
- Every key and wrong answer in fields 5, 6 and U3 was recomputed. Limits hold: within 10, comparisons in words, no symbols, no how-many-more.
- Scope responses (days 37 and 38 mid-unit, 39 and 40 return, 45 and 46 final). Frame sensitivity controls (play food paper only, objects not children).
- Major-work minutes recomputed against the scope table.
- unitplan.py check.

Not checked: section plans, days, items.

The read found 3 FIRM. Fixed in the unit plan and re-checked:
1. s02.md line 23: the Focus line now uses the scope's reservations: 1,225 of 1,234 instructional minutes, 99.3 percent.
2. s02.md line 38: day 19 has 20 center minutes, not 25.
3. s02.md lines 154 and 158: the Progressions pages are now PDF 16 to 18 (printed 10 to 12) and 80 to 81 (printed 74 to 75), aligned to the rows. The PDF could not be opened from here.
unitplan.py check: 0 failures on s02.md. Result after fixes: PASS.

<!-- read-hashes {"unit:math-kindergarten:2": {"docs/courses/math-kindergarten/s02.md": "afb842e31babe05a"}} -->
