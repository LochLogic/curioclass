# Job: fix the key-read faults for math-grade-1 units 2, 3 and 4 (one fix job, COURSE-RUN.md stage 5 step 3)

Repository /home/user/curioclass (cloud, Linux, `python -X utf8`). Never run git. Helper scripts only in /tmp/g1/keyfix-234/.
Read COURSE-RUN.md stage 5 (the key loop) first. Then read these blind key reports in full:
- docs/reviews/math-grade-1/answer-key-math-grade-1-u02-x33c-2026-12-14.md (s02-X33c)
- docs/reviews/math-grade-1/answer-key-math-grade-1-u03-2026-12-14.md (s03-P67, s03-S67-story, s03-X67)
- docs/reviews/math-grade-1/answer-key-math-grade-1-u04-2026-12-14.md (s04-X83b, s04-X88)

For each blocking item: fix it so a child given exactly what the day says and prints can produce what the key credits,
and the key marks right right and wrong wrong. Usually the smallest fix is in the spoken/printed ask (add the missing
"mark the one with no partner", "ring the number the sign points to", "ring ten loose ones", "one actor") on every copy
(`python -X utf8 scripts/itemcopy.py` finds every copy: items.csv stem, the day page read-aloud, the exit or piece page,
directions file _scratch/keyread/directions-math-grade-1-uNN.md); or the key or steps must stop demanding what is not
asked. Before changing what an item scores, quote its days.csv goal and the plan line; never make it test less (never
align down). s03-P67's total is scored twice with S67: decide which item owns it and say why. Also fix the small faults
the reports list when they are a stale copy or wrong key wording (s04-X83a same gap; s03-S63 box count; s03-N65 steps);
skip the rest with a reason.

All CSV edits through `scripts/rows.py upsert` (dry run first; full ids; raise `version` when a printed task or key
changes). Edit day pages only where the item is printed or read aloud; keep each part's minutes and the 900-word cap.
Also, in courses/math-grade-1/u06-1/d111.md, name "day 110's assessment" where it refers back to day 110 (the gate asks).

After: `python -X utf8 scripts/keypages.py build math-grade-1 <u>`, `scripts/printday.py check math-grade-1 <u>`,
`scripts/keyprep.py check math-grade-1 <u>` for 2, 3, 4; `python -X utf8 /tmp/m1/daycheck.py <sec>` for each touched
section; `python -X utf8 scripts/gate.py --course math-grade-1` (report new failing lines naming units 2-4 or day 111;
others are other agents'). Other agents are writing unit 7 days at the same time: touch only the files and rows named.

Last message under 200 words: per item, the fix (file, old to new); item ids whose printed task or key changed; small
faults skipped and why; check results.
