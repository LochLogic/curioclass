STATUS: FAIL
Line: scope media-arts-grades-k-to-2
Read: docs/courses/media-arts-grades-k-to-2/frame.md, docs/courses/media-arts-grades-k-to-2/scope-and-sequence.md, data/plans/media-arts-grades-k-to-2/days.csv against data/plans/frames.csv, data/progressions/arts.csv, docs/agents/lenses/arts.md

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/media-arts-grades-k-to-2/frame.md:268; data/plans/media-arts-grades-k-to-2/days.csv:120,122 | FIRM | cn10-option | Unit 8's MA:Cn10.1.1a task and end-of-unit evidence require "an interest of the child's own" (frame.md:268: "the child names an interest and an example of their own" and "an interest of the child's own and a named example"; days.csv day 119: "name one interest of yours and an example you could draw on"; day 121: "from an interest of yours and a named example") with no invented, story-character or class-shared option offered beside it and marked the same, violating docs/agents/lenses/arts.md ("any Cn10 id") and docs/courses/arts/APPROACH.md ("Ties to the student's own life"), and contradicting frame.md:190. | In frame.md:268 (unit 8 MA:Cn10.1.1a and its end-of-unit evidence) and days.csv days 119 and 121, add an invented, story-character or class-shared interest option beside the child's own interest, marked the same. |
| docs/courses/media-arts-grades-k-to-2/frame.md:3 | SOFT | house-style | Pre-scope phrasing ("Draft frame... the scope and sequence sets the days later") remains after scope-and-sequence.md and days.csv were written. | Update the header note on the next edit. |
| docs/courses/media-arts-grades-k-to-2/frame.md:338-339 | SOFT | stale-note | For the lead item 2 leaves recording the K to 2 media arts weekly time result in STANDARD.md 3.4 as open, apart from "the still-open middle school visual arts read"; both are already recorded in docs/courses/arts/STANDARD.md 3.4. | Mark item 2 settled on the next edit. |

Counts: 1 FIRM, 2 SOFT.

Checked:
- `docs/courses/media-arts-grades-k-to-2/frame.md` (353 lines), `docs/courses/media-arts-grades-k-to-2/scope-and-sequence.md` (439 lines), and `data/plans/media-arts-grades-k-to-2/days.csv` (192 day rows, 3 years x 64 days, 0 gaps).
- Progression alignment: all 24 skills (`ma-k-*`, `ma-g1-*`, `ma-g2-*`) and all 54 NCAS Media Arts grades K to 2 standards (18 per grade) are owned across units 1 to 12 in `frame.md`, `scope-and-sequence.md`, and `days.csv`.
- Unit day counts (18, 22, 10, 10 per year plus 2 mid-year and 2 year-end course-level days), once-a-week session counts (8, 9, 5, 6), and course-level check weeks (21 and 32): consistent across all three files.
- `Cn10` invented or public option rule (`docs/agents/lenses/arts.md`): verified in unit 4 (`MA:Cn10.1.Ka`, `Kb`), unit 8 (`MA:Cn10.1.1b`), and unit 12 (`MA:Cn10.1.2a`, `2b`); missing in unit 8 (`MA:Cn10.1.1a`, logged as FIRM above).
- Safety, sensitivity, paper path, and ordinary room: full paper path with no student accounts, family consent for any recording or outside showing, low-power flashlights, no flashing light, blunt-tip scissors, adult blade cutting, and sensitivity reads named for every cultural setting.
- Calendar, staleness, and safety: `scripts/stale.py check`, `scripts/frame.py calendar`, and `scripts/check_safety.py` report 0 errors. House style: 0 em dashes, 0 "Curio" alone, 0 UK spellings, 0 product or company names.

Not checked:
- External source URLs and unit plans or day files (not yet written at Layer 2).

<!-- read-hashes {"frame:media-arts-grades-k-to-2": {"docs/courses/media-arts-grades-k-to-2/frame.md": "9ee7a46eb9620e64"}, "ss:media-arts-grades-k-to-2": {"data/plans/media-arts-grades-k-to-2/days.csv": "19cab05f723826fe", "docs/courses/media-arts-grades-k-to-2/scope-and-sequence.md": "d1d6c2fe25e6e3b2"}} -->
