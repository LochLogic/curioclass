STATUS: PASS
Line: unit math-kindergarten 03 (trusted final read)

Read docs/courses/math-kindergarten/s03.md in full against the frame's unit 3 row and the lines that name unit 3 (the position-word move, the measurement gathering, the pouring and hefting controls, the science and social studies cross-subject rows), the scope and sequence's unit 3 section and major-work table, days.csv days 45 to 66, progression rows mk-shapes-positions, mk-build-compose-shapes and mk-measurable-attributes, and the standard texts for K.G.A.1, K.G.A.2, K.G.B.5, K.G.B.6, K.MD.A.1 and K.MD.A.2. These match the layers above: sections, kinds (11/7/1), codes, the observation rosters (F1: 18 cells a day on days 47 to 56, 13.5 + 1.5 = 15 minutes; F2: 20 a day on days 50 to 56 at 16 minutes, 10 on day 57 at 8; measurement turns 135 + 45 + 75 + 15 s = 4.5 minutes, six a day on days 58 to 62), the day 63 budget (5 + 30 + 15 + 10) and the safety controls. The geometry and measurement keys are correct: two congruent right triangles make a rectangle along their hypotenuses; an unfilled short wide cup after a full tall cup is poured in means the short wide cup holds more; water left in the bowl means the bowl holds more. Five FIRMs were found: two minute figures contradicted the plan's own U6 schedule, the major-work figure contradicted the scope and miscounted the observation minutes, the day 61 schedule contradicted days.csv and the plan's own text, and the plan claimed conformance to a safety source it says it has not read. All five are fixed. Verdict as found: FAIL on five FIRMs. After the fixes: PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/math-kindergarten/s03.md:13 | FIRM | time / self-contradiction | "Hook, day 45. In eight minutes", but U6 day 45 and u03-1 give the hook 3 minutes (the 60-minute day also holds two 10-minute unit 2 slots) | Changed to "In three minutes" (fixed) |
| docs/courses/math-kindergarten/s03.md:16 | FIRM | time / self-contradiction | "the fifteen connected-work minutes" on days 49, 52 and 57, but U6 gives 12 connected minutes on each of those days | Changed to "twelve" (fixed) |
| docs/courses/math-kindergarten/s03.md:23 | FIRM | focus / contradicts scope | The plan claimed 110 of 980 (11.2 percent) after "five twenty-minute observation blocks". The actual reservations are 10 × 15 + 7 × 16 + 8 + 5 × 27 = 405 minutes plus 32 paper minutes. The scope's figures are 643 instructional minutes and 108.5 major (day 61 counts 3.5 warm-up minutes) | Replaced with the scope's method: 108.5 of 643, 16.9 percent (fixed) |
| docs/courses/math-kindergarten/s03.md:216 | FIRM | time / contradicts days.csv | U6 day 61 gave "12 (F4 and connected corrections); 28 (Final conferences)". The days.csv note and the plan's own field 5 say 31 conference minutes on day 61, and u03-5 runs 9 + 31 | Changed to "9 (F4 and connected corrections); 31 (Final conferences and centers)". The row still sums to 60 (fixed) |
| docs/courses/math-kindergarten/s03.md:118 | FIRM | unsupported source claim | "These limits follow the early-grade hands-on safety protocols", while field 10 (line 132) says that source is not yet read for this plan | Now says the limits come from the frame and the mk-measurable-attributes row, and that the safety read checks them against the protocols, not yet read (fixed) |
| docs/courses/math-kindergarten/s03.md:48-49 | SOFT | assessment | The F1 and F2 heard cells (days 47 to 57) use the same reserved display and label pairs as the later day 58 and 60 papers, so the papers are not new cases. F2's spoken ask shows the pair, which gives away the joining | Use a fresh display and fresh labels for the day 58 and 60 papers |
| docs/courses/math-kindergarten/s03.md:48-49 | SOFT | labeling | K.G.A.1 and K.G.A.2 are owned by unit 7 (frame), with "~" in mk-shapes-positions, but the table does not mark them "begun here, owned later" as unit 2 does | Add "(~ begun here, owned in unit 7)" |
| docs/courses/math-kindergarten/s03.md:53 | SOFT | assessment | The F6 weight ask uses only an equal pair, so "which is heavier" is never asked (the length and capacity asks carry "more of") | Add or swap in an unequal sealed pair |
| docs/courses/math-kindergarten/s03.md:36-38 | SOFT | retrieval | The retrieval table lists only day 45, while the days.csv retrieves column names rows on days 47 to 63 | List them, or note that the warm-ups carry them |
| docs/courses/math-kindergarten/s03.md:90-105 | SOFT | wording | The "day" column in the error register gives the day after each error's teaching day (for example, D on day 53 for building on day 52), so readers may misread it | Rename the column "Repair day" |
| docs/courses/math-kindergarten/s03.md:132 | SOFT | wording | "Study also Foundation room assumptions" is unclear | Name the document meant |
| docs/courses/math-kindergarten/s03.md:182 | SOFT | exit | The day 61 exit (two right triangles fill a square) repeats F4's form (two right triangles fill a rectangle) on the same day | Use a different second fill for the exit |

Counts: 5 FIRM, 7 SOFT.

For the layer above: none.
For the layers below: u03-5 already runs 9 + 31 on day 61 and agrees with the fix. No other section-plan conflicts were found for the fixed lines.

Checked:
- Day span 45 to 63, sections 3.1 to 3.5, kinds, goals, codes and exits against days.csv. Every U6 row sums to 60; the day 63 schedule matches check_min.
- Observation cell arithmetic (180 F1 cells, 150 F2 cells, 30 measurement turns) and paper minutes (10, 12, 4, 6) against the scope.
- Every key and wrong answer in field 5 and U3. Limits hold: five named shapes, six position words, direct comparison only, no units or numbers.
- Safety: sealed light heft objects; child-directed adult pour of room-temperature water over a tray with unbreakable vessels; paper strips and joins; objects, never children. All match the frame and the row.
- Major-work minutes recomputed against the scope table.
- unitplan.py check.

Not checked: section plans, days, items.

The read found 5 FIRM. Fixed in the unit plan and re-checked:
1. s03.md line 13: the day 45 hook is three minutes.
2. s03.md line 16: the connected-work minutes on days 49, 52 and 57 are twelve.
3. s03.md line 23: the Focus line is now 108.5 of 643 instructional minutes, 16.9 percent, by the scope's reservations.
4. s03.md line 216: the U6 day 61 row is 9 (F4 and connected corrections) and 31 (Final conferences and centers).
5. s03.md line 118: the safety sentence no longer claims conformance to an unread source.
unitplan.py check: 0 failures on s03.md. Result after fixes: PASS.

<!-- read-hashes {"unit:math-kindergarten:3": {"docs/courses/math-kindergarten/s03.md": "cdff5c5fb5c16d85"}} -->
