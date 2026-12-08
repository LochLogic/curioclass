STATUS: PASS
<!-- read-kind delta -->
RIPPLE: yes
# Delta fix and read: math-grade-4 layer-above notes from the unit reads
## Changed
1. s01 (optional): day 8 supplies could name square tiles to match the planned array repair. Verdict: real gap, small and clearly right. s01.md line 24 says "restore tiles for day 8 repairs", and days 1 to 6 already list the same supply. data/plans/math-grade-4/days.csv:9, supplies: "square tiles (household stand-in: pre-cut paper squares)".
2. s02 (optional): day 25 supplies could list fraction strips to match the repair. Verdict: real gap, small and clearly right. s02.md line 26 says "Restore models for day 25 repairs", and days 9 to 23 list the same supply. data/plans/math-grade-4/days.csv:26, supplies: "fraction strips (no-kit: folded paper)".
3. s07 (the reader filed this under the layers below, but it is a scope-vs-days.csv fault): the scope put MP7 and MP8 on days 98 and 99. days.csv puts MP8 on day 96 and MP7 with MP8 on day 99, and gives day 98 no practice. The plan follows days.csv. Verdict: real fault (the scope contradicts days.csv). Both days fit the frame's unit 7 practices (MP7, MP8). docs/courses/math-grade-4/scope-and-sequence.md:117 now reads: "MP8 is the growing pattern's unstated feature and its continuation on day 96; MP7 and MP8 are the hidden-feature explanation from place value and its test on further terms on day 99, plus the partial-product explanation; day 109 carries both."
No unit plan copies these texts: the day list tables have no supplies column, and no plan quotes the scope sentence.
## Not changed
- s03, s04, s05, s06, s08, s09: "For the layer above: none".
## For the owner
none
## For the layers below
none new from this pass. The readers' own items for the layers below stand in their reports.
## Checks
- frame.py check: 0 failures for every course.
- sequence.py check math-grade-4: 0 failures (one existing note, day 100).
- unitplan.py check math-grade-4: every plan PASS.
- gate.py --course math-grade-4: 0 failing findings, 0 new note lines, 0 new orphans, not blocking.
## Files changed
/home/user/curioclass/data/plans/math-grade-4/days.csv
/home/user/curioclass/docs/courses/math-grade-4/scope-and-sequence.md

<!-- read-hashes {"ss:math-grade-4": {"docs/courses/math-grade-4/scope-and-sequence.md": "e709f995e8469583", "data/plans/math-grade-4/days.csv": "7fe816976ff5fbcd"}, "unit:math-grade-4:1": {"docs/courses/math-grade-4/s01.md": "cb2f20ee5eafb289"}, "unit:math-grade-4:2": {"docs/courses/math-grade-4/s02.md": "534286fd5100bd4f"}, "unit:math-grade-4:3": {"docs/courses/math-grade-4/s03.md": "552c8f1f827d77a8"}, "unit:math-grade-4:4": {"docs/courses/math-grade-4/s04.md": "8e4faed44cc56462"}, "unit:math-grade-4:6": {"docs/courses/math-grade-4/s06.md": "c6cb531d5aa9f0b4"}, "unit:math-grade-4:7": {"docs/courses/math-grade-4/s07.md": "4b65829219e3f599"}, "unit:math-grade-4:8": {"docs/courses/math-grade-4/s08.md": "e82e48d3a20f7777"}, "unit:math-grade-4:9": {"docs/courses/math-grade-4/s09.md": "a957e259ad947a41"}} -->
