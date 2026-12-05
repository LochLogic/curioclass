STATUS: PASS
Line: ss science-grade-6 (trusted final read)

I read in full the scope and sequence (docs/courses/science-grade-6/scope-and-sequence.md) and all 160 rows of days.csv. I judged them against the frame, the course's frames.csv and course-list.csv rows, and the 14 grade 6 rows of data/progressions/science.csv. For context I also read the science rubric, the science lens, DEFAULTS.md and ngss-pes.txt. Unit count, order, names, day spans, sections, weeks and the course-level check and respond days all agree with the frame. Every owned row is taught and then assessed. The readiness, retrieval and response days sit where the frame and the rows place them, and the safety controls match. The read found two FIRM faults, both in the scope's home: the unit minute ledger used the wrong base time for unit 4, and the unit 4 anchor contradicted the frame. Both are now fixed. The result is PASS.

| file:line (or days.csv day N) | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| scope-and-sequence.md:182, 185, 187 | FIRM | wrong quantity / contradicts frame | The minute ledger gave unit 4's base as 1125 minutes (25 days) and the total base as 7560. It then said the source reduction was 545 minutes and the net margin 240. The frame sets base 6.4 at 26 days (1,170 minutes), the year's base at 7,605 minutes and the margin at 195 minutes (unit 4 gains 30). | Unit 4 base changed to 1170, total to 7605, and the sentence now reads "The source reduction is 590 minutes; ... the frame's net 195-minute margin." Check: 7605 - 7015 = 590, and 785 - 590 = 195 = 7800 - 7605. |
| scope-and-sequence.md:95; days.csv day 92 | FIRM | contradicts frame | The scope and day 92 opened unit 4 on "a marine fossil on a rising mountain". The frame's anchor is the measurements of Mount Everest's changing height and position, compared with other mountains. Its source map says "Lesson 14 introduces the exposed marine fossil". | Scope sentence replaced with: "Measurements of Mount Everest's changing height and position, compared with other mountains, start the inquiry; the exposed marine fossil near its summit waits for lesson 14 on day 114." Day 92 goal now reads: "Observe measurements of Mount Everest's changing height and position and open the question board." |
| days.csv day 48 | SOFT | precision | The frame's design assessment tests each cup against an unmodified cup with the same water amount, starting temperature and interval. A records-only class marks the build-and-test evidence "still due". Day 48 does not name either rule. | Left for the unit 2 plan. |
| days.csv day 42 | SOFT | safety precision | "Vegetable oil" does not say the oil is nut-free. | Left for the unit plan's safety read. |
| scope-and-sequence.md:103 | SOFT | completeness | The frame names lesson 10's condensation from 2 base meetings to day 109. The scope names only lesson 1's condensation. | Accepted. |
| scope-and-sequence.md:31; days.csv day 116 | SOFT | evidence weak | The grade 5 "use" given for s4-hazard-solutions is days 103 to 110, which are a filter design, not hazard solutions. The treatment (retrieval) still matches the frame. | Accepted. |
| days.csv day 62 | SOFT | label | A synthesis day is labeled kind Fluency. | Accepted. |

Counts: 2 FIRM, 5 SOFT.

For the layer above: none.
For the layers below:
- data/plans/science-grade-6/source-map.csv row OSE 6.4 L10 gives "Base duration: 1 meetings", so its unit 4 base sums to 25 meetings. The frame says 6.4 is 26 base days, and that lesson 10 is condensed from two meetings to day 109. This file is in the course's plan folder but outside this read's edit permission, so the lead should correct it.
- Unit 2 plan: carry the unmodified-cup comparison and the "still due" rule into the days 48 and 49 design assessment.
- frame.py prints a note (not a failure) for science-grade-6: "Seams does not name ess-atmosphere-moisture, ess-cascadia-hazard, ..." (the high school ESS hands_on rows).

