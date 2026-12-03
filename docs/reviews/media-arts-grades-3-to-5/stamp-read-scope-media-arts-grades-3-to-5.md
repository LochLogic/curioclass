STATUS: FAIL
Line: scope media-arts-grades-3-to-5
Read: docs/courses/media-arts-grades-3-to-5/frame.md, docs/courses/media-arts-grades-3-to-5/scope-and-sequence.md, data/plans/media-arts-grades-3-to-5/days.csv against data/plans/frames.csv, data/progressions/arts.csv, docs/agents/lenses/arts.md

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/media-arts-grades-3-to-5/frame.md:312,314,316 | FIRM | contradict | The Course-level checks table contradicts scope-and-sequence.md:260,262,264 and days.csv (days 63, 127, 191) on all three year-end checks: Year 3 (frame.md:312) lists "a fresh two-idea plan" and omits the invented online case on MA:Cn11.1.3a, whereas scope-and-sequence.md:260 and days.csv day 63 require "three ideas using at least two tools or materials" and "one invented online case sorted fair or unfair with a reason"; Year 4 (frame.md:314) omits "with one test named and the showing in mind" (scope-and-sequence.md:262, day 127); Year 5 (frame.md:316) asks only "what a new invented ad leaves out" for MA:Cn11.1.5a, whereas scope-and-sequence.md:264 and day 191 also require comparing its form to a trade card of the 1880s for a named community (public or invented). | Update frame.md:312, 314, and 316 so the Year 3, Year 4, and Year 5 year-end check descriptions match scope-and-sequence.md:260, 262, and 264 and days.csv days 63, 127, and 191. |
| docs/courses/media-arts-grades-3-to-5/frame.md:297 | FIRM | align | Unit 4's end-of-unit evidence for MA:Pr6.1.3b lists only "one result shared and one suggested improvement", omitting "one sentence describing the screening's experience" that scope-and-sequence.md:111 and days.csv day 61 require to assess all parts of MA:Pr6.1.3b; MA:Pr4.1.3 also omits naming the school-subject fact in the blended piece. | Update frame.md:297 so MA:Pr6.1.3b includes describing the screening's experience alongside one result shared and one improvement, and MA:Pr4.1.3 names the school-subject fact in the blended piece, matching scope-and-sequence.md:111 and days.csv days 60 and 61. |
| docs/courses/media-arts-grades-3-to-5/frame.md:3 | SOFT | house-style | Pre-scope phrasing ("Draft frame... the scope and sequence sets the days later") remains after scope-and-sequence.md and days.csv were written. | Update the header note on the next edit. |
| docs/courses/media-arts-grades-3-to-5/frame.md:377 | SOFT | stale-note | For the lead item 3 leaves recording the 3 to 5 media arts weekly time result in STANDARD.md 3.4 as open, apart from "the still-open middle school visual arts read"; both are already recorded in docs/courses/arts/STANDARD.md 3.4. | Mark item 3 settled on the next edit. |

Counts: 2 FIRM, 2 SOFT.

Checked:
- `docs/courses/media-arts-grades-3-to-5/frame.md` (388 lines), `docs/courses/media-arts-grades-3-to-5/scope-and-sequence.md` (321 lines), and `data/plans/media-arts-grades-3-to-5/days.csv` (192 day rows, 3 years x 64 days, 0 gaps).
- Progression alignment: all 24 skills (`ma-g3-*`, `ma-g4-*`, `ma-g5-*`) and all 54 NCAS Media Arts grades 3 to 5 standards (18 per grade) are owned across units 1 to 12 in `frame.md`, `scope-and-sequence.md`, and `days.csv`.
- Unit day counts (14, 18, 16, 12 in year 3; 14, 18, 14, 14 in year 4; 16, 18, 12, 14 in year 5; plus 2 mid-year and 2 year-end course-level days) and once-a-week session counts (7, 9, 6, 6; 7, 9, 6, 6; 8, 9, 5, 6): consistent across all three files.
- `Cn10` invented or public option rule (`docs/agents/lenses/arts.md`): verified in unit 4 (`MA:Cn10.1.3a`, invented or class-shared interest marked the same), unit 8 (`MA:Cn10.1.4a`, public or invented cultural knowledge marked the same), and unit 12 (`MA:Cn10.1.5a`, public or invented story marked the same).
- Cross-subject ELA lean (`ela:SL.3.1` in unit 3) and seams with K to 2 and 6 to 8: verified.
- Safety, sensitivity, paper path, and ordinary room: full paper path with no student accounts, invented online cases only, no filming without family consent, no flashing frames, blunt-tip scissors, non-toxic supplies, and sensitivity reads named for every cultural setting.
- Calendar, staleness, and safety: `scripts/stale.py check`, `scripts/frame.py calendar`, and `scripts/check_safety.py` report 0 errors. House style: 0 em dashes, 0 "Curio" alone, 0 UK spellings, 0 product or company names.

Not checked:
- External source URLs and unit plans or day files (not yet written at Layer 2).

<!-- read-hashes {"frame:media-arts-grades-3-to-5": {"docs/courses/media-arts-grades-3-to-5/frame.md": "b82992dddc4d1633"}, "ss:media-arts-grades-3-to-5": {"data/plans/media-arts-grades-3-to-5/days.csv": "d6ceb5387f082453", "docs/courses/media-arts-grades-3-to-5/scope-and-sequence.md": "e80bbb092d62c26b"}} -->
