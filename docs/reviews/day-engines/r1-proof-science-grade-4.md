# Proof: science-grade-4, investigation run d042 to d044

## Days
- d042 (engage, `run:` header): Warm-up 5, Launch 4 (`Show: fingers`), Together 6 (`Show: mark the page`), Groups 12 (tub views), On your own 8, Exit ticket 5, Clean-up 5. The exit now comes before Clean-up.
- d043 (explore): the 15-minute older-row response is gone. Readiness 1 is now the 5-minute warm-up repair. Readiness 2 and the signal sketch go to the small group in On your own. Launch 5 (`Show: fingers`), Groups 12, On your own 13, Exit 5, Clean-up 5. The page is reordered to the teaching order.
- d044 (explain, `engine: explicit`): Warm-up 8 (error A), Teach 5 (rope), Together 8 (`Show: mark the page`), On your own 12 (error B small group), Partners 7, Exit 5.
- Plan u03-1.md is re-timed, with Run, Phase and Engine lines. handbacks.csv: 15 rows rerouted to warm-up or own, 1 B row added.

## Results
- dayshape --verbose lists none of the three plans or days.
- gate exits 0 with 0 new failing lines (37, the same as the baseline).

## Where the engine fought
1. `explicit` has no Clean-up slot. Science explain days with apparatus lose their required clean-up minutes. Day 44 works only because the rope is dry: it is coiled in Teach and goggles are cleaned after class. Suggestion: allow `Clean-up?` when explicit runs inside a run.
2. days.csv opens_min 25 (the scope's file, not edited) forced day 44's Warm-up to 8 and Partners to 7, both at the caps. Better: 5/6/9/15/5.
3. Day 42 follows a check day with no exit, so its small group comes from the Launch fingers.
4. Days 42 and 44 lost the plan's rotating six (no Share minutes on day 42; Partners on day 44).
5. Checker gaps: dayshape's warm-up floor is 2 minutes while ENGINES says 3. The run's 20% IW floor is not computed (by hand: 33/135, 24%). The "warm-up names no [[id]]" check passed by naming the sheet the warm-up uses, not by a new item row.

## Fit
- Prose: 667, 635 and 659 words (about 14 to 15 a minute).
- At home: 138, 143 and 128 words.
- Student page: 150, 115 and 70 words. Day 43's 13 solo minutes are light for ready children.

## Open
- Day 41's Tomorrow (not mine) still says "existing fifteen minutes".
- I aligned LOOK to POINT to match s03-P43-signal.
- I added `continues:` to days 43 and 44.
