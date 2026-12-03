STATUS: PASS
Line: scope media-arts-grades-3-to-5

Contributor read and sweep of `docs/courses/media-arts-grades-3-to-5/frame.md` after fixing both FIRM findings and both SOFT notes from `stamp-read-scope-media-arts-grades-3-to-5.md` (#187) and checking all five items of the issue #387 frame checklist under the layers-align-up rubric.

Fixes applied to `frame.md`:
- Unit 4 (`frame.md:297`): updated `MA:Pr4.1.3` evidence to name the school-subject fact in the blended piece, and updated `MA:Pr6.1.3b` evidence to include one sentence describing the screening's experience alongside one result shared and one suggested improvement.
- Course-level checks (`frame.md:312,314,316`): aligned Year 3, Year 4 and Year 5 year-end check descriptions (three ideas using at least two tools or materials plus one invented online case sorted fair or unfair with a reason on `MA:Cn11.1.3a`; one test named and the showing in mind on `MA:Cr2.1.4`; trade card of the 1880s comparison for a named community, public or invented, on `MA:Cn11.1.5a`).
- Header note (`frame.md:3`), For the lead item 3 (`frame.md:374-377`) and `frame.md:108-109` (rewrapped "Curio Class" onto one line, clearing the style lint warning).

Checklist (item by item):
1. **Cn10 in the frame.** Holds. Unit 4 (`MA:Cn10.1.3a`, invented or class-shared interest marked the same), unit 8 (`MA:Cn10.1.4a`, public or invented cultural knowledge marked the same) and unit 12 (`MA:Cn10.1.5a`, public or invented story marked the same) all offer the required option; `Cn10.1.3b/4b/5b` are retelling, online-space and news-coverage tasks, not personal-life disclosures.
2. **The frame agrees with itself and its progression.** Holds. All 24 progression skills (`ma-g3-*`, `ma-g4-*`, `ma-g5-*`) and all 54 NCAS Media Arts grades 3 to 5 ids (18 per year) are owned across 12 units (192 days: 14, 18, 16, 12 in year 3; 14, 18, 14, 14 in year 4; 16, 18, 12, 14 in year 5; plus 2 mid-year and 2 year-end course-level days). Once-a-week session counts (7, 9, 6, 6; 7, 9, 6, 6; 8, 9, 5, 6 plus 4 check and respond sessions = 32), evidence days and check weeks (mid-year weeks 17, 17, 18; year-end week 32; once-a-week year-end week 31, respond week 32) agree across prose and tables.
3. **Once-a-week rules.** Holds. Every unit keeps demonstration, making with critique, revision, check and respond in order, with screening units keeping six sessions and year 5 unit 11 keeping five sessions with one check session.
4. **Day numbers in prose.** Holds. All course day numbers named in `frame.md` (Seams and Course-level checks) match the unit ranges and `days.csv`.
5. **Facts about works.** Holds. No museum object URLs appear in `frame.md`; works are public domain or described for unit-plan confirmation.

For the lower layers: none found.

Checks: `scripts/gate.py --course media-arts-grades-3-to-5` (0 new failures; lint failing lines fell 1 to 0), `scripts/check_safety.py`, `scripts/stale.py check` and `scripts/frame.py calendar` all clean.

<!-- read-hashes {"frame:media-arts-grades-3-to-5": {"docs/courses/media-arts-grades-3-to-5/frame.md": "edfd5a76731aacfa"}} -->
