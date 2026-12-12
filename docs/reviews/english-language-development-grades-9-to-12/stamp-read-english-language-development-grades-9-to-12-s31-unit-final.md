STATUS: PASS
Line: unit english-language-development-grades-9-to-12 31

Read cold: docs/courses/english-language-development-grades-9-to-12/s31.md in full with its data facts (plan_facts.py), against the frame row for unit 31 and every frame line naming it (progression handoff, cause chain, e12-seminar and cross-subject rows 486 to 489, grade 12 mid-year check), the scope section for unit 31 and the grade 12 course-level checks, days.csv days 530 to 544 (and 551, 558 to 560), progression rows g12-ma-explain, g12-si-explain, g11-ma-explain and g11-si-explain, the host days the plan cites (Statistics 47 and 48, Calculus 42, Precalculus 50 and 51, Algebra II 106), the ELD approach, lens, defaults and UNIT-PLAN fields. The plan agrees with the layers above: 15 days (understanding 5, fluency 2, application 5, check 2, respond 1), one section, retrieval only on 531 and 537 as days.csv names them, SI Explain taught on 534 and assessed apart from MA on 542 and 543, every interpretive and expressive part sampled, respond on 544, frames withdrawn on the named days. The end test fits its minutes (542: 4 + 9 + 30 + 2 = 45; 543: 1 + 30 + 13 + 1 = 45; respond 4 + 32 + 9 = 45), and every method key computes right (925 / 25 = 37; 120 / 80 = 1.5; cos 5pi/6 = -sqrt3/2; 19 x 7 = 133; 17 / 50 = 34%). Verdict as found: PASS, no FIRM.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s31.md:56 | SOFT | item giveaway | I4 asks for the step "most important for keeping partial recordings out"; only the filter does that, so the stem names the key step and only the "explain its weight" half is measured. | "Name the step in A that most decides what the 34% describes. Explain its weight." Keep the same meets and miss. |
| s31.md:143 | SOFT | time | Each speaker gets 100 seconds for nine prompts (method T1 to T5 and plan P1 to P4); the level 3 and 4 samples run about 140 words, about 85 words a minute. Tight, not impossible; the six-minute triad is set above (see below). | Add: "At levels 1 and 2 hear T2, T5, P2 and P3 aloud and take the rest on paper on 543." |
| s31.md:47, 141 | SOFT | sequence | The first triad on 542 speaks at minute 13, but the plan does not say when students get and read their course slip and the Ren prompt. | In 542's timing: "Hand out the course slip and the Ren card with the archive; speakers in triads 1 to 5 read them during the nine chain minutes." |
| s31.md:174, 181, 183, 184 | SOFT | exits | Exits on 531, 538, 540 and 541 each hold two or three asks. | Split each to one ask (for example 540: "Recast 'Give me the rehearsal dates' for the counselor."). |
| s31.md:28 | SOFT | wording | Host-teacher note "then used those plans" is unclear to a host teacher. | "We followed the Statistics 10 plans with everyone, then each student's own course: Calculus 3 rates, Precalculus 4 exact values, or grade 11 Algebra II 5 combined functions." |

Counts: 0 FIRM, 5 SOFT.

For the layer above:
- data/progressions/eld.csv g12-ma-explain notes give levels 3 and 4 the frame "In order to ___, the first step is ___, which results in ___. This may ___.", off before the end-of-unit task; the frame row for unit 31 and days.csv 530 say levels 3 and 4 write from the cause chain alone. The unit plan follows the frame. Suggested: the owner settles one wording in the progression note (as for g12-sc-explain).
- days.csv day 531 note says "levels 3 and 4: the frames", against day 530's owner-year "no sentence frame". Suggested: "levels 3 and 4: the cause chain's boxes as a reading guide".
- Frame row 31 and days.csv 542 put two talk tasks (a method and a plan) in a six-minute triad, about 100 seconds a student for nine prompts. Suggested owner call: let the plan turn be heard as seated one-to-one briefings (as on 540), or allow 543 to take the plan's spoken part from levels 1 and 2 on paper.

For the layers below: none (no section plan files for unit 31 exist; unitplan.py prints no u31 lines).

Checked:
- Header counts, day span, school days, weeks, section and kinds against days.csv.
- Day list matches days.csv (unitplan.py check PASS).
- Codes per day; SI Explain on 534, 536, 540, 542, 543; retrieval rows and days (531: g11-ma-explain, g11-si-explain, Statistics 10, Calculus 3, Algebra II 5 in 10 minutes; 537: g12-sc-explain three minutes).
- Supports withdrawn by plan: levels 1 and 2 clozes off from 541, bank kept through 543; levels 5 and 6 frame off after 536; word cards withdrawn after 535.
- End-of-unit items I1 to I4, T and W 1 to 5, P and S 1 to 4: look-fors, meets and miss per route, extra level samples for P2; new cases differ from the marquee archive, 536 and 538 cards and exits (rule 4).
- Host day claims in field 10 against those courses' days.csv: right. Precalculus cards use exact values taught on host days 50 and 51 before ELD day 536.
- Minutes on 531, 536, 538, 540, 542, 543, 544; marking time 90 minutes stated.
- Error register A to H with reason and repair; Spanish notes (para incluir, actual false friend, metodo, opcion, tasa de cambio) right.
- Approach fields: hosts, both modes, forms and words, limits, carried and withdrawn, host-teacher note (week 13 matches day 541), change of audience (540), talk about language (541), family note in English and Spanish, sources with logic model line and no effect claimed, sensitive ground (invented student, no documents or eligibility, disclosure steps, language need vs disability).
- Codes exist in wida-2020-words.txt.

Late leans:
- g12-ma-explain leans on math:pc-inverse-trig (Precalculus unit 4, week 12; unit first used week 10): (a), already met. The plan's Precalculus cards and slip use exact values only (pi/6, pi/4, 5pi/6, taught on Precalculus days 50 and 51), never an inverse value, so the row stands without the host lesson. No change.

Not checked: section plans, days, items.

The read found 0 FIRM. Fixed in the unit plan and re-checked: none
unitplan.py check: 0 failures on s31.md. Result after fixes: PASS.

<!-- read-hashes {"unit:english-language-development-grades-9-to-12:31": {"docs/courses/english-language-development-grades-9-to-12/s31.md": "167e8367aeddbf5a"}} -->
