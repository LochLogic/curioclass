STATUS: PASS
Line: frame physical-education-grades-9-to-12 (trusted final read)

Read docs/courses/physical-education-grades-9-to-12/frame.md in full against its frames.csv and course-list rows, all 48 owned progression rows (grades 9 to 12 of data/progressions/physical-education.csv) and the one-hop grade 6 to 8 rows they assume, the 6-8 to 9-12 edges, the PE STANDARD.md and APPROACH.md (Pacing, sections 3 and 4), AGENTS.md's read rules and the SHAPE codes named. The structure holds: 24 units, 320 days, 74 + 6 a year, every row placed once, all 43 span-12 indicators owned once in grades 9 and 10, and every check week right. As found, the read failed on eight FIRM faults. Six are places where the frame contradicts itself: (1) readiness versus retrieval for the grade 7 rows in unit 1; (2) the same conflict for g8-fitness-dance-apply in unit 7; (3) how the pulse is counted; (4) a grade 10 outcome's unit range; (5) the safety-read unit list; (6) sensitivity sources the frame says are named but are not. The other two are (7) band-numbered days in unit 11 that fall outside the year's numbering and (8) an assumed grade 11 row that unit 23 leaves out. All eight are fixed in frame.md.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| frame.md:313 (unit 1) | FIRM | contradiction (ladder treatment) | Unit 1 says grade 7's effort scale and FITT get "retrieval ... on day 2 (last used in grade 8, so no readiness check)". Seams (lines 224-225), the model table (fitt-plan "readiness in unit 1") and Readiness and retrieval ("grade 6 and 7 rows in grade 9"; units 1 and 7 use the last ten minutes of day 1) all say readiness | "readiness check on grade 7's effort scale and FITT in the last ten minutes of day 1, after the hook (Seams)." |
| frame.md:222 (Seams) | FIRM | contradiction (ladder treatment) | The seam gives g8-fitness-dance-apply in unit 7 "Retrieval". Unit 7 gives it a readiness check on day 1, and the Readiness rule's gloss ("grade 7 and 8 rows in grade 10") agrees with unit 7 | Treatment cell: "Readiness (with grade 7's skill-related fitness use, in the last ten minutes of day 1)" |
| frame.md:300 (Models, pulse-check) | FIRM | contradiction | The model table says "a ten-second count scaled to a minute, resting and working". Unit 1 uses a fifteen-second count at rest and a ten-second count between intervals | "a fifteen-second count at rest and a ten-second count between intervals, each scaled to a minute" |
| frame.md:323 (unit 11) | FIRM | day reference out of range | "day 139 stations ... day 140": band numbering in a frame that numbers 1 to 80 within each year. Unit 11 is grade 10 course days 55 to 61 | "at the stations of course day 59, the unit's last teaching day. Carry that individual mark into the check day, course day 60, beside" |
| frame.md:61-62 (grade 10 outcome) | FIRM | contradiction with the Units table | S2 is said to run in "units 8 to 12", but unit 12 holds no S2 code (the S2 codes sit in units 8 to 11) | "units 8 to 11" |
| frame.md:197 (Safety read) | FIRM | safety control inconsistent | Units 13 and 22 say a safety read applies to the activity chosen, but the Safety read list leaves them out | List now reads "units 2, 3, 4, 7, 10, 14, 19, 20, and units 13 and 22 for whichever such activity they use" |
| frame.md:330, 332, 336 (units 18, 20, 24) | FIRM | claim not met | Sensitivity reads says units 18, 20 and 24 "name their sources in the last column", but none of the three did | Unit 18: "Sensitivity read sources: the federal physical activity guidelines' adolescent pages." Unit 20: "... adolescent and adult pages." Unit 24: "Sensitivity read sources: the national mental health institute's pages on stress; health's disclosure steps (docs/courses/health/APPROACH.md)." |
| frame.md:335 (unit 23) | FIRM | assumed row not named in its unit | g12-after-school assumes g11-fitting-challenge (unit 15). Seams names it, but unit 23's retrieval lists only units 16 and 17, against the frame's own rule that the unit needing a row names it. The fallback also omitted g10-mixed-plan, the grade 10 row behind g11-plan-for-self | "retrieval on grade 11 units 15, 16 and 17 ..."; the fallback now reads "(g10-mixed-plan, g10-fitness-life, g10-choose-active-apply)" |
| frame.md:322 (unit 10) | SOFT | wording, season | "when the weather turns toward spring" for weeks 17 to 22, which is midwinter in a usual northern year | "After the mid-year check, with the wet-weather version ready for winter days" |
| frame.md:141 (Paper path) | SOFT | precision | Recorded skills are listed for units 3, 14 and 19, but unit 13's knowledge task also allows "a recorded ... game" | Add unit 13 to the list |
| frame.md:323 (unit 11) | SOFT | code fit | Checking a partner's buckle is tagged S3.12.3 (encourage and support). S3.12.6 (safe habits) fits better | "S3.12.6 review" |
| frame.md:194 (Sensitivity reads) | SOFT | precision | Unit 14 has heart-rate content but is not in the list of units that name sensitivity sources | Add 14 to the list and a source line to unit 14 |
| frame.md:318 (unit 6) | SOFT | precision | Seams says g7-fitt-principles and g8-fitness-test-track are retrieved in unit 6, but unit 6 names only "unit 1's FITT" | Name both rows in unit 6's opening retrieval |
| frame.md:9-10 and 30 | SOFT | precision | "about 112 minutes" a week is 2.5 x 45 = 112.5 | Fine as "about"; no change needed |

