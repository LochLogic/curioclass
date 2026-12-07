STATUS: PASS
RIPPLE: yes
# Delta fix and read: science-grade-2 layer-above notes from the unit reads
## Changed
none
## Not changed
1. Day 43 exit gives away day 46's butter case (s04). Real fault: data/plans/science-grade-2/days.csv day 43 exit "s04-X43: two series of three cards, corn kernel to popped to cooled and butter stick to melted to cooled; ..." uses butter, which day 46 assesses. The unit plan's goal map (s04.md:82) already says coconut oil. The frame (unit 4 row, frame.md:149) places no limit on exit picture cases, and no scope line names the day 43 exit, so the fix is in days.csv only: replace "butter stick to melted to cooled" with "coconut-oil jar to melted to cooled". Applied, then reverted: the gate failed index-reports with "day 43 changed upstream ... since its read mark of 2026-12-03; re-read the day against it". The written card courses/science-grade-2/u04-2/cards-exits-43-44.md (Series B and its key) also uses butter.
## For the owner
none
## For the layers below
- Apply the days.csv day 43 exit change above, and in the same change rewrite courses/science-grade-2/u04-2/cards-exits-43-44.md's s04-X43 Series B picture and key to a coconut-oil jar, melted, then cooled solid ("Series B, the coconut oil, ..."). Then re-read day 43.
## Checks
No file is changed, so the course is as it was at the baseline.
- python -X utf8 scripts/frame.py check: 0 failures.
- python -X utf8 scripts/sequence.py check science-grade-2: 0 failures.
- python -X utf8 scripts/unitplan.py check science-grade-2: 0 FAIL.
- python -X utf8 scripts/gate.py --course science-grade-2: nothing uncommitted, baseline unchanged (2 existing lines, "and use the same", in plan and lesson). With the day 43 edit it showed 1 new failure, so the edit was reverted.
## Files changed
none

## Ripple follow-up
- The days.csv day 43 exit now says "coconut-oil jar to melted to cooled". The same change went into cards-exits-43-44.md (Series B picture and key), items.csv s04-X43 (stem, answer, steps, samples; the exit renders from it) and u04-2.md line 70.
- Day 43 was re-read (PASS) and its mark restamped (2026-12-07, read kept). Log: /tmp/sci-above/science-grade-2-ripple.md.
- Checks: frame.py check 0 failures; sequence.py check 0 failures; unitplan.py check 0 FAIL; gate.py 0 failing findings, 0 new orphans, no changed-upstream line for day 43. The 2 baseline lines are unchanged.

<!-- read-kind delta -->
<!-- read-hashes {"ss:science-grade-2": {"docs/courses/science-grade-2/scope-and-sequence.md": "a348dcf7d1cd74e8", "data/plans/science-grade-2/days.csv": "c051800282ad4dda"}} -->
