STATUS: PASS
Line: scope media-arts-grades-6-to-8
Read: docs/courses/media-arts-grades-6-to-8/frame.md, docs/courses/media-arts-grades-6-to-8/scope-and-sequence.md, data/plans/media-arts-grades-6-to-8/days.csv against data/plans/frames.csv, data/progressions/arts.csv, docs/agents/lenses/arts.md

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/media-arts-grades-6-to-8/frame.md:3 | SOFT | house-style | UK spelling "catalogue" and pre-scope phrasing ("Draft frame... the scope and sequence sets the days later") remain on line 3. | Change "catalogue" to "catalog" and update the draft header note on the next edit. |
| docs/courses/media-arts-grades-6-to-8/frame.md:359-360 | SOFT | stale-note | For the lead item 2 leaves recording the middle school media arts weekly time result in STANDARD.md 3.4 as open, which is already recorded in docs/courses/arts/STANDARD.md 3.4. | Mark item 2 settled on the next edit. |
| docs/courses/media-arts-grades-6-to-8/frame.md:293,310 | SOFT | align | Unit 1's end-of-unit evidence and the Year 6 mid-year check for MA:Re7.1.6b name "one technique", whereas scope-and-sequence.md:120,376 specify "one technique and one style". | Align frame.md:293,310 to specify "one technique and one style" on the next edit. |

Counts: 0 FIRM, 3 SOFT.

Checked:
- `docs/courses/media-arts-grades-6-to-8/frame.md` (381 lines), `docs/courses/media-arts-grades-6-to-8/scope-and-sequence.md` (476 lines), and `data/plans/media-arts-grades-6-to-8/days.csv` (192 day rows, 3 years x 64 days, 0 gaps).
- Progression alignment: all 24 skills (`ma-g6-*`, `ma-g7-*`, `ma-g8-*`) and all 54 NCAS Media Arts grades 6 to 8 standards (18 per grade) are owned across units 1 to 12 in `frame.md`, `scope-and-sequence.md`, and `days.csv`.
- Unit day counts (14, 18, 14, 14 per year plus 2 mid-year and 2 year-end course-level days), once-a-week session counts (7, 9, 6, 6), and course-level check weeks (17 and 32; school days 83 and 158): consistent across all three files.
- `Cn10` invented or public option rule (`docs/agents/lenses/arts.md`): verified in unit 4 (`MA:Cn10.1.6a`, `6b`, public or class-chosen event beside a family one, marked the same), unit 8 (`MA:Cn10.1.7a`, `7b`, public, science or class topic beside own topic, marked the same), and unit 12 (`MA:Cn10.1.8a`, `8b`, school, town or public event beside a family one, marked the same), as well as personal-tie `Cn11` tasks in units 1 and 9.
- Cross-subject leans (`ela:SL.6.1` in unit 3, `computer-science:g8-attribution` noted in unit 9 without waiting on it) and seams with 3 to 5 and 9 to 12: verified.
- Safety, sensitivity, paper path, and ordinary room: full paper path with no student accounts, invented feeds and case cards, flash checks on studied excerpts, family consent for any recording or outside showing, and sensitivity reads and leave-out swaps named for units 4, 5, and 12.
- Calendar, staleness, and safety: `scripts/stale.py check`, `scripts/frame.py calendar`, and `scripts/check_safety.py` report 0 errors. House style: 0 em dashes, 0 "Curio" alone, 0 product or company names (1 UK spelling "catalogue" logged as SOFT above).

Not checked:
- External source URLs and unit plans or day files (not yet written at Layer 2).

<!-- read-hashes {"frame:media-arts-grades-6-to-8": {"docs/courses/media-arts-grades-6-to-8/frame.md": "14b458dd42ed28af"}, "ss:media-arts-grades-6-to-8": {"data/plans/media-arts-grades-6-to-8/days.csv": "34575d148b1a9c99", "docs/courses/media-arts-grades-6-to-8/scope-and-sequence.md": "a299b6038bc30fc7"}} -->