Counts: 8 FIRM, 6 SOFT.

For the layer above: none.
For the layers below:
- The scope and sequence should place unit 1's readiness check (grade 7 effort scale and FITT) and unit 7's readiness check (now including g8-fitness-dance-apply) in the last ten minutes of day 1.
- Unit 11's reach mark falls on course day 59 and its check on day 60. days.csv should agree.
- Unit 23 now retrieves grade 11 unit 15 (fitting challenge).

Checked:
- frames.csv row: 24 units, 320 days, 45 minutes, year term, 128 weeks (32 x 4). per_week 3 is read by frame.py from "two or three a week". The frame's 2.5 average gives 80 days over 32 weeks.
- Unit days by year: grade 9 13+11+13+12+12+13=74, grade 10 11+15+11+14+7+16=74, grade 11 14+13+10+16+11+10=74, grade 12 14+15+8+14+13+10=74. Each year has 6 check and respond days, for a total of 320.
- Check days by unit length: units of 10 days or fewer (11, 15, 18, 21, 24) have 1 check day; all others have 2. No unit is over 25 days.
- Year ranges: mid-year check after units 3, 9, 15 and 21 at course days 38 to 40, which is school days 76 to 80 (week 16). Year-end at days 78 to 80, which is week 32. Grade 12's year-end at days 68 to 70 falls in week 28, and unit 24 (days 71 to 80) in weeks 29 to 32.
- Every cited week range matches the even spread (school day = 2d): unit 1 week 1, units 1 to 2 weeks 1 to 10, unit 3 weeks 10 to 15, unit 6 weeks 26 to 31, unit 8 weeks 5 to 11, unit 9 weeks 11 to 15, unit 10 weeks 17 to 22, unit 12 weeks 25 to 31, unit 15 weeks 12 to 15, unit 21 weeks 12 to 15, unit 22 weeks 17 to 22, unit 23 weeks 22 to 27. Unit 16 is "six weeks" (school days 82 to 112).
- All 48 rows are placed exactly once (14, 14, 10, 10). Each unit's Owned standards match its rows' codes. Across them, S1.12.1 to 9, S2.12.1 to 17, S3.12.1 to 8 and S4.12.1 to 9 are each owned once in grades 9 and 10: 43, matching the 43 codes in shape-pe-2024.txt. Grades 11, 12 and g9-choose-active carry `~` codes and claim none.
- Grade outcome code lists match the units for all four years (after the one fix).
- Every intra-band assumes is in an earlier year or an earlier unit. Every 6-8 to 9-12 edge appears in Seams. The handoffs inside the band match the hands_on columns. The grade 12 fallbacks name the grade 10 rows.
- Cost cells: grade 9 $535 (10+90+240+195+0+0), grade 10 $185, grade 11 $0, grade 12 $20; total $740, matching the stated figure.
- Shorter path: the drop caps allow 21, 19, 21 and 20 practice drops a year, so 16 is reachable.
- Facts:
  - SHAPE America's 225 minutes a week for secondary school matches APPROACH.md.
  - Olympic revival in 1896; association football laws codified in 1863; the Virginia reel derives from English country dance; sepak takraw in Malaysia and Thailand; bhangra from Punjab (flagged as a candidate pending the sensitivity agent's check).
  - Life-jacket fit check, reach rescue lying flat, and throw rescue; dynamic stretches before and static holds of about 30 seconds after. All are consistent with current guidance and the rows' notes.
- Safety and sensitivity controls (no maximal lifts, bands and mats, swing space, dry-land-only water, private records, no weight or calorie talk, counselor and disclosure steps, opt-outs, students 18 and over) match the rows' teacher notes.
- `frame.py check`: 0 failures before and after the edits.

Not checked: scope and sequence, days.csv, unit plans, days.

## Fixed and re-checked
1. Unit 1 (line 313): "readiness check on grade 7's effort scale and FITT in the last ten minutes of day 1, after the hook (Seams)."
2. Seams (line 222), g8-fitness-dance-apply in unit 7: "Readiness (with grade 7's skill-related fitness use, in the last ten minutes of day 1)".
3. Models table (line 300), pulse-check: "a fifteen-second count at rest and a ten-second count between intervals, each scaled to a minute".
4. Unit 11 (line 323): "mark a dry-land reach after instruction at the stations of course day 59, the unit's last teaching day. Carry that individual mark into the check day, course day 60, beside ...".
5. Grade 10 outcome (lines 61-62): "units 8 to 11".
6. Safety read (line 197): "(units 2, 3, 4, 7, 10, 14, 19, 20, and units 13 and 22 for whichever such activity they use)".
7. Units 18, 20 and 24: sensitivity read source lines added in the last column (texts quoted in the table above).
8. Unit 23 (line 335): "Opens with retrieval on grade 11 units 15, 16 and 17 ...", with the fallback "(g10-mixed-plan, g10-fitness-life, g10-choose-active-apply)".
`frame.py check`: 0 failures. Status flipped to PASS.

<!-- read-hashes {"frame:physical-education-grades-9-to-12": {"docs/courses/physical-education-grades-9-to-12/frame.md": "abb642198c3c3663"}} -->
