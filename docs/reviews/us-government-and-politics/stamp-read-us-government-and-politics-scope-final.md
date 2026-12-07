STATUS: PASS
Line: ss us-government-and-politics (trusted final read)

Read cold: docs/courses/us-government-and-politics/scope-and-sequence.md in full and every row of data/plans/us-government-and-politics/days.csv (scope columns), against the frame, the course's frames.csv and course-list.csv rows, all 19 `gov-` progression rows (and the earlier rows their assumes and handoffs name), the social studies lens, DEFAULTS.md and the standards files for every code used. Unit count, order, names, day spans, check and respond days, weeks, check-set additions (5 of 7), ladder order and codes all hold. The read found six FIRM faults, all in the readiness and retrieval claims: four days.csv rows contradicted the scope's readiness table, the frame ("units 8 and 9 open with retrieval tasks only") and the progression rows' maintained-skill handoffs, and two lines (one in each file) said ss8-civil-rights-laws is unused between grade 8 and this course, though wh2-social-movements (grade 10) assumes it. All six are fixed in the scope's home; verdict after fixes: PASS.

| file:line (or days.csv day N) | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| days.csv day 6 | FIRM | false fact | Readiness check note says ss8-civil-rights-laws is "grade 8; no course between uses it"; wh2-social-movements (grade 10) assumes it | Now "(grade 8; last used in grade 10, two grades back)" |
| scope-and-sequence.md:39 | FIRM | false fact | "civil rights laws, untouched since grade 8" (same fault) | Now "civil rights laws, last used in grade 10 (two grades back)" |
| days.csv day 46 | FIRM | contradicts scope, frame, progression | Unit 6 readiness check also lists ss8-editorial-analysis "(last used grade 9)"; the scope table checks only ss8-elections-parties, and the frame and gov-media-democracy call it a maintained skill kept in use through grade 11 (retrieved on day 52) | Clause removed; the note names only ss8-elections-parties |
| days.csv day 63 | FIRM | contradicts scope, frame, progression | assess `readiness` and a unit 8 readiness check on ss8-election-info "(last used grade 8)"; the scope says unit 8 has no readiness check, the frame says unit 8 opens with retrieval only, the progression calls the row a maintained skill, and day 64 retrieves it | assess cleared; the sentence removed |
| days.csv day 73 | FIRM | contradicts scope, frame, progression | assess `readiness` and a unit 9 readiness check on ss8-civic-action and wh2-global-problems; the scope and frame say unit 9 has retrieval only (both maintained skills) | assess cleared; the sentence removed (the day still confirms team readiness, as the scope says) |
| days.csv days 74, 77 | FIRM | scope and days disagree | The scope table puts unit 9's retrieval (civic action, global problems) "inside days 74 and 77"; neither day carried it | One retrieval-task sentence added to each note |
| scope-and-sequence.md:33 | SOFT | wording | Ideologies "0 added days of its own" yet counted as 1 of the 7 addition days (line 114); the arithmetic holds | Accepted |
| scope-and-sequence.md:22 / days.csv day 52 | SOFT | completeness | Day 52's retrieval of ss8-editorial-analysis is not in the unit 6 row of the readiness and retrieval table | Accepted |
| days.csv day 56 | SOFT | precision | The reteach station is ten minutes; the frame's brief says "one-lesson reteach station" (its seam table just says "reteach station day 56") | Accepted |

Counts: 6 FIRM, 3 SOFT.

For the layer above:
- gov-ideals-gap (progression notes) calls ss8-civil-rights-laws "dormant knowledge", but wh2-social-movements (grade 10) assumes it. The readiness check is still right (two grades back for a grade 12 student). Only the wording of the handoff is off.
- scripts/sequence.py rule 2 now prints non-blocking notes asking for readiness checks in units 6, 8 and 9 (ss8-editorial-analysis, ss8-election-info, ss8-civic-action, wh2-global-problems). Its one-hop "used" count cannot see the progression's "maintained skill, kept in use" handoffs, which the frame follows (units 8 and 9: retrieval only). Owner call: either the tool learns maintained handoffs, or the progression's "kept in use" claims are confirmed. For example, only wh1-sources-and-interpretations assumes ss8-editorial-analysis, and no grade 9 to 11 row assumes ss8-election-info.

For the layers below:
- Day 33's note: "an unused dated excerpt of the 2021 order or 2025 rescission" names no order. Unit 4's plan and the day should name it.
- Unit plans s06, s08 and s09, if they describe the readiness checks this read removed on days 46, 63 and 73, should follow the corrected days.

