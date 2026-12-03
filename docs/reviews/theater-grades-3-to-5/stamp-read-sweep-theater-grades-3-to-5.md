STATUS: PASS
Line: scope theater-grades-3-to-5

Contributor read and sweep of `docs/courses/theater-grades-3-to-5/frame.md` after fixing both FIRM findings and both SOFT notes from `stamp-read-scope-theater-grades-3-to-5.md` (#201) and checking all five items of the issue #387 frame checklist under the layers-align-up rubric.

Fixes applied to `frame.md`:
- Units table (`frame.md:305,309,313`): updated once-a-week session counts for units 3, 7 and 11 from 7, 7 and 6 sessions to 9, 9 and 8 sessions so the table matches `frame.md:45` (30 unit sessions plus 2 year-end check and respond sessions = 32).
- Course-level checks (`frame.md:324`): moved `TH:Cr2.1.5a` in the Year 5 mid-year check to the two-line kept record card alongside `TH:Cr1.1.5c` (a performance cannot show the group's question).
- Unit 6 (`frame.md:308`) and header note (`frame.md:3`): aligned `TH:Re7.1.4a` audience-journal card to two lines (watching and joining in) and updated pre-scope wording.

Checklist (item by item):
1. **Cn10 in the frame.** Holds. Unit 3 (`TH:Cn10.1.3a`, invented town option marked the same), unit 7 (`TH:Cn10.1.4a`, studied play FastHorse, plus invented town option on `TH:Cn11.1.4a`) and unit 11 (`TH:Cn10.1.5a`, offered invented participant option marked the same) all satisfy the Cn10 rule in both task and evidence lines.
2. **The frame agrees with itself and its progression.** Holds. All 24 progression skills (`th-g3-*`, `th-g4-*`, `th-g5-*`) and all 72 NCAS Theater grades 3 to 5 ids (24 per year) are owned across 12 units (192 days). Once-a-week session counts (years 3 and 4: 8, 8, 9, 5; year 5: 8, 9, 8, 5; 30 unit sessions plus year-end check in week 26 and respond in week 27), evidence days and check weeks (full path mid-year weeks 17, 17, 18; year-end weeks 27, 26, 27) agree across prose and tables.
3. **Once-a-week rules.** Holds. Every unit keeps study and demonstration, rehearsal with critique and revision, showing check, written check and respond in order, with five-session story units holding study/demonstration in session 1 and baseline/critique/revision in session 2.
4. **Day numbers in prose.** Holds. All course day numbers named in `frame.md` (Units table, Seams and Course-level checks) match the unit ranges and `days.csv`.
5. **Facts about works.** Holds. No museum object URLs appear in `frame.md` (only the Educational Theatre Association standards PDF link); works are public domain or described for unit-plan confirmation.

For the lower layers: none found.

Checks: `scripts/gate.py --course theater-grades-3-to-5` (0 new failures), `scripts/check_safety.py`, `scripts/stale.py check` and `scripts/frame.py calendar` all clean.

<!-- read-hashes {"frame:theater-grades-3-to-5": {"docs/courses/theater-grades-3-to-5/frame.md": "855fe2a05ef5a26d"}} -->
