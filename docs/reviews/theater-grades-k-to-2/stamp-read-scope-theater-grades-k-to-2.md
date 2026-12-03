STATUS: PASS
Line: scope theater-grades-k-to-2
Read: docs/courses/theater-grades-k-to-2/frame.md, docs/courses/theater-grades-k-to-2/scope-and-sequence.md, data/plans/theater-grades-k-to-2/days.csv against data/plans/frames.csv, data/progressions/arts.csv, docs/agents/lenses/arts.md

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/theater-grades-k-to-2/frame.md:3 | SOFT | house-style | Uses UK spelling "catalogue" and pre-scope phrasing ("Draft frame... sets the days later") though scope-and-sequence.md and days.csv are written. | Change "catalogue" to "catalog" and update the header note to match the written scope and sequence on the next edit. |
| docs/courses/theater-grades-k-to-2/scope-and-sequence.md:3 | SOFT | house-style | Uses UK spelling "catalogue". | Change "catalogue" to "catalog" on the next edit. |

Counts: 0 FIRM, 2 SOFT.

Checked:
- `docs/courses/theater-grades-k-to-2/frame.md` (346 lines), `docs/courses/theater-grades-k-to-2/scope-and-sequence.md` (465 lines), and `data/plans/theater-grades-k-to-2/days.csv` (192 day rows, 3 years x 64 days, 0 gaps).
- Progression alignment: all 21 skills (`th-k-*`, `th-g1-*`, `th-g2-*`) and all 65 NCAS Theater K to 2 standards (17 K, 24 G1, 24 G2) are owned across units 1 to 12 in both `frame.md` and `days.csv`.
- `Cn10` invented or public option rule (`docs/agents/lenses/arts.md`): verified in unit 3 (`TH:Cn10.1.Ka`), unit 7 (`TH:Cn10.1.1a`), and unit 11 (`TH:Cn10.1.2a`), each offering a story friend or invented child option beside the student's own life, marked the same; unit 8 defaults to two school-made stories so no private family stories are required.
- Safety and sensitivity: clear floor, soft soles, no falls or contact fights, no sticks longer than a forearm, no weapons, LED flashlights with screw-closed battery doors and no button batteries, voice rest, teacher or puppet plays villain/Nyame, no accents or cultural dress-up, family consent for outside-class showings.
- Cross-subject ELA leans (`SL.K.6`, `RL.K.3`, `RL.1.3`, `SL.2.4`): sequencing and "if later" fallbacks verified.
- Calendar and staleness: `scripts/stale.py check` and `scripts/frame.py calendar` report 0 errors for `theater-grades-k-to-2`. House style: 0 em dashes, 0 "Curio" alone, 0 product or company names.

Not checked:
- External source URLs and unit plans or day files (not yet written at Layer 2).

<!-- read-hashes {"frame:theater-grades-k-to-2": {"docs/courses/theater-grades-k-to-2/frame.md": "0e14ac4911b9cf4c"}, "ss:theater-grades-k-to-2": {"data/plans/theater-grades-k-to-2/days.csv": "fa7b8068e544f771", "docs/courses/theater-grades-k-to-2/scope-and-sequence.md": "0d74f8fe7720745e"}} -->
