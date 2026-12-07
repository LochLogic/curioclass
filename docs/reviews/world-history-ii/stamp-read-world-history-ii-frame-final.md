STATUS: PASS
Line: frame world-history-ii (trusted final read)

Read cold: docs/courses/world-history-ii/frame.md in full, against its frames.csv and course-list.csv rows, the 43 grade 10 rows of data/progressions/social-studies.csv (nothing excluded at grade 10 in social-studies-excluded.csv), the one-hop rows its seams name, the social studies lens, DEFAULTS.md, the AGENTS.md read and binding rules, and the named Massachusetts, C3 and CCSS literacy codes. The frame matches frames.csv (11 units, 160 days, 50 minutes, 5 a week, 32 weeks, year), places all 43 rows once with exactly their standards, and its handoffs, models and leans match the rows. As found, it failed on two FIRMs: it contradicted wh2-social-movements (it said the progression does not list the grade 5 and 8 civil rights rows among the assumes, which it does, and put their readiness check on unit 8's first day where the row puts it in the last ten minutes of the day before unit 8 opens, and the seam table left both rows out), and it summarized MA.WHII.T5.7d as Palestinians' "flight" only, where the row and standard say they fled or were expelled. Both are fixed in frame.md.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/world-history-ii/frame.md:25 | FIRM | contradicts layer above | "the progression does not yet list them among wh2-social-movements' assumes" is false: the row's assumes are ss5-civil-rights-movements; ss8-civil-rights-laws. "unit 8 opens with a readiness check" contradicts the row's notes (check in the last ten minutes of the day before unit 8 opens, rows used on the movements day) | Replaced with "so a readiness check on them is given in the last ten minutes of the day before unit 8 opens, and they are used on the unit's movements day (wh2-social-movements lists both among its assumes, and its notes set this)." |
| docs/courses/world-history-ii/frame.md:8 | FIRM | contradicts layer above | "opens the unit with a readiness check on its first day (here, unit 8's ...)" conflicts with the row's placement of the check | Now "gets a readiness check before it is used (here, unit 8's grade 5 and 8 civil rights rows, checked in the last ten minutes of the day before unit 8 opens, as wh2-social-movements' notes set it)." |
| docs/courses/world-history-ii/frame.md:27-48 | FIRM | ladder gap in seams | The two earlier-grade assumes of wh2-social-movements were missing from the "Picked up" table (heading also said only "grade 8") | Added rows for ss5-civil-rights-movements and ss8-civil-rights-laws (Unit 8, wh2-social-movements, "content revisited, readiness check before the unit"); heading now "Picked up from World History I and grades 5 and 8". |
| docs/courses/world-history-ii/frame.md:135 (unit 8) | FIRM | sensitivity control / fact against row | MA.WHII.T5.7d given as "Palestinians' loss of land and flight as refugees": drops the expulsions the row ("fled or were expelled") and the standard (Israeli military action) name, softening one side's account on the year's most contested topic | Now "Palestinians' loss of land, flight and expulsion as refugees (MA.WHII.T5.7d)". |
| frame.md, "Leans from the other subjects onto this course" | SOFT | completeness | Lists only the four ELA 10 leans; six other rows lean on wh2 rows (ELD g10-ss-explain, g10-ss-argue; SEL g10-soc-their-view, g10-soc-fair-rules; library g10-lateral-machine-text; science env-human-population, grade 12). Other frames list ELD, SEL and library leans | Add them to the table with the unit and weeks each leans on. |
| frame.md, unit 11 row and shared brief | SOFT | timing | Unit 11 runs days 145 to 157, so history starts it on the last day of week 29; the shared milestones "question and source plan at the start of week 29" and "source list at the end of week 29" fall in history's unit 10 and rest on ELA minutes in paired schools | Say in the History-only note that a history-alone school runs the week 29 milestones from day 145, or that paired schools carry them in ELA. |
| frame.md:9 and unit 10 | SOFT | wording | "where a court has ruled ... Nuremberg" sits in a list about genocide findings; Nuremberg ruled on crimes against humanity, not genocide | Name Nuremberg for crimes against humanity, or move it out of the genocide list. |
| frame.md:10 | SOFT | not verifiable here | ETSU chapter-to-unit map (chapters 6 to 15) not checked against the book | Scope and sequence confirms it from the source folder. |

Counts: 4 FIRM, 4 SOFT.

For the layer above: none. (Note only: wh2-social-movements' notes name specific days, 107 and 117, inside a progression row; the frame now refers to them without day numbers.)

For the layers below: unit 8 plan and days.csv should place the civil rights readiness check in the last ten minutes of the day before unit 8 opens (day 107 by the frame's count), not on unit 8's first day, if they follow the old frame wording.

Checked:
- frames.csv: 11 units, 160 days, 50 minutes, 5 per week, 32 weeks, year; course-list rows grade:10.
- Unit days 15+11+13+16+14+16+15+14+12+11+13 = 150; checks 3+4+3 = 10; total 160 = 32 x 5.
- Week ranges from cumulative days: every unit's and check's stated weeks match (unit 1 days 1 to 15 weeks 1 to 3 ... check 3 days 158 to 160 week 32).
- Line 8's reallocation arithmetic (units 8 and 10 gain 3, units 1 to 3 lose 3) matches current days. Unit 10 budget 1+4+1+1+2+1+1 = 11, matching the row.
- All 43 rows placed exactly once, each unit's standards column equals its rows' standards in order; C3 "owned here" notes correct.
- Every earlier-grade assumes in the seams (after the fix); every hands_on in the handed-on table and each later row assumes its wh2 row back; no unlisted later assumes.
- Models table matches rows' model_in/out by unit.
- All own cross_subject leans listed; ELA 10 and chemistry weeks agree with those frames; shared research brief identical to ELA 10's.
- MA lettered parts quoted (T1.1a to c, T3.2a to d, T3.4a to f, T4.2, T4.3a to i, T4.7a to d, T4.10a to d, T4.15a to f, T5.3a to h, T5.7a to h, T5.11a to k, T6.5, T7.1a to j) match ma-hss-2018.txt; all C3 and CCSS literacy codes exist and match rows' lit tags; no partial codes claimed.
- Dates and facts: Haitian Revolution 1791 to 1804, indemnity 1825, Brazil 1888, Adwa 1896, Herero and Nama 1904 to 1908, Kazakh famine 1930 to 1933, WWII 70 to 85 million dead, Rwanda 1994, Srebrenica 1995 with ICTY and ICJ findings; World History I has 12 check days, unit 6 Black Death, unit 8 Iberia; DESK-ANSWERS q-ss-progression-1 and the BASE-TEXTS ETSU entry exist.
- Sensitivity controls in each unit match the rows' teacher notes (after the T5.7d fix).
- frame.py check: 0 failures for world-history-ii, before and after the edits.

Not checked: scope and sequence, days.csv, unit plans, days.

## Fixed and re-checked
1. Line 8: now "gets a readiness check before it is used (here, unit 8's grade 5 and 8 civil rights rows, checked in the last ten minutes of the day before unit 8 opens, as wh2-social-movements' notes set it)."
2. Line 25: now "so a readiness check on them is given in the last ten minutes of the day before unit 8 opens, and they are used on the unit's movements day (wh2-social-movements lists both among its assumes, and its notes set this)."
3. Seams table: heading "Picked up from World History I and grades 5 and 8"; added "| ss5-civil-rights-movements (Social studies (grade 5)): ... | Unit 8, wh2-social-movements | content revisited, readiness check before the unit |" and the same for ss8-civil-rights-laws (Civics (grade 8)).
4. Unit 8 row: "Palestinians' loss of land, flight and expulsion as refugees (MA.WHII.T5.7d)".
`frame.py check`: 0 failures. Status flipped to PASS.
<!-- read-hashes {"frame:world-history-ii": {"docs/courses/world-history-ii/frame.md": "b70afe9cd752b319"}} -->
