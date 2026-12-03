STATUS: FAIL
Line: scope media-arts-grades-9-to-12
Read: docs/courses/media-arts-grades-9-to-12/frame.md, docs/courses/media-arts-grades-9-to-12/scope-and-sequence.md, data/plans/media-arts-grades-9-to-12/days.csv against data/plans/frames.csv, data/progressions/arts.csv, docs/agents/lenses/arts.md

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/media-arts-grades-9-to-12/frame.md:316 | FIRM | contradict | Unit 5's End-of-unit evidence line states "(two check days, the two screenings)" and puts the MA:Cn10.1.Ib written account "on the second check day", contradicting both frame.md:124 ("A sitting and a screening never share a day") and scope-and-sequence.md:104,387 and days.csv (days 150, 154, 155), which place the two screenings on days 150 and 154 and the written account on a third check day (day 155). | Update frame.md:316 to state "(three check days: the two screenings and the written day)" and place the MA:Cn10.1.Ib written account on the third check day, matching frame.md:124, scope-and-sequence.md:104,387, and days.csv days 150, 154, and 155. |
| docs/courses/media-arts-grades-9-to-12/frame.md:3 | SOFT | house-style | Pre-scope phrasing ("Draft frame... the scope and sequence sets the days later") remains after scope-and-sequence.md and days.csv were written. | Update the header note on the next edit. |
| docs/courses/media-arts-grades-9-to-12/frame.md:403 | SOFT | stale-note | For the lead item 7 says "STANDARD.md 3.4's media arts row is pending for K to 8", which is already recorded in docs/courses/arts/STANDARD.md 3.4. | Update item 7 on the next edit to note K to 8 is settled in STANDARD.md 3.4 and only the high school row remains open. |

Counts: 1 FIRM, 2 SOFT.

Checked:
- `docs/courses/media-arts-grades-9-to-12/frame.md` (409 lines), `docs/courses/media-arts-grades-9-to-12/scope-and-sequence.md` (392 lines), and `data/plans/media-arts-grades-9-to-12/days.csv` (640 day rows, 4 levels x 160 days, 0 gaps).
- Progression alignment: all 28 skills (`ma-g9-*`, `ma-g10-*`, `ma-g11-*`, `ma-g12-*`) and all 54 NCAS Media Arts high school standards (18 per level across Levels 1 to 3, plus 11 Level 3 ids re-assessed in Level 4) are placed across units 1 to 19 in `frame.md`, `scope-and-sequence.md`, and `days.csv`; levels are named by level, never grade.
- Unit day counts (Level 1: 12, 30, 34, 38, 40; Levels 2 and 3: 6, 32, 38, 38, 40; Level 4: 48, 28, 40, 38; plus 2 mid-year and 4 year-end course-level days per level), 80-day short path counts, and mid-unit assessments on all units over 25 days: consistent across all three files.
- `Cn10` invented or public option rule (`docs/agents/lenses/arts.md`) and 18+ consent rule (`AGENTS.md`): verified across units 2, 5, 10, 12, 15, 16, and 18; student 18+ self-consent and leave-out rules stated in `frame.md:152-163,330`.
- Safety, sensitivity, paper path, and ordinary room: full paper path with no student accounts, flash checks on studied works, filming restrictions, and sensitivity reads named for every cultural and hard-history setting.
- Calendar, staleness, and safety: `scripts/stale.py check`, `scripts/frame.py calendar`, and `scripts/check_safety.py` report 0 errors. House style: 0 em dashes, 0 "Curio" alone, 0 UK spellings, 0 product or company names.

Not checked:
- External source URLs and unit plans or day files (not yet written at Layer 2).

<!-- read-hashes {"frame:media-arts-grades-9-to-12": {"docs/courses/media-arts-grades-9-to-12/frame.md": "49fa3ceb065697f3"}, "ss:media-arts-grades-9-to-12": {"data/plans/media-arts-grades-9-to-12/days.csv": "c1c3b48c18326293", "docs/courses/media-arts-grades-9-to-12/scope-and-sequence.md": "81cef706e2678387"}} -->
