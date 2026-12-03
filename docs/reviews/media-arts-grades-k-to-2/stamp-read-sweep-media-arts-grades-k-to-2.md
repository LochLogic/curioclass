STATUS: PASS
Line: scope media-arts-grades-k-to-2

Contributor read and sweep of `docs/courses/media-arts-grades-k-to-2/frame.md` after fixing the FIRM finding and SOFT notes from `stamp-read-scope-media-arts-grades-k-to-2.md` (#152) and checking all five items of the issue #387 frame checklist under the layers-align-up rubric.

Fixes applied to `frame.md`:
- Unit 8 (`frame.md:268`): added an invented, story-character or class-shared interest option marked the same beside the child's own interest in both the `MA:Cn10.1.1a` task and its end-of-unit evidence line.
- Header note (`frame.md:3`) and For the lead item 2 (`frame.md:335-338`): updated pre-scope wording and marked the weekly time figure recorded in `docs/courses/arts/STANDARD.md` 3.4.

Checklist (item by item):
1. **Cn10 in the frame.** Holds. Every place in `frame.md` that teaches or scores `MA:Cn10.1.Ka/Kb` (unit 4), `MA:Cn10.1.1a/1b` (unit 8) and `MA:Cn10.1.2a/2b` (unit 12) offers an invented, story-character or class-shared option marked the same.
2. **The frame agrees with itself and its progression.** Holds. All 24 progression skills (`ma-k-*`, `ma-g1-*`, `ma-g2-*`) and all 54 NCAS Media Arts grades K to 2 ids (18 per year) are owned across 12 units (192 days: 18, 22, 10, 10 per year plus 2 mid-year and 2 year-end course-level days). Once-a-week session counts (8, 9, 5, 6 every year plus 4 check and respond sessions = 32), evidence days and check weeks (mid-year week 21, year-end week 32; once-a-week year-end check week 31, respond week 32) agree across prose and tables.
3. **Once-a-week rules.** Holds. Every unit keeps demonstration, making with critique, revision, check and respond in order; screening units (4, 8, 12) keep six sessions with separate screening and talk check sessions.
4. **Day numbers in prose.** Holds. All course day numbers named in `frame.md` (Seams and Course-level checks) match the unit ranges and `days.csv`.
5. **Facts about works.** Holds. No museum object URLs appear in `frame.md`; works are public domain or described for unit-plan confirmation.

For the lower layers (for the scope and sequence read once the frame is green):
- `data/plans/media-arts-grades-k-to-2/days.csv` days 119 and 121 (unit 8, `MA:Cn10.1.1a`): add an invented, story-character or class-shared interest option beside the child's own interest, marked the same, to match `frame.md:268`.

Checks: `scripts/gate.py --course media-arts-grades-k-to-2` (0 new failures), `scripts/check_safety.py`, `scripts/stale.py check` and `scripts/frame.py calendar` all clean.

<!-- read-hashes {"frame:media-arts-grades-k-to-2": {"docs/courses/media-arts-grades-k-to-2/frame.md": "eb9db1998cda7bb8"}} -->
