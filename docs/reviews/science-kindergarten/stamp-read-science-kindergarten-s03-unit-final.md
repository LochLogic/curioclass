STATUS: PASS
Line: unit science-kindergarten 03 (trusted final read)

Read cold: docs/courses/science-kindergarten/s03.md in full (with its data facts rendered by plan_facts.py), against the frame's unit 3 row, models carried (cause-effect, data-graph, design-cycle), seams, mid-year check and math bridge; the scope and sequence's unit 3 section, course-level checks and coverage tables; days.csv rows 20 to 28 (and 29 to 31 where they carry unit 3 records); the sk-define-problem and sk-ramp-design progression rows; K-2-ETS1-1 and K-PS2-2 in ngss-pes.txt and ngss-pe-dimensions.csv; the science rubric and lens. Days, sections, kinds, codes, assessed days, minutes (day 27: 6 x 4 + 6 = 30, P1 2 + P2 2; day 28: 6 x 3 + 2 + 10 = 30, M1 1.25 + M2 0.75 + M3 1; the 20-minute route sums to 20 on each of days 24, 25, 27, 28) and points (6 + 6) agree with the layers above. The design storyline is sound: problem first (days 20, 21, 25), then build, test and revise toward the tower, with an unseen delivery-lane-and-bay case for transfer. As found it had two FIRM faults. M1, the day 28 speed judgment, used one ball pushed gently and then harder in turn, judged from memory. The frame, the sk-ramp-design row, the math bridge and the plan's own line 25 instead require two matched balls released together, recording which pulls ahead over the same stretch, with the child stating each trial's goal. The day 23 ball control was also weaker than the frame's size check. Both were fixed in s03.md.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s03.md:64, 76, 58, 143 | FIRM | contradicts frame, progression row and itself | M1 judged speed from a teacher's gentle push followed later by the child's harder push on one lane. The frame says "For speed, use the record of the two balls over the same stretch" and "each child states the goal for each trial"; sk-ramp-design says "release two balls together at a common start and watch which moves ahead"; the plan's line 25 says "Judge speed by watching two pushes side by side" | M1 now has the child say the goal, then push one ball harder while the teacher pushes a matched ball gently, released together in two parallel lanes, and mark which pulled ahead or whether they stayed together. The M1 sample row matches. The protocol (line 58) and the day 27 materials row add the parallel speed lane. M2 also opens with the child saying where the ball should go (done) |
| s03.md:139 | FIRM | safety control weaker than frame | Day 23 control "too large to mouth" is not the course size check the frame and progression row set ("larger than a child's fist", intact, soft, no detachable part) | Now: "Both balls pass the course size check: intact, soft and larger than a child's fist." (done) |
| s03.md:21 | SOFT | stray text | A headerless hand-written dimensions row for K-2-ETS1-1 duplicates the generated three-dimensions table, and K-PS2-2 has no matching row | Delete line 21 |
| s03.md:113-114 | SOFT | formatting | A blank line inside the error register splits off row F, which then renders without a header | Remove the blank line |
| s03.md:141, 152 | SOFT | disagreement with days.csv supplies | Day 25 uses Curio Class line drawings ("no photograph is needed"); days.csv day 25 supplies name "classroom problem photograph cards (no-kit)" | Either wording works; align on the next days.csv pass, or say "photograph or line-drawing cards" |
| s03.md:66 | SOFT | time | M3 gives one minute for five children each to point to both rows and give a reason | Note that children point concurrently and the teacher hears reasons in turn |
| s03.md:84 | SOFT | sequencing | In the 20-minute route, P1 and P2 evidence is collected on day 24, before day 25's second problem-definition lesson (the scope's window allows it) | Optional: name day 25's problem work as practice only |

Counts: 2 FIRM, 5 SOFT.

For the layer above: none (the day 25 photograph-card wording in days.csv supplies is a SOFT alignment, not a fault).
For the layers below:
- u03-2.md day 28 and items s03-M1 need the two-ball, two-lane speed trial and the child's spoken goal for each trial now set in the plan. The day 28 by_hand cell in days.csv ("pushing gently and harder and marking each start") should also read as a paired release.
- Day 27 and day 28 station set-up (sections and days) needs the parallel speed lane beside the delivery lane.

Checked:
- Header, sections, day span, school days, weeks, kinds against days.csv and scope.
- Codes per day; assessed days 27 (K-2-ETS1-1) and 28 (K-PS2-2); day 20 retrieval, no readiness check; records carried to days 29 to 31.
- Every K-2-ETS1-1 part (ask, observe, gather, define before solving, why understand first) in P1 and P2; every K-PS2-2 part (intended speed and direction judged from results, contact cause, no friction) in M1 to M3.
- Distance kept apart from speed throughout; collisions and falling targets on day 24; class room problem on day 25.
- Item, day and 20-minute route arithmetic; response 3 + 4 + 3 = 10.
- Error register A to F with one repair each, and the written captions.
- Safety: no marbles, ball size, floor-level ramps, books stacked low, targets falling away from hands and feet, goggles for everyone, door shown by the teacher only; cost $5 against scope; no tools; no-kit path labeled weaker.

Not checked: section plans, days, items.

The read found 2 FIRM. Fixed in the unit plan and re-checked:
1. s03.md M1 row and its sample (lines 64, 76), protocol line 58, day 27 materials row (line 143), M2 prompt (line 65): the speed judgment now uses two matched balls released together in parallel lanes, and each trial opens with the child's goal.
2. s03.md line 139: the day 23 ball control now states the course size check (intact, soft, larger than a child's fist).
unitplan.py check: 0 failures on s03.md. Result after fixes: PASS.

<!-- read-hashes {"unit:science-kindergarten:3": {"docs/courses/science-kindergarten/s03.md": "eff2be9a60480fcf"}} -->
