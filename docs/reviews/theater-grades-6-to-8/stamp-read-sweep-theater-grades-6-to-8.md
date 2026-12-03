STATUS: PASS
Line: scope theater-grades-6-to-8

Contributor read and sweep of `docs/courses/theater-grades-6-to-8/frame.md` after fixing both FIRM findings and the SOFT note from `stamp-read-scope-theater-grades-6-to-8.md` (#236) and checking all five items of the issue #387 frame checklist under the layers-align-up rubric.

Fixes applied to `frame.md`:
- Units table (`frame.md:326,330,334`): updated once-a-week session counts for units 3, 7 and 11 from 6 sessions to 8 sessions so the table matches `frame.md:45` (9, 7, 8 and 6 = 30 unit sessions plus 2 year-end check and respond sessions = 32).
- Unit 1 (`frame.md:324`): moved `TH:Cr3.1.6b` to a guide look-for marked live on showing day 16, keeping written day 17 at three items (`TH:Re7.1.6a`, `TH:Re8.1.6a`, `TH:Re8.1.6c`).
- Header note (`frame.md:3`): updated pre-scope wording.

Checklist (item by item):
1. **Cn10 in the frame.** Holds. Unit 4 (`TH:Cn10.1.6a` public work Foriwa, plus invented town option on `TH:Cn11.1.6a`), unit 8 (`TH:Cn10.1.7a`, invented interview cards option) and unit 12 (`TH:Cn10.1.8a`, local public issue or invented town marked the same) all satisfy the Cn10 rule; `TH:Re8.1.6c/7c/8c` also offer an invented "a viewer who..." option marked the same.
2. **The frame agrees with itself and its progression.** Holds. All 24 progression skills (`th-g6-*`, `th-g7-*`, `th-g8-*`) and all 72 NCAS Theater grades 6 to 8 ids (24 per year) are owned across 12 units (192 days: 18, 14, 14, 14 per year plus 4 course-level check and respond days). Once-a-week session counts (9, 7, 8, 6 every year plus year-end check week 31 and respond week 32), evidence days and check weeks (full path mid-year week 17, year-end week 32) agree across prose and tables.
3. **Once-a-week rules.** Holds. Every unit keeps study and demonstration, rehearsal with critique and revision, showing check, written check and respond in order, with design units (3, 7, 11) keeping a dedicated making session alone.
4. **Day numbers in prose.** Holds. All course day numbers named in `frame.md` (Units table, Seams and Course-level checks) match the unit ranges and `days.csv`.
5. **Facts about works.** Holds. No museum object URLs appear in `frame.md` (only the Educational Theatre Association standards PDF link); works are public domain or described for unit-plan confirmation.

For the lower layers: none found.

Checks: `scripts/gate.py --course theater-grades-6-to-8` (0 new failures; the single baseline style note is the proper name "Kamiriithu Community Education and Cultural Centre"), `scripts/check_safety.py`, `scripts/stale.py check` and `scripts/frame.py calendar` all clean.

<!-- read-hashes {"frame:theater-grades-6-to-8": {"docs/courses/theater-grades-6-to-8/frame.md": "c788e5aa7bffbe57"}} -->
