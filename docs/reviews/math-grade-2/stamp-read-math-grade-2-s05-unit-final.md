STATUS: PASS
Line: unit math-grade-2 05 (trusted final read)

Read cold: docs/courses/math-grade-2/s05.md in full against the frame's unit 5 row, seams and mid-year check; the scope and sequence's unit 5 section, focus ledger and course-check lines; days.csv rows 74 to 92 and the returns claimed (91, 111, 112, 128); the progression rows m2-hundreds-unit, m2-three-digit-place-value, m2-count-skip-1000, m2-compare-three-digit and m2-mental-ten-hundred with their grade 1 assumes; the rubric, math lens, DEFAULTS.md and AGENTS.md read rules; CCSS text for the codes named. As found, every key and every timing was right, but the balance line claimed 640 of 720 major minutes (88.9 percent), treating days 74 and 75 as 45-minute days. days.csv gives 55 major minutes on both days, so the true figure is 660 of 720. The plan contradicted the data it copies, which is one FIRM. It was fixed to match days.csv. The read now passes, and one item goes to the layer above.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/math-grade-2/s05.md:33 | FIRM | mechanical / layers above | The plan said "640 of 720 ... 88.9 percent" and "days 74 and 75 each reserve ten response minutes outside that numerator". days.csv gives "55 of 60" on days 74 and 75, so the total is 660 | Now reads "660 of 720 minutes to major work, 91.7 percent, as days.csv states (55 a day) ... The ten unit 4 response minutes on each of days 74 and 75 sit inside those 55, on unit 4's major-cluster work." Done |
| docs/courses/math-grade-2/s05.md:72 | SOFT | item | O lists 450, 520 and 580 already in order, so "order" is given away | Print them scrambled (580, 450, 520) |
| docs/courses/math-grade-2/s05.md:70,82,141-143 | SOFT | clarity | Error letters L, M and N reuse the names of records L, M and N (for example "shows M" inside record L), which is confusing for a teacher marking quickly | Rename the error letters to O, P and Q |
| docs/courses/math-grade-2/s05.md:18 | SOFT | agreement | "Rehearse those changes on day 85": days.csv day 85 has no 2.NBT.B.8 code or m2-mental-ten-hundred skill | Say "in day 85's warm-up" or drop it |
| docs/courses/math-grade-2/s05.md:82 | SOFT | scope | Fresh L (2.MD.B.6, eight minutes) on day 89 is beyond the fresh parts days.csv and the scope list for day 89. It is labeled maintenance, so it does no harm | Keep as maintenance, or move it to a warm-up |
| docs/courses/math-grade-2/s05.md:77 | SOFT | time | N packs four conversions plus a read-aloud sample into ten minutes: tight for 7-year-olds | Drop the extra 700 + 60 + 9 case if time runs short |

Counts: 1 FIRM, 5 SOFT.

For the layer above:
- data/plans/math-grade-2/days.csv, days 74 and 75: the notes give "Focus allocation: 55 of 60" and do not mention the ten unit 4 response minutes the scope places there ("Response is ten minutes on days 74 and 75, counted once"). Days 58 and 59 (and 39 and 40) instead reserve response outside the numerator. The suggested change, for an owner call, is to make days 74 and 75 read "Focus allocation: 45 of 60 instructional minutes directly on major-cluster work; reserve 10 minutes for the preceding unit response and 5 for setup", matching days 58 and 59. The scope ledger would then become 5,995 of 7,440 minutes, 80.6 percent, still above the 75 percent line. Days 111 and 112 should be checked for the same pattern. Until then the unit plan follows the data as it stands.

For the layers below: the section 5.3 masters should print O's three values out of order. If the error letters are renamed, the sections must use the new letters.

Checked:
- Day span 74 to 89, sections and days, kinds (13 understanding, 1 fluency, 1 application, 1 check), codes, observe days 80 and 86 to 88, the end day 89 and the day list all match days.csv.
- Minutes: days 74 (30 left after hook, facts, retrieval and response), 80, 86, 87 (each 60), 88 (5+5+40+5+5, with 30 one-minute samples plus 10 transitions in the 40) and 89 (5+5+10+30+5+5; H3 W4 P5 N10 L8 = 30) all fit and match by_hand and check_min.
- Every key was worked: F 59, 65, 54, 25 with wrong answers 55 and 35; M 407, 592, 558, 620; O <, >, <, = and intervals 5, 12, 18; C 999/1000, 423/428, 703/713, 394/494, 134, and oral counts 698 to 701, 293/298/303, 477/487/497, 376/476/576; H, W, P (308, 460), N (852, 904, 1000, 769); L 17, 44, 36 with the wrong answer 90; retrievals 110/111, 72 > 68, 56/36.
- Limits: through 1000, mental changes from 100 to 900, no rounding, no algorithm.
- Models follow the progression rows: blocks to drawings, then the number line after unit 4.
- MP.7 (day 76) and MP.6 (day 77) match the frame and scope.
- Response is 10 minutes on days 90 and 91 and day 92 handles cumulative gaps, as the scope says. The counting record is reused on day 91 without a new score.
- Safety: large adult-cut paper, tabletop use, no beans, no calculator.
- unitplan.py check: 0 failures on s05.md.

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. s05.md field 2 balance line: the major-work figures now match days.csv (660 of 720, 91.7 percent), and the response minutes are said to sit inside days 74 and 75's 55-minute allocations.
unitplan.py check: 0 failures on s05.md. Result after fixes: PASS.

<!-- read-hashes {"unit:math-grade-2:5": {"docs/courses/math-grade-2/s05.md": "9925c3d74aa6c078"}} -->
