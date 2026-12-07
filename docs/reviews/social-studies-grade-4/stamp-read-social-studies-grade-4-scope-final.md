STATUS: PASS
Line: ss social-studies-grade-4 (trusted final read)

Read cold: docs/courses/social-studies-grade-4/scope-and-sequence.md in full and every row of data/plans/social-studies-grade-4/days.csv (scope columns only: day, stretch, unit, kind, goal, skills, codes, assess, school_day, note, retrieves), judged against frame.md, the course's rows in frames.csv and course-list.csv, the 17 grade 4 rows of data/progressions/social-studies.csv (none excluded at grade 4), the social studies lens, DEFAULTS.md, AGENTS.md "What a read fails on" and "Layers align up", the MA 2018 grade 4 code texts and CALENDAR.md's grade 4 check weeks. The scope agrees with the frame on units, order, names, day spans (16, 22, 18, 20, 24, 26, 24 = 150 plus 10 course-level = 160), checks, respond days, the mid-unit assessment in unit 6, minutes and weeks. Every owned row and code is taught before it is assessed, and the dates and facts are right. The read found 6 FIRM faults, all places where the scope and days.csv contradict each other or the scope makes a claim days.csv does not carry out. All 6 are fixed in the scope's home. Verdict after fixes: PASS.

| file:line (or days.csv day N) | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| scope-and-sequence.md:78 / days.csv day 102 | FIRM | scope and days contradict | Scope says the day 102 assessment asks for "three gains dated and mapped". Day 102's goal and note ask for four ("four mapped gains align with section check"). | Scope: "three gains" changed to "four gains". |
| scope-and-sequence.md:48 / days.csv days 29, 37 | FIRM | scope and days contradict | Scope says MA.4.T1.3's report and presentation are scored from days 27 to 28. Day 37's note scores the revised report and repeated oral finding from day 29, after written feedback. | Scope: "(days 27 to 28)" changed to "(drafted and given on days 27 to 28, revised and given again on day 29 after written feedback)". |
| scope-and-sequence.md:14, 119 / days.csv days 13, 119, 120 | FIRM | scope and days contradict; part cannot run | Scope lists 14 days as marked "compressible (shorter block)". Days 13 and 119 carried no such mark. Day 119 is a full 40-minute day: its records are revised and scored inside day 120's 35 assessment minutes, so folding it into day 120's opening cannot run. | days.csv day 13 note: "compressible (shorter block); " added at the start. Scope: day 119 taken out of both lists (now 13 marked days). The shorter route now folds nine days and is called "About 151 days". Day 119 is named as staying, with the reason. |
| days.csv day 14 / scope-and-sequence.md:16 | FIRM | scope and days contradict | Scope says the five writing steps are named in the note column, with step 1 on day 14. Day 14's note did not name it. | days.csv day 14 note: "writing step 1: one modeled paragraph on a full frame; " added at the start. |
| days.csv day 112 / scope-and-sequence.md:15 | FIRM | assumes order; scope and days contradict | ss4-states-and-statehood assumes ss3-state-constitution. The scope says every assumed grade 3 row opens as a retrieval task named in the note column, but no day named this row. | days.csv day 112 note: "retrieval task on grade 3 ss3-state-constitution (every state has its own constitution); " added. retrieves: "ss3-state-constitution". |
| days.csv days 3, 11, 68, 144 / scope-and-sequence.md:17 | FIRM | safety control not carried | Scope says each day with Native, hard-history, exclusion or disaster content says "sensitivity read" in its note. Four days did not: day 3 (naming Native nations' lands), day 11 (Native nations as nations), day 68 (disease and the population collapse) and day 144 (the region's peoples, Native nations included). | days.csv: a "sensitivity read (docs/pipeline/briefs/sensitivity-read.md) with the unit plan: ..." note added at the start of each of the four days. Scope: "each teaching day", and the four days added to the record. |
| days.csv days 65 to 72 | SOFT | precision | Day 78 assesses judging a ruler's aim from a source clue for two voyages (progression row ss4-exploration). No goal on days 65 to 72 names that step, though day 65 teaches the aims and s04 practices it on days 66 to 72. | None. Left for the unit plan. |
| days.csv day 109 | SOFT | precision | Day 120 asks students to locate the national capital (MA.4.T4b.1). Day 109's goal names only the states and capitals, though u06-1 teaches D.C. on day 109. | None. |
| days.csv day 148 | SOFT | precision | MA.4.T4d.4's examples are "hurricanes and drought". The Southwest goal names drought and wildfires. Drought meets the "such as" examples. | None. |
| days.csv days 60, 65, 73, 80, 81, 93, 107, 108, 121, 124, 126, 137, 152, 155 | SOFT | consistency | The note names a retrieval task but the retrieves column is empty. | None, except day 112, which was already being edited. |
| days.csv day 42; day 135 | SOFT | wording | Day 42's goal does not say it opens the unit question, though the scope says each unit's first day does. Day 135 is a respond day with an empty assess column (day 136 has "observe"). | None. |

