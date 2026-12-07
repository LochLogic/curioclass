STATUS: PASS
Line: frame civics-government-and-civic-life (trusted final read)

Read cold: docs/courses/civics-government-and-civic-life/frame.md in full (no DEFAULTS.md exists for the course), against its frames.csv and course-list.csv rows (`grade:8`), all 27 grade 8 rows of data/progressions/social-studies.csv (none excluded at grade 8 in social-studies-excluded.csv), the one-hop grade 5, 6 and 7 rows they assume and the grade 9 to 12 rows they hand on to, the ELA and math rows the cross-subject table names, the social studies lens, AGENTS.md's read and rule bullets, and the MA 2018, C3 and CCSS literacy codes the frame names. As found, the frame was sound in its arithmetic, row placement, standards, sequencing and sensitivity controls. It had four FIRM faults: an incomplete list of retrieval-task units that contradicted the unit 2 row and the seams table; a list of courses that read the founding documents which named ELA 9 (its row reads the Gettysburg Address and Washington's Farewell Address) and left out ELA 10 and World History I (both of which do read them), with the cross-subject paragraph also crediting ELA 9 with the Declaration; and Government and Economics given as "grade 11 or 12" in two places where course-list.csv and the rows say grade 12. Verdict as found: FAIL on those four. All four are fixed in frame.md, so the read is now PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| frame.md:15 | FIRM | self-contradiction | The retrieval-task units are listed as "(units 1, 3 and 7)", but unit 2's row (ss8-articles-convention, ss5-constitution "opens with a short retrieval task"), unit 2's "Why" cell and the seams table all give unit 2 a retrieval task. | "(units 1, 2, 3 and 7)" (done) |
| frame.md:49-50 | FIRM | claim the source does not support | "read seven times across Curio Class (ELA 8, this course, ELA 9, ...)". e9-ri-purpose-rhetoric reads the Gettysburg Address and Washington's Farewell Address, not these documents. e10-ri-seminal-documents reads the Declaration, and wh1-constitutional-democracy reads the Constitution and Bill of Rights; the list leaves out both, as well as grades 3 and 5. | "read again and again across Curio Class (after grades 3 and 5: ELA 8, this course, World History I, ELA 10, ELA 11, US History I, ELA 12, Government)" (done) |
| frame.md:194 | FIRM | claim the source does not support | "ELA 9 e9-ri-purpose-rhetoric (the Declaration)": the e9 row does not read the Declaration; ELA 10 does. | "ELA 9 e9-ri-purpose-rhetoric (seminal US speeches), ELA 10 e10-ri-seminal-documents (the Declaration in its liberty set)" (done) |
| frame.md:113-114, 136 | FIRM | contradicts layer above | Government and Economics are given as "grade 11 or 12", but course-list.csv rows 56 and 57 and every gov-/econ- row say grade 12. The header also leaves out World History II (grade 10), though the table below hands on to wh2-social-movements and wh2-global-problems. | Header: "World History I (grade 9), World History II (grade 10), US History I (grade 11), US History II (grade 12), and US Government and Politics and Economics (grade 12)"; line 136: "before Government in grade 12" (done) |
| frame.md:174 | SOFT | precision | Check 1 is labeled "mid-year", but it falls on days 48 to 51 of 160. | "(early year)" or "(fall)" |
| frame.md:164 | SOFT | typo | Unit 6 "What students learn" has a doubled comma: "over time,, argued". | Delete one comma. |
| frame.md:165 | SOFT | consistency | Unit 7's teacher note reads "with a link to each state's standards", while line 31 says "a link to each state's own pages". | "a link to each state's own pages" |
| frame.md:160 vs 74-79 | SOFT | consistency | Unit 2's sensitivity read names "Native nations' own accounts studied first", but the sensitivity-reads bullet lists only slavery sources for unit 2. | Add the Native sources for unit 2 (the Declaration's grievance) to the bullet. |
| frame.md:149 | SOFT | precision | Models table: source-sourcing "comes from ss7-research-greek", but that row has source-sourcing only in model_in; its model_out rows in grade 7 are ss7-indus-valley and ss7-buddhism-empires. | "ss7-buddhism-empires, ss7-research-greek" |
| frame.md:164 | SOFT | pacing | Unit 6 leaves about 8 of its 19 days (days 77 to 84, including the readiness check) for secession, five amendments, three acts and the 2015 ruling before the 9-day research block. It can run at 50 minutes because grade 5 met the story, but it is tight. | The unit plan should watch this; no frame change. |

Counts: 4 FIRM, 6 SOFT.