Checked:
- Units 9, in the frame's order with its names. Day spans 1-6, 7-15, 16-22, 23-35, 38-46, 47-55, 56-63, 64-71 and 74-80 give 6, 9, 7, 13, 9, 9, 8, 8 and 7 = 76 unit days. Course checks are days 36-37 and 72-73, for 80 days in all, 50 minutes, 5 a week, 16 weeks (frames.csv: 9, 80, 50, 5, 16, fall).
- Weeks by (day-1)//5+1 are correct on every unit heading. The checks fall in weeks 8 and 15, and days 79 and 80 in week 16.
- Every unit has one end day and the next day as respond; none is over 25 days. Course checks: day 36 course/37 respond, day 72 course/73 respond.
- Check-set additions with no home code: days 2, 18, 23, 24 and 50 = 5 of 7, matching the frame.
- All 19 gov- rows are placed. Every owned code is taught before its end-of-unit day. All 79 codes in days.csv exist in ma-hss-2018.txt or c3-indicators.txt. The lettered parts T2.8a-f, T2.10a-d and T4.6a-e match the standard's text.
- Readiness timing: days 1 (unit 1), 6, 15, 22, 37, 46 and 55 hold the checks, with reteach on days 2, 12, 17, 24, 39, 48 and 56. Retrieval is on days 7, 9, 27, 43, 47, 52, 59, 64, 65, 67, 74 and 77.
- Prior use was checked against the progression's assumes. ss8-three-branches was last used in grade 9 (wh1-constitutional-democracy), wh1-philosophies-of-government in grade 10, and ss8-courts-review, ss8-press-freedom and ss8-news-literacy in US History I.
- Facts checked: McCulloch 1819; Worcester 1832; Betts 1942; Gideon 1963; Schenck 1919; Brandenburg 1969; Plessy 1896; Brown 1954; Minersville 1940; Barnette 1943; Youngstown 1952; Near v. Minnesota 1931; Pentagon Papers 1971; Citizens United 2010; Sedition Act 1798; UDHR 1948; the Massachusetts constitution of 1780; the court plan of 1937; the 1973 firing of the special prosecutor; the War Powers Resolution of 1973; the Security Council's 15 members, 5 permanent with a veto; more than 570 federally recognized tribes; Medicine Creek Treaty nations (Nisqually, Puyallup, Squaxin Island); Federalist 70 and 78.
- Safety controls match the frame: Since Time Immemorial credit on day 20, sensitivity flags, no family voting or status questions, surveys through the school, adult-mediated contact, no student account or public posting, the declining route and partial D4.8, and NML.T5.1, T5.3, T5.4 and T5.5 partial on the paper path.
- sequence.py check: 0 failures, before and after. frame.py check: us-government-and-politics 0 failures.

Not checked: unit plans, section plans, days, items.

The read found 6 FIRM. Fixed in the scope and re-checked:
1. days.csv day 6 note: ss8-civil-rights-laws now "last used in grade 10, two grades back".
2. scope-and-sequence.md line 39: "untouched since grade 8" now "last used in grade 10 (two grades back)".
3. days.csv day 46 note: the ss8-editorial-analysis readiness clause removed.
4. days.csv day 63: assess `readiness` cleared and the unit 8 readiness sentence removed.
5. days.csv day 73: assess `readiness` cleared and the unit 9 readiness sentence removed.
6. days.csv days 74 and 77 notes: a retrieval-task sentence on ss8-civic-action and wh2-global-problems added.
SOFT fixes applied: none. Other SOFTs accepted. sequence.py check: 0 failures, with 4 non-blocking rule 2 notes (see For the layer above); gate: 0 new failing lines (0 failing findings, 4 new note lines, not blocking). Result after fixes: PASS.

Final message to the lead: STATUS PASS. 6 FIRM (all fixed), 3 SOFT. The FIRMs were readiness and retrieval claims that contradicted the frame and progression: false readiness checks on days 46, 63 and 73, missing unit 9 retrieval on days 74 and 77, and ss8-civil-rights-laws wrongly called unused since grade 8 (day 6 and scope line 39). Files changed: docs/courses/us-government-and-politics/scope-and-sequence.md and data/plans/us-government-and-politics/days.csv. Gate: 0 new failing lines (4 non-blocking rule 2 notes, from sequence.py's count missing maintained handoffs, flagged for the layer above).

<!-- read-hashes {"ss:us-government-and-politics": {"docs/courses/us-government-and-politics/scope-and-sequence.md": "8f29f5bd81875020", "data/plans/us-government-and-politics/days.csv": "ac8b88b3c9ce2af2"}} -->
