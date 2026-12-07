STATUS: PASS
RIPPLE: yes
# Delta fix and read: science-grade-7 layer-above notes from the unit reads
## Changed
1. Day 126 note uses all 50 minutes for assessment (35 written + 15 spoken), leaving no time for the goal's consensus-model revision. Verdict: real fault (the goal, "revise the consensus model", had no minutes). Fixed in the note, not the goal. data/plans/science-grade-7/days.csv:127 (note), sentence now: "Class of 30: ten minutes revising the consensus model and 25 minutes independent written/diagram evidence, then 15 minutes of spoken arguments, ten groups of three at 90 seconds each, 30 seconds per student; teacher keeps a named MS-LS2-4 oral record once while others independently annotate evidence." The order of the first two blocks is left open so it agrees with s05.md, which runs the ten consensus minutes before the 25 written. Copy updated word for word in docs/courses/science-grade-7/s05.md:234 (Day list).
2. Days 134 and 135: the supplies leave out the balance, but the evaporation comparison is read by mass. Verdict: real fault. data/plans/science-grade-7/days.csv:135 and :136 (supplies), now: "plastic cups of water; tray; lamp; thermometer; the room balance from unit 1 (teacher demonstration); printed evaporation records (no-kit)". Scope tools table, docs/courses/science-grade-7/scope-and-sequence.md:175 (unit 6 row), now: "One teacher lamp allowance **20**, only if absent; reuse thermometer/tray/cups and unit 1's balance". The unit 2 row already reuses "unit 1's balance", so this adds no cost. The s06.md Day list has no supplies column, so it holds no copy to update.
## Not changed
- s05.md:86 still reads "E4, 35 written and 15 spoken minutes". That is the unit plan's own assessment table, not a copy of days.csv, so it is outside this job. s05.md:98 already gives the split as 10 consensus + 25 written + 15 spoken, which agrees with the new note.
## For the owner
none
## For the layers below
- The day 126 page, when written, must keep 10 consensus + 25 written + 15 spoken. No u05 section plans or day pages exist yet.
- The day 134 and 135 pages carry the balance as a teacher demonstration. No u06 section plans or day pages exist yet.
## Checks
- frame.py check: science-grade-7 0 failures (all frames 0).
- sequence.py check science-grade-7: 0 failures (one existing note, day 139).
- unitplan.py check science-grade-7: all PASS.
- gate.py --course science-grade-7: 0 failing findings, 0 new note lines, 0 new orphans against baseline, not blocking.
## Files changed
data/plans/science-grade-7/days.csv
docs/courses/science-grade-7/scope-and-sequence.md
docs/courses/science-grade-7/s05.md

<!-- read-kind delta -->
<!-- read-hashes {"ss:science-grade-7": {"docs/courses/science-grade-7/scope-and-sequence.md": "14161ad9f29dbcbe", "data/plans/science-grade-7/days.csv": "edc0868db8d18bfe"}, "unit:science-grade-7:5": {"docs/courses/science-grade-7/s05.md": "e1cd6512fda34fab"}} -->
