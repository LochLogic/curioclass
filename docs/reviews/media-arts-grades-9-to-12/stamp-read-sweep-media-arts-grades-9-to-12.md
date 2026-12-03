STATUS: PASS
Line: scope media-arts-grades-9-to-12

Contributor read and sweep of `docs/courses/media-arts-grades-9-to-12/frame.md` after fixing the FIRM finding and both SOFT notes from `stamp-read-scope-media-arts-grades-9-to-12.md` (#257) and checking all five items of the issue #387 frame checklist under the layers-align-up rubric.

Fixes applied to `frame.md`:
- Unit 5 (`frame.md:316`): updated End-of-unit evidence from "(two check days, the two screenings)" to "(three check days: the two screenings and the written day)" and placed the `MA:Cn10.1.Ib` written account on the third check day, matching `frame.md:124` ("A sitting and a screening never share a day").
- Header note (`frame.md:3`) and For the lead item 7 (`frame.md:403`): updated pre-scope wording and noted that `STANDARD.md` 3.4's media arts row is settled for K to 8.

Checklist (item by item):
1. **Cn10 in the frame.** Holds. Every unit with `Cn10` or personal-life/identity tasks (units 2, 5, 10, 12, 15, 16, 18) offers a public or invented option marked the same (including unit 10's introspection tasks), and the 18+ self-consent and leave-out rules are stated in `frame.md:152-163,330`.
2. **The frame agrees with itself and its progression.** Holds. All 28 progression skills (`ma-g9-*`, `ma-g10-*`, `ma-g11-*`, `ma-g12-*`) and all 54 NCAS Media Arts high school ids (18 per level across Levels 1 to 3, plus 11 Level 3 ids re-assessed in Level 4) are placed across 19 units (640 days: 160 per level, named by level, never grade). Short-path counts (80 days per level), mid-unit checkpoints on units over 25 days, evidence days and check weeks agree across prose and tables.
3. **Once-a-week rules.** Not applicable (high school daily course with an 80-day half-year Short path).
4. **Day numbers in prose.** Holds. All course day numbers named in `frame.md` (Seams and Course-level checks) match the unit ranges and `days.csv`.
5. **Facts about works.** Holds. No museum object URLs appear in `frame.md`; works are public domain, free-to-stream agency links or described for unit-plan confirmation.

For the lower layers (for the scope and sequence read once the frame is green):
- `data/plans/media-arts-grades-9-to-12/days.csv` day 289 (unit 10, `MA:Cn10.1.IIa` mid-unit checkpoint): note the public or invented option marked the same beside introspection, matching `frame.md:321`.

Checks: `scripts/gate.py --course media-arts-grades-9-to-12` (0 new failures), `scripts/check_safety.py`, `scripts/stale.py check` and `scripts/frame.py calendar` all clean.

<!-- read-hashes {"frame:media-arts-grades-9-to-12": {"docs/courses/media-arts-grades-9-to-12/frame.md": "9edaa0503e4de046"}} -->
