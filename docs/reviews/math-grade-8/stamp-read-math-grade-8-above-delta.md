STATUS: PASS
<!-- read-kind delta -->
RIPPLE: yes
# Delta fix and read: math-grade-8 layer-above notes from the unit reads
## Changed
1. s03: the Shorter path fold-in row for day 53 gives "written peer feedback against the supplied key" before the retained P1's first score on day 54. Students could copy the key into the scored revision. The day 90 row already says "against the criteria". Verdict: real fault (evidence validity). docs/courses/math-grade-8/scope-and-sequence.md:143 now reads: "four minutes of written peer feedback against the criteria". No unit plan copies the row.
2. s07: signed and rational bases ((-2)^3, (3/5)^-2) start on day 123, and the scope's own day 124 fold-in moves "the rational-base/sign contrast" into day 123. Yet the register retrieved m7-rational-multiply-divide only on day 128. The frame does not literally say "for negative exponents": that wording is the plan's handoff line. Still, the gap is real, and the fix is pedagogically right. Verdict: real fault. Changes:
   - data/plans/math-grade-8/days.csv:124 (day 123): skills "m8-integer-exponents; m7-rational-multiply-divide". The note adds "Retrieve m7-rational-multiply-divide before signed and rational bases." The focus allocation goes from 50 to 45, following the course rule (day 128, 138 and 150 likewise deduct a grade 7 retrieval).
   - scope-and-sequence.md:33: "Retrieve on day 123 before signed and rational bases, and again on day 128 before scientific-notation operations".
   - scope-and-sequence.md:106: "Retrieve grade 7 signed multiplication/division on day 123 before signed and rational bases and again on day 128."
   - scope-and-sequence.md:44: "4,940 of 6,150 minutes (80.33 percent)". Recomputed from all day notes: 4,940 / 6,150.
   - Copies in docs/courses/math-grade-8/s07.md:163 (Day list day 123 note, word for word) and s07.md:40: "Recorded major time is 790 of 800 instructional minutes, 98.75 percent;". This figure restates the days.csv sum, so it would be false if left.
3. s08 (day 156 vs scope): the scope said day 156 has "short prompts on ... both proof directions". days.csv day 156 says "theorem and converse from days 144 and 148", and days 144 and 148 retain those products for the unit assessment. Verdict: real fault (the scope sentence read as if both directions came only from fresh prompts). docs/courses/math-grade-8/scope-and-sequence.md:114 now reads: "both proof directions beside the retained day 144 proof and day 148 converse explanation". This agrees with days.csv and the evidence rule at scope line 46, and it still allows the plan's short F4 prompt.
## Not changed
- s01, s02, s04, s05, s06: "For the layer above: none". The s06 note on day 99 (8.F.A.3 before day 100) was filed for the layers below and needs no change above, since 8.F.A.3 is a shared code that unit 6 completes.
## For the owner
none
## For the layers below
- None below the unit plans. One unit-plan note (no edit made, since it is outside a copy): s08.md line 74 calls the day 144, 148 and 155 products "formative" and "contributes no points". days.csv and the scope now plainly retain them as end-of-unit evidence. The next touch of s08.md should call them retained parts of the day 156 record, scored once, as the s08 reader's SOFT suggests.
## Checks
- frame.py check: 0 failures.
- sequence.py check math-grade-8: 0 failures (existing notes only).
- unitplan.py check math-grade-8: every plan PASS.
- gate.py --course math-grade-8: 0 failing findings, 0 new note lines, 0 new orphans, not blocking.
## Files changed
/home/user/curioclass/data/plans/math-grade-8/days.csv
/home/user/curioclass/docs/courses/math-grade-8/scope-and-sequence.md
/home/user/curioclass/docs/courses/math-grade-8/s07.md

<!-- read-hashes {"ss:math-grade-8": {"docs/courses/math-grade-8/scope-and-sequence.md": "3a3a4f3565dae394", "data/plans/math-grade-8/days.csv": "8be28a1c16253ea7"}, "unit:math-grade-8:1": {"docs/courses/math-grade-8/s01.md": "bd7132f68ec89e21"}, "unit:math-grade-8:2": {"docs/courses/math-grade-8/s02.md": "e8ca3f2ecfef2e6b"}, "unit:math-grade-8:3": {"docs/courses/math-grade-8/s03.md": "2539404844fabf38"}, "unit:math-grade-8:4": {"docs/courses/math-grade-8/s04.md": "33f795260662265e"}, "unit:math-grade-8:6": {"docs/courses/math-grade-8/s06.md": "c234674b20ce03a5"}, "unit:math-grade-8:7": {"docs/courses/math-grade-8/s07.md": "bfdefc05f0e2bb27"}, "unit:math-grade-8:8": {"docs/courses/math-grade-8/s08.md": "08b92820e919d57f"}} -->
