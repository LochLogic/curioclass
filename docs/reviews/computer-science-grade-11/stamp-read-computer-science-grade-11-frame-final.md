STATUS: PASS
Line: frame computer-science-grade-11 (trusted final read)

Read docs/courses/computer-science-grade-11/frame.md in full against its frames.csv and course-list rows, all 13 grade 11 rows of data/progressions/computer-science.csv, the assumed and handed-on rows one hop out (grades 8, 9, 10, 12), the grade 10, 9 and 8 frames' unit tables for the seam day ranges, the CSTA id, statement and specialty files, STANDARD.md, the lens, CALENDAR.md and calendar.csv. The frame agrees with frames.csv (6 units, 64 days, 45 minutes, 2 a week, 32 weeks, year). It places every owned row once, claims the 12 grade 11 HS ids and 4 S1 ids correctly, and gets the seams, checks and arithmetic right. As found, it had three FIRM faults. Unit 4 session 9 freezes the models and runs them on the final test pile, which needs the model tool, but the session was not a device lesson and the Devices bullet stopped at session 8. Unit 4 told pairs to split their session 8 dataset while the Curio Class list supplied it already split. The Seams table said g8-design-for-all's readiness results shape unit 6 session 2, but the unit row puts that in session 1. All three are fixed in frame.md.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| frame.md:273 (unit 4, Session 9) and :127 (Devices) | FIRM | part cannot run as stated; internal contradiction | Session 9 runs each frozen model once on its final test pile, which needs the model-training tool, but the session was not a device lesson and Devices listed only "unit 4 sessions 5 to 8" | "Session 9 (device): each model frozen ..."; Devices "unit 4 sessions 5 to 9 (a model-training tool)" |
| frame.md:273 (unit 4, Curio Class writes) | FIRM | internal contradiction | Session 8 has pairs split the chosen dataset into three piles (as the row's "set aside training, comparison and sealed final cases" asks), but the supplied datasets were "each already split into its three piles" | "the three task datasets, each ready for pairs to split into its three piles" |
| frame.md:216 (Seams, g8-design-for-all) | FIRM | internal contradiction | Seams said the day 54 readiness results "shape session 2", but unit 6 session 1 says they shape the who-can-use-it talk | "its results shape session 1" |
| frame.md:209 (Seams, g10-clean-text) | SOFT | seam not echoed below | Seams names a clean-text retrieval in unit 4 session 4, but unit 4's session 4 text lists only the compare-algorithms retrieval | Add "retrieval cleans three messy rows (g10-clean-text)" to unit 4 session 4, or drop "again in unit 4 session 4" |
| frame.md:273 (unit 4, Session 7) | SOFT | precision | "only changes that improve both fairness and accuracy are kept" is stricter than the row ("judge changes in fairness and accuracy"). A rebalance can trade one for the other, and then pairs keep nothing | "changes are kept or dropped by their effect on group results and overall accuracy, with the reason" |
| frame.md:273 (unit 4, Session 9) | SOFT | load | A 33-minute device lesson holds the final run, the claim test, the report draft and each student's own claim paragraph | Scope writer to time it; move the report draft's non-claim parts to session 10 if needed |
| frame.md:271 (unit 2, Session 7) | SOFT | device path | Judging keyboard use and plain messages in an unplugged session leans on session 6's device results | Name that session 7 judges from session 6's recorded results or printed screens |
| frame.md:106 (Day kinds) | SOFT | labeling | Unit 3 session 3 (first change of encoding in the chart tool, marked "device, modify") is counted as fluency | Call it understanding or modify, or say the encoding was taught in session 2 |
| frame.md:274 (unit 5, Session 5) | SOFT | earlier-course reliance | Retrieval of grade 7 unit 3's data sovereignty case is covered by a card only, not by the readiness pattern the frame uses for rows two or more grades back | Fine as a case, not a row; optionally say it is not an assumed row, as the g8 debate line does |

Counts: 3 FIRM, 6 SOFT.

For the layer above: none
For the layers below: none found (scope and sequence not opened). Its unit 4 must now mark session 9 as a device lesson and have pairs split the session 8 datasets themselves.

Checked:
- frames.csv: 6 units, 64 days, 45/45 minutes, 2 per week, 32 weeks, year; course-list rows grade:11. frame.py notes 58 in units plus 6.
- Units 9+13+10+12+7+7 = 58. Teaching 7+11+10+10+5+7 = 50; 4 end-of-unit plus 4 check = 8 assessment; 6 respond; 50+8+6 = 64.
- Unit day ranges: 1 to 9, 10 to 22 (end-of-unit 21, respond 22), 23 to 32 (weeks 12 to 16), check 33 and 34 (week 17), respond 35 (week 18), 36 to 47 (end-of-unit 46, respond 47), 48 to 54 (weeks 24 to 27; end-of-unit 53), 55 to 61 (day 57 in week 29), check 62 and 63 (weeks 31 and 32), respond 64.
- Core check weeks for grade 11 match CALENDAR.md (US history I 10, 19, 32; physics 13, 22, 32; Algebra II 14 to 15, 22 to 23, 32; English language arts 16, 24, 32). Week 17 is free of core checks. us1-progressivism is unit 8, weeks 25 to 28, before day 57.
- All 13 grade 11 rows are placed once. Twelve HS Foundational ids plus 4 S1 ids; the ~ partials (HS-ALG-PS-03, HS-PRO-PD-14, HS-SOC-HU-44, HS-SOC-CE-45) are named as review or first look, never claimed. No S2 or X ids. Every code exists, and each statement fits the content.
- In-grade order: HS-ALG-ML-07 data review (sessions 2 and 3) comes before the ML-08 build (session 5); the rebalance (session 7) comes after the baseline (session 6).
- Every assumes appears in Seams. Grade 10 last-use units and days match the grade 10 frame (unit 1 days 1 to 11, unit 2 12 to 20, unit 3 21 to 28, unit 4 32 to 41, unit 5 42 to 53, unit 6 54 to 61). g9-data-and-people is grade 9 unit 4; g8-design-for-all is grade 8 unit 1; g8-emerging-debate is grade 8 unit 5. Each hands_on matches the grade 12 rows' assumes.
- Specialty I budget: 1.5 + 1.5 + 1 + 0.5 = 4.5 of 50 teaching days, 9 percent. Costs 4+6+6+6+3+4 = $29. Check sittings add to 35 task minutes each (25 + 10; 12 + 13 + 10).
- Practices list in the brief matches the Units table's Practices column, unit by unit.
- Facts: NIST SP 1270 (March 2022); the EEOC technical assistance (May 2023, removed January 2025); NCDJ style guide; the GIDA CARE Principles address; USIDSN; UN Global E-waste Monitor 2024; EPA recycling pages; Washington's E-Cycle law under the Department of Ecology; NOAA CDO daily summaries; the three states of data; preventive, detective and corrective controls; the threats' CIA ratings; Python None for the second-largest function; the validation versus sealed test pile reasoning; the chart conventions.
- Safety and privacy lines: no real system probed, no live generated-text tool, no accounts, no student handwriting or face, the health disclosure steps carried, and the CARE pack read first for the Native content.

Not checked: scope and sequence, days.csv, unit plans, days.

## Fixed and re-checked
1. Unit 4 session 9 is now a device lesson: "Session 9 (device): each model frozen and run once on its final test pile ...". The Devices bullet now reads "unit 4 sessions 5 to 9 (a model-training tool)".
2. Unit 4 Curio Class writes: "the three task datasets, each ready for pairs to split into its three piles".
3. Seams g8-design-for-all: "... 'who can and cannot use this kiosk, and why?'; its results shape session 1".
`frame.py check`: 0 failures. Status flipped to PASS.

Final message to the lead: STATUS: PASS. 3 FIRM found and 3 fixed, 6 SOFT. The fixes: unit 4 session 9 is now a device lesson (and in the Devices list), the session 8 dataset split no longer contradicts itself, and the g8-design-for-all seam session matches unit 6. For the layer above: none.

<!-- read-hashes {"frame:computer-science-grade-11": {"docs/courses/computer-science-grade-11/frame.md": "e0d258da3d00faea"}} -->