Checked:
- Days numbered 1 to 160 with no gaps. Stretch values are 1 to 6 and C, and section ranges match the scope's calendar for every unit. The units hold 17 + 34 + 38 + 24 + 20 + 23 = 156 days, the checks hold 4 days, 160 in total. Kinds are among the five valid values. school_day is blank (course day equals school day).
- Weeks: day 17 in week 4, 51 in 11, 89 in 18, 90 in 18, 91 in 19, 115 in 23, 135 in 27, 158 in 32, 159 in 32.
- Minutes: units 1 to 6 have base times of 810, 1665, 1890, 1170, 945 and 1125 against local 850, 1700, 1900, 1200, 1000 and 1150. That is a gain of 40, 35, 10, 30, 55 and 25, as the frame says. Retained plus added equals local for each unit, and the column totals are 7015 and 785. Unit 6: 1025 + 125 = 1150, with 125 = 10 + 50 + 15 + 10 + 20 + 20.
- Base lessons: 8 + 18 + 22 + 14 + 10 + 14 = 86. Unit 5's lesson map totals 20 local days.
- Readiness falls on days 1, 51, 91 and 115 (last 10 minutes), with responses on days 13, 54, 93 and 117. Retrieval falls on days 2, 18, 52, 84, 94, 116, 128, 136, 141 and 144. All of these match the frame's seams and the rows' handoff notes.
- Each owned row's expectation is taught before it is assessed: days 17, 44/51, 75/89, 115, 134/135 and 148/155. Course check 1 (day 90) samples units 1 to 3, and check 2 (day 159) samples plate, layer, hazard, signal and cell records, as the frame says.
- All 21 PE codes exist in ngss-pes.txt. MS-PS4-2 and the ETS1-1, ETS1-2, ETS1-4, LS1-2, LS1-3, LS1-8 and day 37 PS1-4 starts all carry `~`, and none is claimed complete.
- Shorter path: ten folds of 50 minutes take 8,000 to 7,500 minutes over 150 days, and every fold day has a blank assess cell. The 40-minute check panels sum to 40 minutes.
- Safety matches the frame and rows: flashlights only, no lasers, beams below eye level; water at 40 degrees Celsius or cooler, dispensed by the teacher, with goggles; no glass in student designs; teacher-only dry ice, never sealed, with ventilation and a printed-observation default; no helium cylinder; never looking at the sun; staying indoors in storms; no acids or flames in unit 4; prepared slides, plant and pond samples only, with no body fluids or cheek swabs; non-graphic disaster and injury content with a step-out route; no disability simulations.
- Facts: 4.6-billion-year Earth; the 2011 Japan earthquake and tsunami; the Galveston 1900 hurricane; earthquakes not predictable in time and place; onion cells in salt water showing membrane versus wall.
- The ELA (59 to 60, 109 to 110) and math (80, 118) check days were checked in their days.csv; science day 90 overlaps none of them. Grade 5 day claims at days 20, 34, 75, 78, 86 to 92 and 103 to 110 were checked against science-grade-5 days.csv.

Not checked: unit plans, section plans, days, items. The social studies check days (71 to 72, 114 to 115) were not checked because that course has no days.csv.

The read found 2 FIRM. Fixed in the scope and re-checked:
1. scope-and-sequence.md minute ledger: unit 4 base 1125 to 1170, total 7560 to 7605, reduction 545 to 590, margin 240 to 195.
2. scope-and-sequence.md unit 4 storyline and days.csv day 92 goal: the anchor now matches the frame (Everest measurements; the marine fossil in lesson 14).
SOFT fixes applied: none. Other SOFTs accepted. sequence.py check: 0 failures; gate: 0 new failing lines. Result after fixes: PASS.

<!-- read-hashes {"ss:science-grade-6": {"docs/courses/science-grade-6/scope-and-sequence.md": "7ce40853099d830a", "data/plans/science-grade-6/days.csv": "0c1b90c84b17f0d6"}} -->
