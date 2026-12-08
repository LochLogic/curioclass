STATUS: PASS
<!-- read-kind delta -->
RIPPLE: yes
# Delta fix and read: math-grade-1 layer-above notes from the unit reads
## Changed
1. s03 note (days.csv safety for days 40 to 68 leaves out the frame's unit 3 "keep pieces out of mouths"). Verdict: real fault (frame unit 3 row requires it; units 1, 2 and 4 carry it).
   - data/plans/math-grade-1/days.csv, safety cell of all 29 rows, days 40 to 68 (lines 41 to 69): "... Keep pieces on trays and out of mouths, and collect at the end of practice."
   - No unit plan copies this cell.
2. s06 note (scope says "Days 123 to 125 distribute these products", but days.csv collects S10 to S15 on day 126; s06.md places S1 to S9 on days 123 and 124). Verdict: real fault.
   - docs/courses/math-grade-1/scope-and-sequence.md:131: "Days 123, 124 and 126 distribute these products, rather than demanding twelve full performances on day 128."
   - No unit plan copies this sentence.
## Not changed
- s01, s02, s04, s05, s07, s08 reports: "For the layer above: none".
## For the owner
none
## For the layers below
- data/plans/math-grade-1/materials.csv line 200 (large patterned paper pieces, days 40 to 67) still reads "Keep pieces on trays and collect"; it should add "and out of mouths" to match days.csv.
- From unit reads, not layer above: U6 minute splits in s04/s05 vs check_min (day pages follow check_min); u07-4 and days.csv rows 139 and 145 retired exit ids; section 7.4 first practice of digital-to-analog half hour on day 143.
## Checks
- python -X utf8 scripts/frame.py check: math-grade-1 0 failure(s); no frame failures anywhere.
- python -X utf8 scripts/sequence.py check math-grade-1: 0 failure(s).
- python -X utf8 scripts/unitplan.py check math-grade-1: all PASS.
- python -X utf8 scripts/gate.py --course math-grade-1: 0 failing finding(s), 8 new note line(s) (same as before edits), 0 new orphans, exit 0.
## Files changed
/home/user/curioclass/data/plans/math-grade-1/days.csv
/home/user/curioclass/docs/courses/math-grade-1/scope-and-sequence.md

<!-- read-hashes {"ss:math-grade-1": {"docs/courses/math-grade-1/scope-and-sequence.md": "5e21b43ee7daded8", "data/plans/math-grade-1/days.csv": "8ab9dc190cb0f9c0"}, "unit:math-grade-1:2": {"docs/courses/math-grade-1/s02.md": "82c4d3efeeeef3aa"}, "unit:math-grade-1:3": {"docs/courses/math-grade-1/s03.md": "e734013e7759a21c"}, "unit:math-grade-1:5": {"docs/courses/math-grade-1/s05.md": "491d43bffa6f4fac"}, "unit:math-grade-1:6": {"docs/courses/math-grade-1/s06.md": "df5aaf900758167e"}, "unit:math-grade-1:7": {"docs/courses/math-grade-1/s07.md": "94bad879dbd708bb"}, "unit:math-grade-1:8": {"docs/courses/math-grade-1/s08.md": "d4787a62798e956c"}} -->
