STATUS: PASS
RIPPLE: yes
# Delta fix and read: science-grade-3 layer-above notes from the unit reads
## Changed
none
## Not changed
1. Flamingo case missing from day 50 (s03). Real fault. The frame's unit 3 row (frame.md:137) lists "flamingos fed less shrimp turning paler" among the environment cases, and the frame and scope course check 2 (frame.md:147, scope:163) test "unit 3 day 50 flamingos". But the days.csv day 50 note leaves it out. Frame and scope are right. Fix in days.csv day 50 note: "Cases: water-stunted plant, dog diet and exercise, flamingos fed less shrimp turning paler, arctic fox fur color and season, and a dog learning a response to a new cue from its surroundings." The same wording would also go in the s03.md:188 Day list copy. Applied to days.csv, then reverted: the gate failed with "day 50 changed upstream ... since its read mark of 2026-12-06". The s03 copy was left matching days.csv.
2. Day 52 mint cuttings (s03, optional). Real fault: the frame (unit 3 row) bases plant inherited likeness on "an identified parent plant and seedlings grown from its seeds", and cuttings are not offspring. The fix would be in the days.csv day 52 exit ("s03-X52: mint seedlings grown from parent M's seeds, an environmental effect and an inherited likeness"). Not applied: every days.csv change to a day that has a day file and a read mark fails the gate (as with day 50), and the unit plan's day 52 exit item (s03.md:98) is its own text, not a copy, so this job may not change it.
3. Day 119 Tucson data both invented and real (s06). Real fault. The progression row s3-weather-data (science.csv:47) says "Supply seasonal or monthly temperature averages from complete dated station records". The frame (frame.md:148) and scope (scope:164, :205) speak of new dated, located Tucson records. So the days.csv note ("from located public weather records") is the true one, and the "opens" cell ("the Tucson numbers are invented for practice") is the untrue one. The written source card courses/science-grade-3/u06-4/cards-check-118-119.md and d119.md also call the numbers made up. The fix is in days.csv opens and the day, so it was not applied, for the same gate reason.
4. sk-weather-watch on day 1 (s01, optional). Real fault, but in days.csv. The frame (frame.md:15) puts only pushes and prediction in day 1's readiness, and frame.md:92 gives sk-weather-watch a unit 6 retrieval task. The scope row (scope:28, routine established day 2, retrieved day 98) agrees with the frame. The days.csv day 1 note adds "and sk-weather-watch (last used grade 1)" to readiness. Fix: drop that phrase from days.csv day 1. Not applied (gate, as above).
- Not in this job's notes: the s01 report's question of which cost figure binds (scope:176 vs the frame's ceiling), and 3 existing baseline lint lines for UK spelling ("centimetres" in the s01 and s03 renders, which come from progression rows, and "colour" in u04-2). Left as they were.
## For the owner
none
## For the layers below
- Day 50: apply the days.csv note above and copy it word for word into docs/courses/science-grade-3/s03.md:188. Teach the flamingo diet case in u03-3 and courses/science-grade-3/u03-3/d050.md, then re-read day 50.
- Day 52: change the exit to seedlings grown from parent M's seeds in days.csv, the unit plan's day 52 exit item (s03.md:98) and the day 52 exit card, then re-read the unit plan and day 52.
- Day 119: set days.csv opens to say the Tucson numbers come from dated public station records. Replace the cards-check-118-119 Tucson source card with real dated station averages (and the d119.md lines "Say the numbers are made up"). Then re-read day 119.
- Day 1: remove "and sk-weather-watch (last used grade 1)" from the days.csv day 1 note and its readiness item in d001.md, then re-read day 1.
## Checks
No file is changed, so the course is as it was at the baseline.
- python -X utf8 scripts/frame.py check: 0 failures.
- python -X utf8 scripts/sequence.py check science-grade-3: not rerun (no change).
- python -X utf8 scripts/unitplan.py check science-grade-3: not rerun (no change).
- python -X utf8 scripts/gate.py --course science-grade-3: baseline (3 existing UK-spelling lint lines). With the day 50 edit it showed 1 new failure (day 50 changed upstream), so the edit was reverted.
## Files changed
none

## Ripple follow-up
- Day 50: the days.csv note now has the flamingo case, copied word for word into s03.md row 50. d050.md and u03-3.md teach it in 2 minutes within the 16-minute cases part. Re-read PASS, mark restamped.
- Day 52: the exit now uses mint seedlings grown from parent M's seeds. Changed in days.csv, s03.md (day 52 exit item), u03-3.md, cards-exits-47-52.md, items.csv s03-X52 and s03-X52b, wrongs.csv and ledger.csv. Re-read PASS, mark restamped.
- Day 1: sk-weather-watch was dropped from the days.csv note and its copy in s01.md:156. d001 readiness now asks s01-R1 and s01-R2, 4 minutes each. The ripple was carried through readiness.md, s01.md field 4, u01-1.md, d002.md (slot 3, weather, is now whole class) and handbacks.csv. Re-read PASS, mark restamped. Item s01-R3 is now unused but still in items.csv: retiring it needs `ids.py retire`, which writes the shared data/ids-retired.csv, outside this job's files.
- Day 119: RED, for the day layer. Real temperatures and rainy days were found, but no sourced seasonal wind direction. Replacing the numbers rewrites all seven item keys, so it needs new pieces. See /tmp/sci-above/science-grade-3-ripple.md.
- Checks: frame.py check 0 failures; sequence.py check 0 failures, with a rule-2 note "unit 1: sk-weather-watch (last used grade 1)" that the frame's choice overrides (frame.md:15 and :92); unitplan.py check all PASS; gate.py 0 failing findings, 0 new orphans, no changed-upstream line for days 1, 50 or 52.

<!-- read-kind delta -->
<!-- read-hashes {"ss:science-grade-3": {"docs/courses/science-grade-3/scope-and-sequence.md": "eaca2df86119fdb4", "data/plans/science-grade-3/days.csv": "7a19215439f214da"}, "unit:science-grade-3:1": {"docs/courses/science-grade-3/s01.md": "d3e2589eeb789cb7"}, "unit:science-grade-3:3": {"docs/courses/science-grade-3/s03.md": "988e0ae8d45530b7"}} -->
