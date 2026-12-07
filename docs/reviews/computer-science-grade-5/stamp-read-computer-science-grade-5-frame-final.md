STATUS: PASS
Line: frame computer-science-grade-5 (trusted final read)

Read docs/courses/computer-science-grade-5/frame.md in full against its frames.csv and course-list rows (grade:5), all 16 grade 5 rows of data/progressions/computer-science.csv (19 E5 ids), the grade 4 rows it assumes and the grade 6 rows that assume it (one hop), the grade 4 frame's unit days, docs/courses/CALENDAR.md, the math and science grade 5 frames and data/plans/calendar.csv for the cross-subject weeks, STANDARD.md (practices table, "Devices and rooms") and the CSTA statements for every code named. As found, the frame agreed with frames.csv (5 units, 32 days, 40 minutes, 1 a week, 32 weeks, year), placed every owned row once, matched every seam and hand-on, and named only codes that exist and fit. It failed on four internal inconsistencies and one false calendar fact: the practices roll-up claimed IC3 in unit 3 (unit 3 does not list it), the Models table placed the network-diagram in the mid-year check and the benefit-risk-chart in the year-end check (neither check uses it that way), the Day kinds list of first-teaching sessions left out unit 1, and For the lead 1 said week 25 holds media arts' year-end check (CALENDAR.md puts it in week 32). All five are fixed in the frame.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/computer-science-grade-5/frame.md:306 | FIRM | false fact | "week 25 media arts' year-end check": CALENDAR.md has grade 5 media arts year-end in week 32, and no other grade 5 check in week 25 | "and ELD; week 25 holds no other grade 5 check (media arts' year-end check is week 32)." |
| frame.md:64 | FIRM | self-contradiction | "IC3 ... (units 1 to 5)" but unit 3's Practices cell has no IC3 | "IC3 explain and give feedback (units 1, 2, 4, 5)" |
| frame.md:245 | FIRM | self-contradiction | network-diagram "Used again ... mid-year check", but the mid-year check samples a flowchart, the cia-triangle and the system-diagram; E5-SYS-NT-14 is sampled at the year-end check | "mid-year check" changed to "year-end check" |
| frame.md:257 | FIRM | self-contradiction | benefit-risk-chart "Used again ... year-end check", but the year-end check says it uses sentence frames "so session 5's benefit-risk-chart form is not repeated" | "...; the year-end check asks its questions in sentence frames, not the chart" |
| frame.md:85 | FIRM | self-contradiction | "the first sessions of every row are Understanding:" lists units 2 to 5 but leaves out unit 1's three first-teaching sessions | add "unit 1 sessions 1 to 3," |
| frame.md:128 and 264 (unit 4 anchor) | SOFT | consistency | The paper model matches on "size, number of corners, line thickness, tilt", but the anchor counts only size, tilt and thickness. Also, counting corners comes close to "knowing the shape" | Use one feature list for both (drop corners from line 128 or say the anchor's supplied model uses three) |
| frame.md:106-108 | SOFT | precision | E5-ALG-IM-03 ("articulate") is grouped with the "analyze, examine or evaluate" ids | Move it to the "explain, describe" group |
| frame.md:268 (unit 5 anchor) | SOFT | sensitivity wording | "a classmate's real-sounding invented name" could read as a real classmate's name | "an invented classmate's name" |
| frame.md:264 (unit 3 session 6) | SOFT | feasibility | Teams of three each build a component with one device per pair. How the third member gets device time is not said | Say that two team members share a device as driver and navigator, or give each team a device |
| frame.md:309 (For the lead 1) | SOFT | precision | "week 19 or 20 works by moving one unit 3 session ahead of the check": week 20 would need two sessions moved | "week 19 (one unit 3 session moved) or 20 (two)" |
| frame.md:330-336 (For the lead 5) | SOFT | stale | g5-variables-use notes already carry most of the proposed wording | Trim to the part not yet landed |
| frame.md:160-165 (Costs) | SOFT | safety detail | The classroom thermometer type is not named | "a digital classroom thermometer" |

Counts: 5 FIRM, 7 SOFT.

For the layer above: none
For the layers below: none

Checked:
- frames.csv: 5 units, 32 days, 40 min, 1 per week, 32 weeks, year. course-list rows grade:5.
- Days: units 5+5+7+5+6 = 28, plus 2 checks and 2 respond days = 32. Teaching days 3+3+7+5+4 = 22. Unit ranges: 1 to 5, 6 to 10, 11 to 17, check 18 and respond 19, 20 to 24, check 25 and respond 26, 27 to 32. All week and day references fall in range (end-of-unit days 4, 9 and 31; weeks 6, 7 and 21 in the cross-subject tables). Matches calendar.csv rows.
- All 16 rows are placed once and all 19 ids are claimed. No other grade's rows are claimed. No intra-grade assumes. Every grade 4 assumes appears in Seams, and the grade 4 unit days match the grade 4 frame (units 6/4/6/5/7, checks after units 2 and 4). All 16 hands_on match grade 6 rows whose assumes name the grade 5 row.
- All 19 E5 codes and MS-SYS-NT-34 exist, and the statements fit the content. No ~ codes.
- CALENDAR.md: grade 5 core weeks are 10, 11, 16, 17, 21, 22 and 29 to 32. Week 18 holds dance, media arts, theater, visual arts, PE and ELD mid-year checks.
- Math unit 10: days 135 to 149, weeks 27 to 30. Science unit 6: days 100 to 117, weeks 25 to 30. Science meets 4 days a week. 5.OA.B.3 and 3-5-ETS1-3 are described correctly.
- Unit 4 anchor arithmetic: the test triangle matches the circle card on size and tilt (2) and the triangle card on none.
- Costs: 6+4+7+9+4 = 30. Device sessions: 1+7+3+1 = 12 of 22.
- Practice codes match STANDARD.md section 3. Device-only ids (E5-DAT-DC-09, E5-ALG-ML-02) match STANDARD.md "Devices and rooms".
- The safety lines (yarn flat on the floor, ramp on the floor, pretend passwords, drawings only with no camera or microphone, local form with nothing sent off the device) match the row notes.
- Year 6 base-unit and lesson titles are consistent with the archived curriculum's structure.
- No em dashes.

Not checked: scope and sequence, days.csv, unit plans, days.

## Fixed and re-checked
1. Line 306 (For the lead 1): now reads "...physical education and ELD; week 25 holds no other grade 5 check (media arts' year-end check is week 32)."
2. Line 64 (Practices): now reads "IC3 explain and give feedback (units 1, 2, 4, 5)".
3. Line 245 (Models, network-diagram): "Used again" now ends "..., year-end check".
4. Line 257 (Models, benefit-risk-chart): "Used again" now ends "unit 5 sessions 1 to 3 (g5-who-included, g5-use-or-not); the year-end check asks its questions in sentence frames, not the chart".
5. Line 85 (Day kinds): now reads "So the first sessions of every row are Understanding: unit 1 sessions 1 to 3, unit 2 sessions 1 and 3, ...".
`frame.py check`: 0 failures. Status flipped to PASS.

<!-- read-hashes {"frame:computer-science-grade-5": {"docs/courses/computer-science-grade-5/frame.md": "e63b9c60aad72e77"}} -->
