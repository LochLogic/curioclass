STATUS: FAIL
Line: scope theater-grades-6-to-8
Read: docs/courses/theater-grades-6-to-8/frame.md, docs/courses/theater-grades-6-to-8/scope-and-sequence.md, data/plans/theater-grades-6-to-8/days.csv against data/plans/frames.csv, data/progressions/arts.csv, docs/agents/lenses/arts.md

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/theater-grades-6-to-8/frame.md:326,330,334 | FIRM | contradict | The Units table still lists "Once-a-week path: 6 sessions" for units 3, 7, and 11 (28 unit sessions a year), contradicting frame.md:45 ("units of 9, 7, 8 and 6"; 30 unit sessions a year) and scope-and-sequence.md:208,214,218,222 (8 sessions each for units 3, 7, and 11 after the 2026-11-26 fix pass dropped the mid-year check on the once-a-week path). | Update the Units table once-a-week session counts in frame.md to "8 sessions" on line 326 (unit 3), line 330 (unit 7), and line 334 (unit 11). |
| docs/courses/theater-grades-6-to-8/frame.md:324 | FIRM | contradict | Unit 1's end-of-unit evidence lists TH:Cr3.1.6b as a written item (giving 4 written items on day 17), contradicting scope-and-sequence.md:14,76, which specifies no written day sets more than three items and moves TH:Cr3.1.6b to a live guide look-for on showing day 16 (group read of the theater scopes, finding 3). | Update frame.md:324 so TH:Cr3.1.6b is marked live on showing day 16 (matching scope-and-sequence.md:76 and keeping written day 17 at 3 items). |
| docs/courses/theater-grades-6-to-8/frame.md:3 | SOFT | house-style | Pre-scope phrasing ("Draft frame... the scope and sequence sets the days later") remains after scope-and-sequence.md and days.csv were written. | Update the header note on the next edit. |

Counts: 2 FIRM, 1 SOFT.

Checked:
- `docs/courses/theater-grades-6-to-8/frame.md` (422 lines), `docs/courses/theater-grades-6-to-8/scope-and-sequence.md` (233 lines), and `data/plans/theater-grades-6-to-8/days.csv` (192 day rows, 3 years x 64 days, 0 gaps).
- Progression alignment: all 24 skills (`th-g6-*`, `th-g7-*`, `th-g8-*`) and all 72 NCAS Theater grades 6 to 8 standards (24 per grade) are owned across units 1 to 12 in both `frame.md` and `days.csv`.
- `Cn10` invented or public option rule (`docs/agents/lenses/arts.md`): verified in unit 4 (`TH:Cn10.1.6a` public work Foriwa, plus invented town option on `TH:Cn11.1.6a`), unit 8 (`TH:Cn10.1.7a` invented interview cards option), and unit 12 (`TH:Cn10.1.8a` local public issue or invented town option, marked the same); `TH:Re8.1.6c`, `TH:Re8.1.7c`, and `TH:Re8.1.8c` also offer an invented "a viewer who..." option.
- Safety, sensitivity, and content notes: clear floor, soft soles, no lifts/falls/contact fights, seated faint in Chekhov, no real/toy weapons, LED flashlights with screw-closed battery doors and no button batteries, no ladders or hanging above heads, content note specified for *Woza Albert!* (unit 12), no ELA anchor plays duplicated.
- Cross-subject ELA leans (`SL.6.4`, `W.6.1`, `RL.7.3`, `SL.8.4`, `W.8.1`): verified.
- Calendar and staleness: `scripts/stale.py check` and `scripts/frame.py calendar` report 0 errors. House style: 0 em dashes, 0 "Curio" alone, 0 product or company names ("Centre" on frame.md:331 is the official proper name of the Kamiriithu Community Education and Cultural Centre).

Not checked:
- External source URLs and unit plans or day files (not yet written at Layer 2).

<!-- read-hashes {"frame:theater-grades-6-to-8": {"docs/courses/theater-grades-6-to-8/frame.md": "a208f061658e5472"}, "ss:theater-grades-6-to-8": {"data/plans/theater-grades-6-to-8/days.csv": "7bf15ede1a30c575", "docs/courses/theater-grades-6-to-8/scope-and-sequence.md": "fc06631449906393"}} -->
