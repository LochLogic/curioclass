STATUS: FAIL
Line: unit career-pathways-grades-9-to-12 6

I read s06.md in full, its rendered facts, the frame and scope passages governing unit 6, days.csv, the placed progression rows and their direct prerequisites, the named standards, and the shared unit and career education guidance. The starter had 66 lines with writer placeholders. Its 14 day-list rows were intact, but a teacher could neither administer the readiness check nor score the project. Eight unit-plan faults are fixed. The read remains FAIL because two claims supplied from outside s06.md still contradict the governing records. Locations in the table refer to the plan as found unless marked otherwise.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| frame.md:145, rendered s06.md field 3 | FIRM | Readiness placement | The frame names correlation versus causation for day 80. Its own cross-subject row and the scope put it on day 88. The four day-80 slots in days.csv are already assigned. | Replace the frame's second named readiness skill with g8-cd2-3-facts-for-choices. Keep alg1-correlation-causation as day-88 retrieval. Open. |
| s06.md, rendered field 2:20 | FIRM | Ownership | The generated text says nine carried learner-goal codes begin here and are owned later. The grade 8 rows already own them, and this is the last career education course. | Generate the ownership text from the actual owning grade. For these nine codes print “owned in grade 8 and used again here.” Open. |
| s06.md:5 | FIRM | Pacing | The full-path header says about two meetings a week. The frame and scope specify three. | Correct the full-path header to three 45-minute meetings and give the separate nine-session short path in field 3. Fixed. |
| s06.md:11, 23, 137 | FIRM | Teaching and handoff | Prompts stand in for the inquiry, dated source, standard limits, model withdrawal and handoff. A teacher has no starting case or route from the earlier plan to the defense. | Supply the sourced logistician case, day-specific practice evidence, grade 8 limits, model days, revised resume, private plan and course-check handoff. Fixed. |
| s06.md:32 | FIRM | Readiness and retrieval | The only item row is blank. Neither the ten-minute check nor the scheduled reteach has usable content. | Write four keyed items for day 80, a ten-minute day-81 repair, and prompts with fallbacks for each scheduled retrieval. Fixed in the written plan. |
| s06.md:54, 109 | FIRM | Scored evidence | All 42 day/code mappings lack items. There is no scoring key or plan to get written feedback on every scored piece before revision. | Supply one common 14-cell rubric across three cohorts, paired samples, evidence owners, a draft and feedback schedule, and three keyed data items during desk time. Fixed. |
| s06.md:111 | FIRM | Goal coverage | None of the ten teaching days has an exit or a practice-to-exit map. | Supply a new case, response kind, practice and scoring examples for each of days 81 to 90. Fixed. |
| s06.md:117, 125 | FIRM | Response | The teacher cannot assign the required day-94 groups from a blank error register and response field. | Add error-specific repairs, marking time, four group routes and a 45-minute response. Fixed. |
| s06.md:129 | FIRM | Materials and safe access | The calendar names the day-83 hazard check, but the required tools field supplies neither that procedure nor the day-84 packet or private paper path. | Specify teacher clearance before testing, permitted materials, one packet per pair, private plan handling and accessible presentation modes. Fixed. |
| s06.md:133 | FIRM | Family choice | There is no notice in either language for the day-80 handoff, sensitive-project swap or adult student's decision. | Supply both versions with a same-cluster option, omitted-ID record, direct notice at 18 and voluntary work question. Fixed. |

Counts: 10 FIRM, 0 SOFT.

For the layer above: In the unit 6 row of frame.md:145 replace “and a link in data that is not a cause” in the readiness clause with “and enough facts for a choice (g8-cd2-3-facts-for-choices).” Keep the day-88 Algebra I retrieval. In the shared unit-facts renderer (scripts/unit_skeleton.py:1772), use the progression's ownership for CD3.K3, CD3.A3, ALL1.K8, ALL2.K3, ALL2.A3, CD2.K3, CD2.A3, ALL1.K6 and ALL1.A6. All nine need the earlier-owner wording. The progression and days.csv require no change.

For the layers below: none.

Checked:

- Compared all six printed day-list columns for all 14 days with days.csv. Checked day span, section, kinds, skills, standards, retrievals, scoring days, short path and the day-95 non-repeat.
- Traced all eight assessed learner codes and six assessed practices to evidence, teaching, written feedback, day-90 revision and look-fors. Checked all ten teaching-day exits.
- Checked a class of 30 against the clock. Four two-minute readiness items leave two minutes for handling. Ten four-minute panel slots leave five minutes to open and collect. The three data items and their marking use off-panel desk time. Day 94 totals 45 minutes.
- Checked source geography, year and training-route wording against the US Bureau of Labor Statistics' wage table and entry-route discussion. All other case figures are labeled as invented. [Occupational Outlook Handbook, Logisticians](https://www.bls.gov/ooh/business-and-financial/logisticians.htm)
- Checked the paper test, sensitive-field and privacy controls, grade-12 notice, and bilingual family choice. No course DEFAULTS.md was present.
- Initial unitplan.py lines named s06.md:53 to 56 and 59, then s06.md:60 summarized the remaining writer markers. It also named s06.md:224 for missing Spanish and reported a missing goal map. These are rendered line numbers. Final output: PASS docs/courses/career-pathways-grades-9-to-12/s06.md. No unit 6 section file was named.

Not checked: section plans, days, items.

The read found 10 FIRM. Fixed in the unit plan and re-checked:

1. Corrected the header cadence and distinguished the short calendar.
2. Completed fields 2, 3 and 10 with a dated source, practice limits, model withdrawals and handoffs.
3. Supplied the readiness items, reteach and retrievals in field 4.
4. Completed the panel assessment, written feedback, revision, private scoring and data-item keys in field 5.
5. Added the ten-day goal map with separate practice and exit cases in field 5.
6. Connected field 6 errors to field 7 marking, response time and groups.
7. Specified the paper materials, safety checks and accessible evidence in fields 5 and 8.
8. Added both versions of the family note in field 9.

unitplan.py check: 0 failures on s06.md. Result after fixes: FAIL. The frame readiness clause and generated ownership labels remain open.

<!-- read-hashes {"unit:career-pathways-grades-9-to-12:6":{"docs/courses/career-pathways-grades-9-to-12/s06.md":"bd3aa8e45d29e508"}} -->
