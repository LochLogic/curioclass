STATUS: PASS
Line: delta for ss career-pathways-grades-9-to-12 (layer-above fix from the unit plan lead reads)

Why: the unit 2 lead read (2026-12-10) found the Education teaching task (each student plans and teaches a 15-minute lesson to a small group, with before and after checks, compared and revised; cte.csv row g10-sub-education-teaching) cannot fit one 45-minute field session: ten trios need 3 x 15 = 45 minutes for the turns alone.

## Changes
- scope-and-sequence.md, unit 2 slot table, Education row: teaching | education leadership | early childhood | early childhood | learner support | learner support -> teaching | teaching | education leadership | early childhood | learner support | learner support. Marketing already runs one sub-cluster over two sessions, so the table keeps its pattern.
- days.csv days 15, 24, 33 (slot 2): Education skill g10-sub-education-ed-leadership -> g10-sub-education-teaching, code -> the same ~CTE.Career Clusters.Education.Teaching, Training & Facilitation code day 14 uses, note: the teaching session continues (remaining lesson turns, before and after checks compared, lesson revised).
- days.csv days 16, 25, 34 (slot 3): Education skill early-childhood -> ed-leadership with its existing code, its display-reading note moved with it, and a line that the block's failed first try falls on the leadership task where Education is the cluster.
- days 17, 26, 35 unchanged (early childhood keeps practice 8). Early childhood now has one session per block instead of two; its row asks for one field task, which fits.
- s02.md: the six Day list rows recopied word for word; field 8 shows the teaching task over 45 + 45 minutes.
No skill or code is new; every id is one the file already used. days.csv parses (11 cells per row); unitplan.py check: 0 failures on all 6 units.

RIPPLE: yes, unit 2 only (filed with its lead read). No other unit plan copies days 15-17, 24-26 or 33-35; sections and days are not written yet.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| none | | | | |

Counts: 0 FIRM, 0 SOFT.

<!-- read-hashes {"ss:career-pathways-grades-9-to-12": {"data/plans/career-pathways-grades-9-to-12/days.csv": "57723dc41e8cf20d", "docs/courses/career-pathways-grades-9-to-12/scope-and-sequence.md": "cb74e046d38af8b5"}} -->
<!-- read-kind delta -->