For the layer above:
- ss7-athenian-democracy (grade 7) and ss8-civic-action disagree on D2.Civ.9 depth. The grade 7 row says it "compares three procedures ... and runs one class deliberation"; the grade 8 row says grade 7 "ran one deliberation procedure" and grade 8 "compares deliberative procedures". Suggested change to the ss8-civic-action depth line: "D2.Civ.9 in grade 7 compared three procedures and ran one; grade 8 compares procedures for a public problem, runs the one the class judges fits, and judges which suits which question." This does not stop the frame, which follows its own row.

For the layers below:
- The ELA 8 unit and day windows in the cross-subject table (ELA unit 2 days 31 to 62, unit 3 days 63 to 88, publishing on day 84, unit 5 days 129 to 156) were not checked against the ELA 8 frame.
- Unit 6's research block (days 85 to 93) and its 8-day content run, for the scope and sequence to confirm.

Checked:
- frames.csv matches the frame: 10 units, 160 days, 50 minutes, 5 sessions a week, 32 weeks (5 x 32 = 160), full year. Unit days 15+15+17+12+13+19+20+11+14+12 = 148, plus 3 course-level checks x (2 check days + 2 respond days) = 12, for 160. No unit is over 25 days, so none needs a mid-unit assessment.
- The day ranges fit: unit 1 is days 1 to 15, unit 2 16 to 30, unit 3 31 to 47, check 1 48 to 51, unit 4 52 to 63, unit 5 64 to 76, unit 6 77 to 95, check 2 96 to 99, unit 7 100 to 119, unit 8 120 to 130, unit 9 131 to 144, check 3 145 to 148, unit 10 149 to 160. Every day reference falls in its unit's range: the audience booked by about day 130 (end of unit 8), action on day 158 or 157, research days 85 to 93, unit 7's sub-blocks 5+3+4+6 plus assessment and respond day = 20.
- All 27 grade 8 rows sit in exactly one unit. Each unit's "Owned standards" cell equals the union of its rows' codes, and its C3 cell equals the D-codes it owns. All 56 MA.8 codes are covered: the 6 lettered parts (T5.6a to c, T6.8a to c) are carried by their parents, as the frame states. Every C3 and CCSS RH/WHST code named exists. D2.Civ.9.6-8 is in ss7-athenian-democracy.
- Every assumes from grades 5 and 7 appears in the seams table. Readiness checks (units 2 and 6) and retrieval tasks match the rows' handoff kinds. Every hands_on target exists and assumes back. The models table matches model_in and model_out, apart from the one SOFT above. No intra-grade assumes exist.
- The cross-subject leans match the e8 and m8 rows' cross_subject cells.
- Facts verified: the Haudenosaunee six nations and the Grand Council at Onondaga; Franklin's 1751 letter to James Parker; the 1988 congressional resolution; the Medicine Creek Treaty of 1854 and the Nisqually, Puyallup and Squaxin Island tribes; the Declaration's last grievance naming Native peoples with a slur; Marbury (1803); Plessy (1896); Brown (1954); Barnette overruling Gobitis; the 19th (1920) and 26th (1971) Amendments; the ADA (1990); the 1977 Section 504 sit-in; Massachusetts Constitution (1780), Article 16 on the press; the Bill of Rights (1791); the 22nd Amendment's terms; Article III tenure.
- Sensitivity and safety controls match the row notes: slavery named plainly, Dred Scott's language summarized, the slur not printed or read aloud, no role play, no questions about immigration status, party, family or family finances, a paper path for all online work, and school-mediated action.
- No em dashes, US spelling, and "Curio Class" in full in the edited lines. `python -X utf8 scripts/frame.py check`: civics-government-and-civic-life 0 failures (before and after the edits).

Not checked: scope and sequence, days.csv, unit plans, days.

## Fixed and re-checked
1. Line 15: "opens as a retrieval task inside a day (units 1, 2, 3 and 7)."
2. Lines 49-50: "The Declaration, the Constitution and the Bill of Rights are read again and again across Curio Class (after grades 3 and 5: ELA 8, this course, World History I, ELA 10, ELA 11, US History I, ELA 12, Government)."
3. Line 194: "ELA 9 e9-ri-purpose-rhetoric (seminal US speeches), ELA 10 e10-ri-seminal-documents (the Declaration in its liberty set)."
4. Lines 113-114: "Handed on to World History I (grade 9), World History II (grade 10), US History I (grade 11), US History II (grade 12), and US Government and Politics and Economics (grade 12)". Line 136: "before Government in grade 12;".
`frame.py check`: 0 failures. Status flipped to PASS.
<!-- read-hashes {"frame:civics-government-and-civic-life": {"docs/courses/civics-government-and-civic-life/frame.md": "e7100e2e20501a20"}} -->
