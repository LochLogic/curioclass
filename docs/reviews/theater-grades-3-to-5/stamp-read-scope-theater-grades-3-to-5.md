STATUS: FAIL
Line: scope theater-grades-3-to-5
Read: docs/courses/theater-grades-3-to-5/frame.md, docs/courses/theater-grades-3-to-5/scope-and-sequence.md, data/plans/theater-grades-3-to-5/days.csv against data/plans/frames.csv, data/progressions/arts.csv, docs/agents/lenses/arts.md

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/theater-grades-3-to-5/frame.md:305,309,313 | FIRM | contradict | The Units table still lists "Once-a-week path: 7 sessions" for units 3 and 7 and "Once-a-week path: 6 sessions" for unit 11 (28 unit sessions a year), contradicting frame.md:45 ("units of 8, 8, 9 and 5" in years 3 and 4, "8, 9, 8 and 5" in year 5; 30 unit sessions a year) and scope-and-sequence.md:130,226,320,417-418 (9, 9, and 8 sessions after the 2026-11-26 fix pass dropped the mid-year check on the once-a-week path). | Update the Units table once-a-week session counts in frame.md to "9 sessions" on line 305 (unit 3), "9 sessions" on line 309 (unit 7), and "8 sessions" on line 313 (unit 11). |
| docs/courses/theater-grades-3-to-5/frame.md:324 | FIRM | contradict | The Year 5 mid-year course-level check lists TH:Cr2.1.5a ("the scene shaped from the group's questions") as marked live, contradicting scope-and-sequence.md:367 which moves TH:Cr2.1.5a to the two-line kept record card alongside TH:Cr1.1.5c because a performance cannot show the group's question. | Update frame.md:324 so TH:Cr2.1.5a is assessed on the two-line kept record card with TH:Cr1.1.5c, matching scope-and-sequence.md:367. |
| docs/courses/theater-grades-3-to-5/frame.md:308 | SOFT | align | Unit 6's TH:Re7.1.4a evidence line describes only one line on the kept audience-journal card ("one choice another group's actor made"), whereas scope-and-sequence.md:201 specifies two lines (watching another group's actor and joining in with the student's own pair). | Align frame.md:308 to specify both lines on the audience-journal card for TH:Re7.1.4a. |
| docs/courses/theater-grades-3-to-5/frame.md:3 | SOFT | house-style | Pre-scope phrasing ("Draft frame... the scope and sequence sets the days later") remains after scope-and-sequence.md and days.csv were written. | Update the header note on the next edit. |

Counts: 2 FIRM, 2 SOFT.

Checked:
- `docs/courses/theater-grades-3-to-5/frame.md` (400 lines), `docs/courses/theater-grades-3-to-5/scope-and-sequence.md` (514 lines), and `data/plans/theater-grades-3-to-5/days.csv` (192 day rows, 3 years x 64 days, 0 gaps).
- Progression alignment: all 24 skills (`th-g3-*`, `th-g4-*`, `th-g5-*`) and all 72 NCAS Theater grades 3 to 5 standards (24 per grade) are owned across units 1 to 12 in both `frame.md` and `days.csv`.
- `Cn10` invented or public option rule (`docs/agents/lenses/arts.md`): verified in unit 3 (`TH:Cn10.1.3a`, invented town option marked the same), unit 7 (`TH:Cn10.1.4a`, public studied work FastHorse, plus invented town option on `TH:Cn11.1.4a`), and unit 11 (`TH:Cn10.1.5a`, offered invented participant option marked the same).
- Safety and sensitivity: clear floor, soft soles, no lifts/falls/contact fights, blunt scissors, tape not pins, loose yarn loops over the shoulder (never round the neck), LED flashlights with screw-closed battery doors and no button batteries, voice rest, cultural/ceremonial traditions studied by looking/listening/reading only with sensitivity reads specified.
- Cross-subject ELA leans (`RL.3.3`, `SL.4.4`, `RL.5.3`, plus `W.3.1`/`W.4.1`/`W.5.1` bridges): verified.
- Calendar and staleness: `scripts/stale.py check` and `scripts/frame.py calendar` report 0 errors. House style: 0 em dashes, 0 "Curio" alone, 0 UK spellings, 0 product or company names.

Not checked:
- External source URLs and unit plans or day files (not yet written at Layer 2).

<!-- read-hashes {"frame:theater-grades-3-to-5": {"docs/courses/theater-grades-3-to-5/frame.md": "71c39eba95aea476"}, "ss:theater-grades-3-to-5": {"data/plans/theater-grades-3-to-5/days.csv": "33b5b06a207ab3d6", "docs/courses/theater-grades-3-to-5/scope-and-sequence.md": "b0dcdab7c040ba7a"}} -->
