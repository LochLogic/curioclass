STATUS: PASS
Line: ss english-language-arts-grade-10 (trusted final read)

I read docs/courses/english-language-arts-grade-10/scope-and-sequence.md in full and the scope columns of all 160 rows of data/plans/english-language-arts-grade-10/days.csv (day, stretch, unit, kind, goal, skills, codes, assess, school_day, note, retrieves; the file holds no day-layer columns yet). I judged them against frame.md, the course's frames.csv and course-list.csv rows, the 26 grade 10 rows of data/progressions/ela.csv (ela-excluded.csv excludes nothing), the cross-subject day maps the scope cites, and the named standards. The scope agrees with the frame on unit count, order, names, day spans, check and respond days, minutes and weeks. Every owned row is placed, taught and assessed, and the arithmetic holds. The read found 8 FIRM faults: three safety controls were missing or on the wrong day, one course-check day claimed grade 10 codes before they were taught, one cross-subject treatment contradicted the frame, two prerequisite/word-family placements in the scope disagreed with days.csv, and two scope claims were wrong (a garbled painter's name and a progression-row attribution). All are fixed in the scope's home. Result after fixes: PASS.

| file:line (or days.csv day N) | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| days.csv day 10; scope-and-sequence.md:65 | FIRM | safety | Frame unit 1 requires the advance note to name Victor's suicidal thoughts in 1818 vol. II, ch. I. Day 10 reads II.1 with no sensitivity flag, and the scope's flag list leaves it out | Day 10 note: add "Sensitivity: Victor's suicidal thoughts in II.1, named in the advance note before reading with the school's support contacts; teacher-guided, no method detail, no personal disclosure." Scope 65: add "Victor's suicidal thoughts in II.1 (day 10)" to the flagged list |
| days.csv day 66; scope-and-sequence.md:89 | FIRM | safety | Frame unit 4: before act 2, the advance note names Portia's self-injury (II.1) with support contacts, and II.1 is read with the teacher. Day 66 reads II.1 with no flag, and the scope leaves out the self-injury | Day 66 note: add the advance-note sentence (Portia's self-injury, the assassination, her reported death, the act 5 suicides, support contacts, II.1 read with the teacher, no method detail, no student asked about self-harm). Scope 89: "Portia's self-injury (II.1, day 66) and her death" |
| days.csv days 101/102 | FIRM | safety | The French-women visit (sexual references, nudity in the canal swim) opens All Quiet ch. VII. I checked the local Wheen text, ch. VII lines 1482 to 2056: the visit is at lines 1506 to 1646. So the episode falls on day 101 ("chapter 7 first half"), but its content flag sat on day 102 | Day 101 note: "the French-women visit (sexual references, nudity) opens the chapter, glossed plainly, no role play". Day 102 note: flag reduced to the gas-attack death in Owen's poem and any remaining sexual reference |
| days.csv day 87 | FIRM | ladder / codes | The course check (assess=course) listed full RI.9-10.4 and RI.9-10.6 before units 5 and 6 teach them. Its own note says it records them as grade 9 partial baseline evidence only | Codes: `~RI.9-10.4; ~RI.9-10.6; RI.9-10.1; RI.9-10.10` |
| days.csv day 111; scope-and-sequence.md:38, 41, 103, 282 | FIRM | contradicts frame | Frame (seam and cross-subject tables) places brief retrieval on day 111 for students who took grade 9 World History I unit 10 (wh1-constitutional-democracy, taught day 145, assessed day 154). Readiness is for students whose last teaching was grade 8 civics. Scope and days.csv gave readiness only, and the scope said no grade 9 teaching existed | Day 111 note: add the World History I retrieval branch in the same ten minutes. Scope 38, 41, 103 and 282 updated to readiness or retrieval by last teaching |
| scope-and-sequence.md:34 | FIRM | scope vs days.csv | Prerequisite table gives the first use of e9-ri-mediums as retrieval on day 128, but days.csv retrieves and first uses it on day 95 (poster comparison, RI.9-10.7) | "Retrieval day 95, before the poster comparison; again day 128" |
| scope-and-sequence.md:213 | FIRM | wrong fact | The painter's name was corrupted to "G?r?me" | "Gérôme's 1867 painting" |
| scope-and-sequence.md:273, 278 | FIRM | scope vs days.csv; unsupported claim | The word-family table put the reproduce family's first placement on day 29, but days.csv places the week 6 slot on day 28. The scope also said grade 10's families sit in e9-l-word-strategies, but they are listed in e10-l-word-strategies | "6 to 9, day 28"; "(e10-l-word-strategies in the ELA progression)" |
| days.csv day 20 | SOFT | codes precision | Day 20 models the 1831 introduction for five minutes, but W.9-10.9b first appears as a code on the day 23 end check | Optional: add W.9-10.9b to day 20 codes |
| days.csv days 1, 61, 78 | SOFT | spelling | Focus words "endeavour" and "honour" keep the anchors' UK spellings | Accept as the texts' spellings, or gloss with US forms |
| scope-and-sequence.md:103 vs 179 | SOFT | precision | "Chemistry's forecast endpoint day 130" sits beside "forecast day 129". Chemistry's unit 9 ends day 130; its forecast end-of-unit assessment is day 129 | Accept; both facts hold |
| days.csv day 93 | SOFT | precision | The goal names Kantorek's persuasion, but ch. III (the day's reading) does not mention him. His speeches are in ch. I | Accept; the goal connects back to ch. I |

