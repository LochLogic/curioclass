STATUS: PASS
RIPPLE: yes
# Delta fix and read: science-grade-1 layer-above notes from the unit reads
## Changed
1. Day 60 check_min (34 minutes, split unlike the scope). Real fault. The frame and scope gave only the generic 3/18/6/3 observation budget (with day 21 as the one exception), while day 60 has a plant prompt and source showing, and the green unit plan s07 times it 2 + 3 + 18 + 5 + 2 = 30. Frame and scope now name day 60's split as a second exception:
   - docs/courses/science-grade-1/frame.md:153-154: "Day 60 instead has 2 minutes to launch, 3 to read and show the sources, six 3-minute turns, 5 for the plant prompt and 2 to collect."
   - docs/courses/science-grade-1/scope-and-sequence.md:11 (added after the day 21 sentence): "Day 60 has 2 minutes to launch, 3 to read and show the sources, six 3-minute group turns, 5 for the plant prompt and 2 to collect."
   The days.csv half of this fix was reverted (see For the layers below).
2. Plant-pair interim (s03, s07). Real fault: the frame asked for documented real plant pairs in units 3 and 7 while the scope uses an invented, captioned plant master until Curio Class's own dated record exists.
   - docs/courses/science-grade-1/frame.md:134 (unit 3 row, after "or dated photographs documenting that relationship."): "Until Curio Class grows and photographs its own dated plant record, an invented diagram whose caption gives the parentage stands in for the plant pair, labeled invented for practice; animal pairs are real, credited photographs now (owner decision, 2026-12)."
   - docs/courses/science-grade-1/frame.md:138 (unit 7 row): "Reuse a documented plant pair from unit 3." became "Reuse unit 3's plant pair (its invented, captioned master until Curio Class's own dated plant record exists)."
   Progression row s1-like-parents (data/progressions/science.csv:20) not changed: its NOTES state the requirement but do not contradict an interim, so no notes-only change was needed.
3. Hanging tray vs box drum (s04). Real fault: the frame's unit 4 teaching comparison named a hanging tray; the scope and days.csv teach a box drum on day 31, and the tray is the mid-year check case (day 36).
   - docs/courses/science-grade-1/frame.md:135: "then a gently tapped hanging tray with the same tray stilled." became "then a gently tapped box drum with the same drum stilled (a hanging tray, tapped and stilled, is the fresh case in the mid-year check)."
4. US spelling: docs/courses/science-grade-1/scope-and-sequence.md:166 "No specialised kit" became "No specialized kit".
No unit plan copied any changed text (checked s04, s05, s07 and the u-files), so no unit plan was edited.
## Not changed
- Day 46 check_min (s05). Real fault: days.csv "Launch 2; Picture plans 4; Group turns 18; Records 4; Clean-up 2" differs from the frame (frame.md:150-151) and scope (scope:11) 3/18/6/3 budget, which the unit plan follows. The frame and scope are right, so the fix is days.csv only: check_min "Launch 3; Group turns 18; Records 6; Clean-up 3". Applied, then reverted: the gate failed courses/science-grade-1/u05-2/d046.md ("the parts run [2, 4, 18, 4, 2] min; days.csv check_min says [3, 18, 6, 3]").
- Day 60 check_min, days.csv half: "Launch 2; Read and show 3; Group turns 18; Plant case 5; Collect 2" applied, then reverted: the gate failed courses/science-grade-1/u07-1/d060.md (parts run [1, 2, 3, 19, 3, 4, 2]).
- Frame unit 3's animal teaching cases ("photograph sets of a dog and her puppies, a cat and kittens, a duck and ducklings") vs the scope's drawn dog and cat teaching cases plus one photograph (s03 report). This wasn't in this job's notes, and fixing it would change unit plan content, not just copies. Left as it was; see For the owner.
- "unlabelled" (UK) in scope:156 and :168 and days.csv day 36. Out of scope here: no note named it, and the days.csv copy would ripple to day 36.
## For the owner
- The plant interim leaves progression row s1-like-parents' requirement ("documented by labels or dated photographs") unmet until Curio Class's grown plant record exists. The frame now names the interim as your 2026-12 decision. The row itself is unchanged.
- Your decision says "real animal photos now", but the scope and unit 3 teach with drawn dog and cat cases plus one real photograph (the day 26 and day 36 cases are photographs). Choose whether the teaching cases must also be real photographs (scope, days 23 to 25 and s03 would change) or whether the frame's "photograph sets" wording should loosen.
## For the layers below
- data/plans/science-grade-1/days.csv day 46 check_min: set to "Launch 3; Group turns 18; Records 6; Clean-up 3", together with courses/science-grade-1/u05-2/d046.md's part timings (and section plan u05-2 if it times day 46), then re-read day 46.
- data/plans/science-grade-1/days.csv day 60 check_min: set to "Launch 2; Read and show 3; Group turns 18; Plant case 5; Collect 2", together with courses/science-grade-1/u07-1/d060.md's part timings (and section plan u07-1), then re-read day 60.
## Checks
- python -X utf8 scripts/frame.py check: 0 failures (science-grade-1: 8 units, 68 days).
- python -X utf8 scripts/sequence.py check science-grade-1: 0 failures.
- python -X utf8 scripts/unitplan.py check science-grade-1: all PASS, 0 FAIL.
- python -X utf8 scripts/gate.py --course science-grade-1: 0 failing findings, 0 new lines against the baseline (after the two days.csv reverts; with them it showed 2 new lesson failures).
## Files changed
docs/courses/science-grade-1/frame.md
docs/courses/science-grade-1/scope-and-sequence.md

## Ripple follow-up
- data/plans/science-grade-1/days.csv day 46 check_min is now "Launch 3; Group turns 18; Records 6; Clean-up 3". d046.md and u05-2.md day 46 are retimed to match.
- Day 60 check_min is now "Launch 2; Read and show 3; Group turns 18; Plant case 5; Collect 2". d060.md and u07-1.md day 60 are retimed to match.
- Both days were re-read (PASS) and their marks restamped (2026-12-07, signed-off kept). Log: /tmp/sci-above/science-grade-1-ripple.md.
- Checks: frame.py check 0 failures; sequence.py check 0 failures; unitplan.py check all PASS; gate.py 0 failing findings, 0 new orphans. The two baselined changed-upstream lines for days 46 and 60 are now fixed.
- The owner items above (the plant interim, the animal photograph sets) still stand. They are owner decisions, not faults.

<!-- read-kind delta -->
<!-- read-hashes {"frame:science-grade-1": {"docs/courses/science-grade-1/frame.md": "1c40856710c94649"}, "ss:science-grade-1": {"docs/courses/science-grade-1/scope-and-sequence.md": "a541e48c48850ac5", "data/plans/science-grade-1/days.csv": "f33e9355a8103620"}} -->
