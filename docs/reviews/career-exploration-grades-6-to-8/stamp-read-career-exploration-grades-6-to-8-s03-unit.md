STATUS: FAIL
Line: unit career-exploration-grades-6-to-8 3

I read Making and building with its rendered plan facts, the course frame and scope, the unit's day and progression rows, and the named career education standards and planning guidance. As found, the starter had the correct day list but no usable readiness check, assessed work or family note. Its response schedule also contradicted its own day list. Nine faults were fixed in s03.md. The remaining fault is a calendar figure copied from days.csv that disagrees with both green parent documents. Locations in the table refer to the plan as found.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s03.md:116 | FIRM | Parent agreement | The mandatory day 40 row starts SEL unit 13 on school day 3. The frame and scope start it on day 13. Editing the copy alone would break the word-for-word day list. | Correct days.csv:41 from “school days 3 to 25” to “school days 13 to 25”, then refresh the copied row and reread. Open. |
| s03.md:50 | FIRM | Assessment | All 19 code rows were empty. The teacher could neither administer the four unseen decisions and required short prompts nor judge the revised work. | Supply the prompts, keys, section ownership, separately scored plan and practice evidence, look-fors, and contrasting samples. |
| s03.md:32 | FIRM | Readiness | Day 30 reserved ten minutes but provided no questions, keys or reteach. The retrieval prompts were also blank. | Supply the two keyed readings, a ten-minute day 32 reteach and prompts for the scheduled retrievals. |
| s03.md:85 | FIRM | Calendar | Field 7 took ten minutes from day 45 for unit 4 readiness. The day 45 row explicitly reserves that check for day 47. | Put readiness on day 47 and use day 45 for response and private plan revision. |
| s03.md:11 | FIRM | Teaching and handoff | The inquiry, models and handoffs were writer prompts. The unit gave no way to teach the timeline before running the line or to carry the three draft decisions and attachments through written feedback. | Specify the cases, model withdrawal, field decisions, collection and feedback days, portfolio choice and later use. |
| s03.md:72 | FIRM | Daily evidence | No exit or practice shape was supplied for any of the 13 teaching days. | Give each day a single fresh exit, matching goal verb, distinct practice and scoring example. |
| s03.md:78 | FIRM | Marking and response | The blank error register and marking instructions provided neither a basis for forming the required groups nor time for the teacher's private scoring. | Connect lettered errors to repairs, separate marking from response, and budget the assessment, private marking and four-group response. |
| s03.md:91 | FIRM | Field-task feasibility | The scissors rules existed in the day list, but the blank supplies field gave no classroom setup, paper access or way to fit the two trials, written work, cleanup and collection. | Give six tables of five the printed materials and a timed line routine, with seated cutting, a precut option and counted returns. |
| s03.md:95 | FIRM | Family access and privacy | Day 31 sent home a family note that existed in neither language. No voluntary alternative to asking about someone's actual work was available to families. | Write English and Spanish notes with an optional work question, trusted-adult, invented-worker and public-profile paths, and the student's sharing choice. |
| s03.md:99 | FIRM | Occupational evidence | The unit promised national figures and training comparisons but identified no dated figure for its opening job card and no source for the seven cost and time examples. | Anchor the job cards to the cited federal profiles and May 2025 wage data. Identify sources to check for each training route, rights, verification status and the remaining production work. |

Counts: 10 FIRM, 0 SOFT.

For the layer above: In data/plans/career-exploration-grades-6-to-8/days.csv:41, change “SEL unit 13, school days 3 to 25” to “SEL unit 13, school days 13 to 25” to match frame.md:130 and scope-and-sequence.md:126. Then refresh the day 40 copy in s03.md. Separately, in frame.md:110 change “Samples units 4 to 6” to “Samples units 1 and 3 to 6” to match the items already listed in that cell and scope-and-sequence.md:218. The detailed year-end item list is teachable as written.

For the layers below: none.

Checked:

- Compared all 15 copied day rows word for word, including the safety notes. Checked section 3.1, the 8 understanding, 5 application, 1 check and 1 respond days, the shorter path, readiness, retrieval and both course-level checks.
- Checked 16 placed skills, 19 assessed codes, and the reciprocal links on all 28 one-hop progression handoffs. Compared cluster and practice IDs and the nine learner-goal codes with their named standards. The course has no DEFAULTS.md.
- Worked the four fixed-key items: 18 seconds per piece, 54 tiles, Oak at 36 minutes and 2 gallons, and $370 in 2026. Checked the teacher-judged samples and the written feedback available before day 43. The US median wages on the inspector, electrician and logistician profiles agree with the cited May 2025 figures.
- Checked time for 30 students. Day 34 takes 4 + 8 + 7 + 10 + 11 + 5 = 45 minutes. Day 43 takes 5 + 10 + 12 + 13 + 5 = 45. Day 44 takes 3 + 12 + 20 + 5 + 5 = 45. The teacher's 5 × 30 = 150 minutes of marking is after class. No readiness minutes come out of day 45.
- Checked both family notes, private plan handling, the unranked routes, disability representation, sources for sensitivity and safety, and the printed alternative to the shared screen. The as-found unit check flagged writer prompts, the missing Spanish note and the missing goal map. The final check printed PASS for s03.md and no unit 3 section-file findings.

Not checked: section plans, days, items.

The read found 10 FIRM. Fixed in the unit plan and re-checked:

1. Field 5 now maps all 19 assessed codes to prompts or revised evidence with keys and scoring criteria.
2. Field 4 now supplies day 30's check, day 32's reteach and the scheduled retrievals.
3. Field 7 moves the next readiness check from day 45 to day 47.
4. Fields 2 and 3 now trace teaching, model withdrawal, feedback, portfolio and plan handoffs.
5. Field 5 now supplies the 13 teaching-day exits, practice shapes and examples.
6. Fields 6 and 7 now connect errors to response groups and budget assessment, private marking and response.
7. Field 8 now specifies materials, access, hazards, controls and the timing of the second production trial.
8. Field 9 now gives families the unit note and optional work question in both languages.
9. Field 10 now identifies dated evidence, sources to check, sensitivity and safety questions, and materials still to make.

unitplan.py check: 0 failures on s03.md. Result after fixes: FAIL.

<!-- read-hashes {"unit:career-exploration-grades-6-to-8:3": {"docs/courses/career-exploration-grades-6-to-8/s03.md": "aa1450c6088405c8"}} -->