Counts: 8 FIRM, 4 SOFT.

For the layer above: none.
For the layers below:
- s01.md to s07.md each hold UK "practises" (7 gate lint lines, already in the baseline).
- The frame's models table has argument-map first used in unit 1, but days.csv retrieves it only on day 135. Unit 1 planning may want a brief retrieval.
- Unit plans for units 1, 4 and 5 should carry the moved or added content notes (days 10, 66, 101/102) and the day 111 World History I retrieval branch.

Checked:
- Days 1 to 160 are numbered with no gaps. Unit day counts are 28/14/15/25/22/16/28 = 148, plus 12 check/respond days = 160. Spans and weeks match the frame (unit 1 weeks 1 to 6 through unit 7 weeks 26 to 31; checks in weeks 9, 18 and 32). school_day is blank and each meeting is a school day. All kinds are valid.
- All 26 grade 10 rows are taught before they are assessed. Every code used is assessed on an end, mid or course day. All lettered parts exist in the CCSS file. Mid-unit assessments fall on days 14 and 140 (units over 25 days). Response is counted once per unit. Readiness is on days 60 and 111.
- Cross-subject day claims match the other courses' days.csv: World History II unit ends (39, 58, 72; unit 11 opens 145; Armenian genocide days 48 and 57), Chemistry unit 9 on days 113 to 130 with the forecast end on day 129, grade 7 history days 125 to 128 and 132, grade 8 civics days 31 to 35 and 46, Algebra I days 50 to 58, World History I days 145 and 154.
- Due days 25/41/83/126/151 fall in weeks 5/9/17/26/31. Seminar pairs are as listed. Day 158 minus day 144 is 14 days.
- Minute ledger rows each sum to unit days x 50, for 7,400 + 600 = 8,000. The 40-minute and shorter-year fold budgets sum correctly. The 30-student panel timing works: 5 x 9 + 5 = 50 minutes, and the 40-minute route is 3 x 10 + 10 = 40. The unit 7 project is 15 + 11 x 50 = 565 minutes.
- Anchor balance is 10/17 = 58.8 percent. Process-piece shares are 3/1/1.
- Frankenstein's 1818 volume/chapter map (I.1 to 7, II.1 to 9, III.1 to 7, with Walton's dated letters) matches days 1 to 22. The Julius Caesar scene map (Portia II.1, the quarrel IV.3, Cassius V.3, Brutus V.5) and the All Quiet chapter contents (ch. 1 to 2 Kemmerich, ch. 9 the French soldier, ch. 10 Albert's amputation and stated intent) match their days.
- Text dates are right: Rizal/Derbyshire 1912, Mhudi 1930 Lovedale, Native Life 1916 and the 1913 Land Act, Chief Joseph in the North American Review, April 1879, Harper 1866, Anthony 1873, Douglass 1865, Four Freedoms 1941, Gérôme 1867, North 1579. The poems, sonnet 64, England in 1819 and The Renunciation (caste and widowhood) are attributed correctly.
- sequence.py check: 0 failures (one note on day 69, Fluency as first use of SL.4/SL.6, which day 69 itself treats as rehearsal after grade 9 retrieval). frame.py check for this course: 0 failures.

Not checked: unit plans, section plans, days, items.

The read found 8 FIRM. Fixed in the scope and re-checked:
1. days.csv day 10 note: advance content note for Victor's suicidal thoughts; scope line 65 flag list.
2. days.csv day 66 note: act 2 advance note including Portia's self-injury; scope line 89.
3. days.csv days 101/102 notes: the French-women and nudity flag moved to day 101, where the episode is read.
4. days.csv day 87 codes: RI.9-10.4 and RI.9-10.6 marked `~` (grade 9 partial baseline).
5. days.csv day 111 note and scope lines 38, 41, 103, 282: World History I retrieval branch added beside grade 8 readiness, as the frame places it.
6. Scope line 34: e9-ri-mediums first retrieval day 95, again day 128.
7. Scope line 213: "Gérôme".
8. Scope lines 273 and 278: reproduce family first placed on day 28; families attributed to e10-l-word-strategies.

SOFT fixes applied: none. Other SOFTs accepted. sequence.py check: 0 failures; gate: 0 new failing lines. Result after fixes: PASS.

<!-- read-hashes {"ss:english-language-arts-grade-10": {"docs/courses/english-language-arts-grade-10/scope-and-sequence.md": "bad78240a5c341d1", "data/plans/english-language-arts-grade-10/days.csv": "72cb363550633c22"}} -->
