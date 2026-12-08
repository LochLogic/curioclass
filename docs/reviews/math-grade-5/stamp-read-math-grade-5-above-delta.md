STATUS: PASS
<!-- read-kind delta -->
RIPPLE: yes
# Delta fix and read: math-grade-5 layer-above notes from the unit reads
## Changed
1. s03: day 38's kind is Fluency, but its goal is "Generalize fraction multiplication from repeated partitioning while preserving the referent whole" (new MP8 generalization of the product rule, 5.NF.B.4a). Verdict: real fault. data/plans/math-grade-5/days.csv:39, kind: "Understanding". The scope and frame hold no unit 3 kind or rigor count, so the rigor split exists only in the unit plan, where it copies the days.csv counts. Copies updated:
   - docs/courses/math-grade-5/s03.md:5: "Days by kind: understanding 16, fluency 0, application 2, check 1, respond 1."
   - docs/courses/math-grade-5/s03.md:24: "understanding 960 minutes (88.9 percent), fluency 0, application 120 (11.1 percent). No owned standard prescribes fluency. Day 38 generalizes the product rule from repeated partitions." This replaces the old sentence that justified Fluency.
   - docs/courses/math-grade-5/s03.md:189 (Day list): "| 38 | 38 | Understanding | ..."
   The frame's only required fluency is 5.NBT.B.5 in unit 5, so a unit with no fluency day is sound.
2. s04 (optional): add area-model to the tools of days 49 and 50. Verdict: real gap, small and clearly right. The frame's models carry area-model into unit 4, and the plan keeps all three models. data/plans/math-grade-5/days.csv:50 and :51, tools: "tape-diagram; number-line; area-model".
## Not changed
- s01, s02, s05, s06, s07, s08, s09, s10: "For the layer above: none". The SOFT notes in the s08 and s10 tables need no change above: coverage holds, and those choices belong to the plans.
## For the owner
none
## For the layers below
none new from this pass.
## Checks
- frame.py check: 0 failures.
- sequence.py check math-grade-5: 0 failures.
- unitplan.py check math-grade-5: every plan PASS.
- gate.py --course math-grade-5: 0 failing findings, 0 new note lines, 0 new orphans, not blocking.
## Files changed
/home/user/curioclass/data/plans/math-grade-5/days.csv
/home/user/curioclass/docs/courses/math-grade-5/s03.md

<!-- read-hashes {"ss:math-grade-5": {"docs/courses/math-grade-5/scope-and-sequence.md": "e40cf253ff6f273f", "data/plans/math-grade-5/days.csv": "f7fdf4268d77c47c"}, "unit:math-grade-5:3": {"docs/courses/math-grade-5/s03.md": "8c6592b529f1ba6c"}, "unit:math-grade-5:5": {"docs/courses/math-grade-5/s05.md": "7f394e9fd45d55cc"}, "unit:math-grade-5:6": {"docs/courses/math-grade-5/s06.md": "1bf32162567b488b"}, "unit:math-grade-5:8": {"docs/courses/math-grade-5/s08.md": "3115caf440095090"}, "unit:math-grade-5:9": {"docs/courses/math-grade-5/s09.md": "2b19c85e8fce5fee"}, "unit:math-grade-5:10": {"docs/courses/math-grade-5/s10.md": "bab53a5326676277"}} -->
