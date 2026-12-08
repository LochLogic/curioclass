STATUS: PASS
<!-- read-kind delta -->
RIPPLE: yes
# Delta fix and read: math-grade-7 layer-above notes from the unit reads
## Changed
1. s04, s05, s06: the scope says "Section planning has not begun: each unit temporarily uses `<unit>.1`", but days.csv already splits the units into sections (for example 4.1 to 4.6). Verdict: real fault (stale). docs/courses/math-grade-7/scope-and-sequence.md:5 now reads: "Days.csv records each unit's sections; section plans are not yet written." No unit plan copies the old sentence.
2. s05 (optional): add tape-diagram to the tools of days 75, 84 and 87. Verdict: real gap, small and clearly right. The frame's models table (frame.md:93) carries tape-diagram into unit 5's rational problems, and the plan uses tapes on those days. data/plans/math-grade-7/days.csv:76, tools: "number-line; tape-diagram". days.csv:85 and :88, tools: "number-line; tape-diagram; calculator". The day list tables have no tools column, so there is no copy to update.
## Not changed
- s02 (optional): the scope's unit 2 numerator is 765, while the plan's day 25 exit leaves 762. Not a fault above: 765 agrees with the days.csv note for day 25 ("45 of 50"). Changing the scope to follow the plan would align a higher layer down. The plan's day 25 exit should keep to the 45 major minutes, or count the exit inside them.
- s07 (optional): the day 137 note could say the day 131 slice record is read as practice beside a fresh S1. Not a fault: days.csv days 131 and 137 agree with each other and with the scope (retain day 131, plus an unseen slanted-prism prompt). The plan's choice is stricter and still covers 7.G.A.3. Rewriting days.csv to match the plan would align up the wrong way.
- s01, s03, s08: "For the layer above: none".
## For the owner
none
## For the layers below
- Unit 2 plan (s02.md, day 25 exit): keep the 45 major minutes that days.csv and the scope record (unit 2 numerator 765).
## Checks
- frame.py check: 0 failures.
- sequence.py check math-grade-7: 0 failures (existing notes only).
- unitplan.py check math-grade-7: every plan PASS.
- gate.py --course math-grade-7: 0 failing findings, 0 new note lines, 0 new orphans, not blocking.
## Files changed
/home/user/curioclass/data/plans/math-grade-7/days.csv
/home/user/curioclass/docs/courses/math-grade-7/scope-and-sequence.md

<!-- read-hashes {"ss:math-grade-7": {"docs/courses/math-grade-7/scope-and-sequence.md": "9ba28d682133b0db", "data/plans/math-grade-7/days.csv": "6c0076bbe724a352"}, "unit:math-grade-7:1": {"docs/courses/math-grade-7/s01.md": "dda1b3d64c53970d"}, "unit:math-grade-7:2": {"docs/courses/math-grade-7/s02.md": "13f4aae3feb324b5"}, "unit:math-grade-7:3": {"docs/courses/math-grade-7/s03.md": "546f1481dbfb5536"}, "unit:math-grade-7:4": {"docs/courses/math-grade-7/s04.md": "287f190ecdf04c62"}, "unit:math-grade-7:5": {"docs/courses/math-grade-7/s05.md": "26410eb884566856"}, "unit:math-grade-7:6": {"docs/courses/math-grade-7/s06.md": "6d288b596b4092f6"}, "unit:math-grade-7:7": {"docs/courses/math-grade-7/s07.md": "e6348cb7f16218a6"}, "unit:math-grade-7:8": {"docs/courses/math-grade-7/s08.md": "1b9f4ca42b9fdc53"}} -->