Counts: 6 FIRM, 5 SOFT.

For the layer above: The frame (Units, unit 5) and the progression row ss4-mexico-lands place Mexico's former northern boundary over "today's seven states" (Texas, New Mexico, Arizona, California, Colorado, Utah, Nevada). Under the 1819 Adams-Onís line, small parts of present-day Wyoming, Kansas and Oklahoma also lay inside it. The scope and day 87 only list the seven states and do not claim the list is complete, so nothing in the scope is false. The frame and progression wording could say "chiefly" or name the small parts.

For the layers below:
- s04.md line 50 quotes the old day 78 goal ("say why rulers paid for them"). days.csv now says "use a source clue to judge a ruler's aim". s04's item Q3 already does the latter.
- The unit plans should confirm the new sensitivity notes on days 3, 11, 68 and 144, and the ss3-state-constitution retrieval on day 112.
- s01 should keep day 13 short enough to fold into day 12.
- Gate lint: a UK spelling "centre" in u04-5/assessment-sources.md (baseline line).

Checked:
- Day counts: 16+22+18+20+24+26+24 = 150; course-level days 39 to 41, 104 to 106, 133 to 136 = 10; total 160, numbered 1 to 160 with no gaps. Kinds and assess values are valid.
- Weeks at 5 days a week: unit 1 weeks 1 to 4, unit 2 weeks 4 to 8, unit 3 weeks 9 to 12, unit 4 weeks 12 to 16, unit 5 weeks 16 to 21, unit 6 weeks 22 to 27, unit 7 weeks 28 to 32. Check 1 is in week 8 (respond day 41 in week 9), check 2 in week 21 (respond 106 in week 22), check 3 in week 27 (day 136 in week 28). These match CALENDAR.md, and the stagger against math (12, 23, 31), science (10, 19, 30) and ELA (16, 32) holds.
- Each check comes two days after an end-of-unit assessment (37 to 39, 102 to 104, 131 to 133).
- Each unit's codes in the scope match the frame and the progression rows. Every MA grade 4 code (T1.1 to T4e.5) and owned C3 code is on a teaching day before the assessment that asks it.
- Dates: Texas independence 1836, annexation 1845, war 1846 to 1848, Alaska 1867, Hawaii overthrow 1893 and annexation 1898, Puerto Rico 1898, Civil War 1861 to 1865, Long Walk 1864, Chinese Exclusion Act 1882, Johnstown Flood 1889, Mexica capital 1521, Coronado 1540 to 1542, Cartier's third voyage 1541 to 1542.
- Safety controls: no role play; the informed action is the student's choice and sending it is optional; no student is asked about family disaster, immigration or legal status; the paper path holds.
- Leans' day ranges match the frame. sequence.py and frame.py report 0 failures for this course.

Not checked: unit plans, section plans, days, items.

The read found 6 FIRM. Fixed in the scope and re-checked:
1. scope-and-sequence.md: day 102's assessment now says "four gains".
2. scope-and-sequence.md: the unit 2 product scoring now names day 29's revision.
3. Compressible days: day 13 is marked compressible in days.csv; day 119 is taken out of both scope lists, and the shorter route is now nine folded days, about 151 days.
4. days.csv day 14: the note names writing step 1.
5. days.csv day 112: the note and retrieves column carry the ss3-state-constitution retrieval.
6. days.csv days 3, 11, 68 and 144 carry sensitivity-read notes; the scope's sensitivity bullet now says "teaching day" and records these four days.

SOFT fixes applied: "neighbour" changed to "neighbor" in the shorter-path line I was already editing. Other SOFTs accepted. sequence.py check: 0 failures (the existing day 36 note line is unchanged); frame.py check: 0 failures for the course; gate: 0 new failing lines. Result after fixes: PASS.

Final message to the lead: STATUS: PASS. 6 FIRM (all fixed), 5 SOFT. The FIRM faults were scope and days.csv disagreements: four vs three gains on day 102, unit 2 product scoring day, the compressible-day lists (day 13 unmarked; day 119 cannot fold into day 120), a missing writing step 1 note, a missing ss3-state-constitution retrieval, and four Native or hard-history days without sensitivity notes. Files changed: docs/courses/social-studies-grade-4/scope-and-sequence.md, data/plans/social-studies-grade-4/days.csv (days 3, 11, 13, 14, 68, 112, 144). sequence.py: 0 failures; gate: 0 new failing lines. For the layer above: the frame and progression say "seven states" for Mexico's old boundary, but parts of Wyoming, Kansas and Oklahoma were inside it too.

<!-- read-hashes {"ss:social-studies-grade-4": {"docs/courses/social-studies-grade-4/scope-and-sequence.md": "2ef76a78d45ac9bd", "data/plans/social-studies-grade-4/days.csv": "3b55591bf77818d4"}} -->
