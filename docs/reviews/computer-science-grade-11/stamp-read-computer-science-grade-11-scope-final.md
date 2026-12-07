STATUS: PASS
Line: ss computer-science-grade-11 (trusted final read)

I read docs/courses/computer-science-grade-11/scope-and-sequence.md in full and every row of data/plans/computer-science-grade-11/days.csv (scope columns only). I judged them against the frame, the frames.csv and course-list.csv rows, the 13 grade 11 rows in data/progressions/computer-science.csv and the CSTA statements for every code named. The scope agrees with the frame on unit count, order, names, day spans (9, 13, 10, 12, 7, 7), checks and respond days, 64 days, 2 x 45 minutes and 32 weeks. Every owned row is placed, taught and assessed in order. The read found 6 FIRM faults: three missing safety or sensitivity controls, one device day without its four paths, a wrong week count and a shorter-path claim that cannot run in its minutes. All six were fixed in the scope's home, and the read passes.

| file:line (or days.csv day N) | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| days.csv day 44; scope-and-sequence.md:105 | FIRM | device day / control | The frame makes unit 4 session 9 (day 44) a device day (sessions 5 to 9). The day 44 note has no four paths, device minutes, part-met line or device Safety line, and For the lead 1 lists the training page for days 40 to 43 only | Added the four paths (no-device path: the frozen card model run once on the sealed final cards), the device minutes, "HS-ALG-ML-08 is part met without a device" and the device Safety line to the day 44 note; For the lead 1 now says "days 40 to 44" |
| days.csv days 9, 32, 35; scope-and-sequence.md:9, :24 | FIRM | safety control | The frame says the Safety line goes on each security day. Day 9 reteaches and repeats unit 1's flaw items, day 32 practices unit 1 items, and day 35 repeats day 34's flaw item. None of these notes carried the Safety line | Added the Safety line, plus one clause on the printed or described case, to all three notes. The scope's lines 9 and 24 now name these days |
| days.csv days 10, 16; scope unit 2 | FIRM | sensitivity control | The frame's Sensitivity reads put health's "If a student tells you something" steps on unit 2's privacy values (days 10 and 16). Neither the days nor the scope carried them | Added the steps line to the day 10 and day 16 notes, and a Sensitivity bullet to scope unit 2 |
| days.csv day 52 | FIRM | scope vs days | The scope (line 62) says days 49 to 52 carry the frame's guards (talk on how the system was built and tested; no company named). The day 52 note lacked them | Added the guard line to the day 52 note |
| scope-and-sequence.md:45 | FIRM | quantity | "(six and eleven weeks earlier)": day 8 is in week 4 and day 21 in week 11, so from week 17 the gaps are 13 and 6 weeks | Changed to "(thirteen and six weeks earlier)" |
| scope-and-sequence.md:82 | FIRM | cannot run in minutes | On the 40-minute path, only "the four check days" drop the opening. All eight check days (8, 21, 33, 34, 46, 53, 62, 63) are 40-minute sittings | Changed to "the eight check days (days 8, 21, 33, 34, 46, 53, 62 and 63)" |
| days.csv day 59 | SOFT | kind | Day 59 first teaches g11-emerging-solution and g11-career-plan but is marked Application. The frame counts society lessons as Application, so the label is defensible | Accepted |
| days.csv days 35, 64 | SOFT | codes | Each respond day lists only one unit's codes, though it reteaches the whole two-lesson check | Accepted |
| scope-and-sequence.md:82 | SOFT | arithmetic | On the 40-minute path, "about 33" unplugged minutes is conservative (about 35 by the frame's overheads) | Accepted |
| scope-and-sequence.md:72 | SOFT | sources | The Dalles case is still by search only, while the frame asked the scope writer to check it at source. The scope says so plainly, and a search today supports the 29 percent (2021) figure, the 2022 settlement and the OPB 2026-01-23 piece on the mayor | Accepted; the unit writer opens the pages |

Counts: 6 FIRM, 4 SOFT.

For the layer above: none.
For the layers below: the unit 4 plan should carry day 44's device paths. The unit 2 plan's teacher pages for days 10 and 16 should carry health's steps word for word.

Checked:
- Days 1 to 64 have no gaps. Every school_day matches 5*(ceil(n/2)-1)+2 or +4, and the unit and check weeks in scope line 7 are right. Day 33 and day 34 fall in week 17, off every core check week. Day 57 is in week 29, after US history I unit 8 (weeks 25 to 28).
- Units: 9/13/10/12/7/7 days, with stretches and unit codes matching. Day kinds are valid: Fluency on days 25 and 32 only, as the frame sets.
- Outside the standards: 0.5+1+1+0.5+1+0.5 = 4.5 of 50 teaching days (9 percent). Shorter year: 3.8 of 46 (8 percent) and 3.7 of 40 (9 percent). Folds: 4 x 45 = 180 minutes; 10 x 45 = 450 minutes.
- All 13 owned rows are placed. Their assumes and in-grade orders hold: the review (day 38) comes before the build (day 40), and the rebalance (day 42) comes after the first comparison (day 41). Every owned code is sampled on days 33, 34, 62 or 63 except S1-AIN-DD-02, as the frame sets. The ~ codes are not counted as completed.
- All 20 codes exist in the CSTA id files and are used to their statements.
- Readiness checks are on days 1, 9, 22, 35, 47 and 54. Worked examples sit in the sessions the frame's Seams table names.
- Facts verified:
  - chapter 70A.500 RCW, 2006 c 183
  - EEOC technical assistance, May 2023, removed January 2025
  - NIST SP 1270, March 2022
  - OPM structured interview guide, 2008
  - CARE Principles URL
  - later.csv L149 exists
  - grade 7 unit 3 holds the data sovereignty case
  - The Dalles figures, by search
- sequence.py check: 0 failures. frame.py check: computer-science-grade-11 has 0 failures (notes: 64 days; 1 Pending marker, NOAA).

Not checked: unit plans, section plans, days, items.

The read found 6 FIRM. Fixed in the scope and re-checked:
1. days.csv day 44: added the device paths, device minutes, part-met line and device Safety line. Scope For the lead 1 now says days 40 to 44.
2. days.csv days 9, 32 and 35: added the Safety line. Scope lines 9 and 24 now name these days.
3. days.csv days 10 and 16: added health's steps line. Added a Sensitivity bullet to scope unit 2.
4. days.csv day 52: added the guard line.
5. scope line 45: changed the gaps to "thirteen and six weeks earlier".
6. scope line 82: the 40-minute path now drops the opening on all eight check days.

SOFT fixes applied: none. Other SOFTs accepted. sequence.py check: 0 failures. Gate: 0 failing lines for the course after the edits (0 before them too), but it printed "FAIL no baseline", so it could not compare new lines with old. Result after fixes: PASS.

Final message to the lead: The read passes with 6 FIRM faults, all fixed, and 4 SOFT. I changed data/plans/computer-science-grade-11/days.csv (the notes on days 9, 10, 16, 32, 35, 44 and 52) and docs/courses/computer-science-grade-11/scope-and-sequence.md. sequence.py check shows 0 failures. The gate shows 0 failing lines for the course, but it also printed "FAIL no baseline" (the brief said a stored baseline exists), so it could not confirm the lines are not new. Commit and re-baseline.

<!-- read-hashes {"ss:computer-science-grade-11": {"docs/courses/computer-science-grade-11/scope-and-sequence.md": "0e0f587bf00bd904", "data/plans/computer-science-grade-11/days.csv": "441fc318b76b3b39"}} -->
