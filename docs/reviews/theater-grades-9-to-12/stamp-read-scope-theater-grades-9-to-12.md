STATUS: PASS
Line: scope theater-grades-9-to-12
Read: docs/courses/theater-grades-9-to-12/frame.md, docs/courses/theater-grades-9-to-12/scope-and-sequence.md, data/plans/theater-grades-9-to-12/days.csv against data/plans/frames.csv, data/progressions/arts.csv, docs/agents/lenses/arts.md

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/theater-grades-9-to-12/frame.md:3 | SOFT | house-style | Uses UK spelling "catalogue" and pre-scope phrasing ("Draft frame... sets the days later") though scope-and-sequence.md and days.csv are written. | Change "catalogue" to "catalog" and update the header note on the next edit. |
| docs/courses/theater-grades-9-to-12/frame.md:362 | SOFT | align | The Social studies section lists "the farm workers' strike" as a setting card example, but that work belongs to Theater, grades 3 to 5 (unit 11), not grades 9 to 12. | Replace "the farm workers' strike" with a setting taught in this band (such as 1960s Ghana or 1992 Los Angeles) on the next edit. |
| docs/courses/theater-grades-9-to-12/frame.md:324 | SOFT | align | Unit 20's row still reads "the student's own production" and "the student-led production", trailing the Level 4 company-of-five model stated in frame.md:16-21 and scope-and-sequence.md:261,322 (noted in scope-and-sequence.md:382). | Update Unit 20's row wording to match the company-of-five model on the next edit. |
| docs/courses/theater-grades-9-to-12/frame.md:90 | SOFT | align | States "one or two fluency days a unit", whereas days.csv carries 7 to 9 Fluency days per paired unit in Levels 1 to 3 (logged as a lead pick in scope-and-sequence.md:381). | Widen frame.md:90 to "one or two fluency days a technique" (or adjust days.csv) when the lead settles item 7. |

Counts: 0 FIRM, 4 SOFT.

Checked:
- `docs/courses/theater-grades-9-to-12/frame.md` (394 lines), `docs/courses/theater-grades-9-to-12/scope-and-sequence.md` (382 lines), and `data/plans/theater-grades-9-to-12/days.csv` (640 day rows, 4 levels x 160 days, 0 gaps).
- Progression and levels alignment: all 29 skills (`th-g9-*`, `th-g10-*`, `th-g11-*`, `th-g12-*`) and all 72 NCAS high school Theater standards (24 `.I`, 24 `.II`, 24 `.III`) are owned in Levels 1 to 3 and reassessed on self-directed work in Level 4; levels-not-grades rule and 80-day short-path day counts match across `frame.md` and `scope-and-sequence.md`.
- `Cn10` invented or public option rule (`docs/agents/lenses/arts.md`): verified in unit 5 (`TH:Cn10.1.Ia`), unit 10 (`TH:Cn10.1.IIa`), unit 15 (`TH:Cn10.1.IIIa`), and Level 4 (`frame.md:216-217`), each offering a public or invented viewpoint marked the same.
- 18+ self-consent (`AGENTS.md`): explicitly stated in `frame.md:143-144,220,309,319,324`.
- Safety, sensitivity, and content notes: clear floor, soft soles, no lifts/falls/contact fights/weapons, no work at height, no student operation of school stage lighting or rigging, LED flashlights only, content notes specified for *Twilight: Los Angeles, 1992* (unit 3), *Sweat* (unit 8), and *Sovereignty* (unit 14); no ELA anchor plays duplicated.
- Course-level checks: all 8 checks match in sampled codes and timing across `frame.md` and `scope-and-sequence.md`.
- Calendar and staleness: `scripts/stale.py check` and `scripts/frame.py calendar` report 0 errors. House style: 0 em dashes, 0 "Curio" alone, 0 product or company names.

Not checked:
- External source URLs and unit plans or day files (not yet written at Layer 2).

<!-- read-hashes {"frame:theater-grades-9-to-12": {"docs/courses/theater-grades-9-to-12/frame.md": "75e705e66780e1db"}, "ss:theater-grades-9-to-12": {"data/plans/theater-grades-9-to-12/days.csv": "041530b9f5fb843a", "docs/courses/theater-grades-9-to-12/scope-and-sequence.md": "ae760c2e646acce1"}} -->
