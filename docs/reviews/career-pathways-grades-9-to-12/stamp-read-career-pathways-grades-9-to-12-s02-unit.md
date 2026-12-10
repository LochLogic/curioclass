STATUS: FAIL
Line: unit career-pathways-grades-9-to-12 2

The cold read covered Unit 2 in source and rendered form, its frame, scope, 29 ledger rows, the progression rows and handoffs it uses, the named standards and the unit-plan guidance. As found, the day list matched the ledger, but the plan had 292 writer placeholders and could not be taught or scored from its checks. Six hard faults were fixed in the unit plan. The Education teaching slot and two errors in the generated facts still require changes outside it.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| scope-and-sequence.md:139, cte.csv:137, s02.md:511 after fixes | FIRM | Education teaching time | Each student must teach a 15-minute lesson to a small group. In a shared Education class of 30, ten trios running at once need three turns, or 45 minutes. Day 14 also reserves 10 minutes for flagged students' reteach and five for collection. Even day 23 has at most 40 minutes before collection, with planning, pre/post comparison and revision still due. | Give Teaching two Education slots, retaining each learner's full lesson and both checks. Proposed slot and ledger edits are below. |
| s02.md:47 in the rendered plan, field 2 | FIRM | Indicator ownership | The generated gloss says the eight carried learner indicators begin here and are owned later. For example, the grade 8 general-skills row owns CD4.K3/A3 and hands them directly to the grade 10 row. | Render the grade 8 ownership and the higher-demand Pathways use for these eight codes. The authored field now explains the handoff. |
| s02.md:236 in the rendered plan, field 5 | FIRM | Assessment minutes | Each generated time note assigns three minutes to the items collectively. The three ledger notes give each of four to six unseen items about three minutes. | Render 12 to 18 minutes for one selected cluster's short items on each check day. Keep the revised performance and marking time separate. |
| s02.md:56 as found | FIRM | Checks and coverage | All 267 day/code placements pointed to empty assessment rows. A teacher had neither a new case nor a key for the chosen cluster. | Use the 72 keyed data readings, numbered once, and route them by cluster and owner on days 21, 30 and 40. Give a distinct keyed reading for each leave-out swap. |
| s02.md:336 as found | FIRM | Scored evidence | The rubric, anchors and feedback steps were placeholders. A plan choice could have received credit without a reason, and a chosen piece could have hidden a missing practice. | Return written feedback before revision. Score the revised piece, studied-cluster plan lines, practice attachments and learner lines against P1 to P9, each with look-fors and contrasting samples. |
| s02.md:33 as found | FIRM | Readiness and retrieval | Day 12 had one blank row. The starter also claimed its check omitted the 14 cluster handoffs, although the scope explicitly samples the map once. | Give the four keyed readings in ten minutes, model missed readings on day 14 and teach the other assumed work in its assigned slot. Supply the retrieval prompts and responses. |
| s02.md:12 and 338 as found | FIRM | Instruction and daily evidence | Instructions to the writer stood in for the teaching sequence, withdrawal of models and evidence for 25 teaching days. The plan gave no way to carry a particular field decision into the student's plan and portfolio. | Name the three sections, model the routine, map the progression tasks to the 72 sub-clusters and specify the unaided product on each teaching day. Mark the short path and course-check handoffs. |
| s02.md:360 as found | FIRM | Sensitive participation | The day list promised advance notice, but field 9 was blank. Neither families nor students 18 or older had a usable note or the omitted IDs. | Give English and Spanish notices before the chosen blocks, list the applicable IDs and same-cluster alternatives, and send the notice directly to students 18 or older for their own choice. |
| s02.md:344 and 352 as found | FIRM | Marking and response | The empty error register and response allocation left no way to mark 30 performances, form groups from evidence, or carry a miss into the scheduled response. | Key the short items, read the rubrics privately after class, name the time for each and use up to four repair groups on the allotted days. |

Counts: 9 FIRM, 0 SOFT.

For the layer above: In scope-and-sequence.md line 139, change Education's six-slot sequence to Teaching, Education Administration, Teaching, Early Childhood, Learner Support, Learner Support. Align Education's slot-3 skills/codes and notes on days 16, 25 and 34 in days.csv to Teaching. Keep the failed-first-try goal there by testing a revised teaching move. Reserve one 15-minute turn on slot 1 and two on slot 3 in parallel trios, with checks, comparison and revision budgeted; preserve 90-second packet check-ins on day 32 and plan peer audiences for mixed packets. The progression's 15-minute lesson stays intact. In the shared plan-facts renderer, label CTE's eight carried learner indicators as owned in grade 8 and used again in Pathways. For the three Unit 2 check days render four to six items at three minutes each, 12 to 18 minutes per student.

For the layers below: none.

Checked:
- Exact match for all 29 day-list rows, including goals, complete codes and notes. Checked sections, day kinds, skills, check days, the 20-session path, grade 8 handoffs and course-check seams. The course has no DEFAULTS.md.
- Compared the placed codes with the two named standards files and the direct progression links. Checked 25 teaching-day exits, 72 fresh readings, six replacement readings, and 87/87/93 day-code references. Only the student's studied cluster is administered at each check.
- Checked the answer arithmetic, revised work, portfolio selection, access and response groups. Six readings at three minutes take 18 minutes. Each packet check-in half-round takes 15 × 90 seconds, or 22.5 minutes.
- Checked source/year and geography, training routes, employer budgets, privacy, stereotypes, sensitive swaps, and school-equipment controls. Verified the 2024 US nursing-assistant median and the entry-education labels against the published federal table cited in field 10. The other check figures are labeled as invented for practice.
- Initial checker diagnostics named s02.md at rendered lines 11, 130, 131, 132, 133 and 136 (292 writer placeholders in total), line 557 (missing Spanish note), and field 5 (missing goal map). The final checker printed PASS for s02.md and no Unit 2 section-file diagnostics.

Not checked: section plans, days, items.

The read found 9 FIRM. Fixed in the unit plan and re-checked:
1. Field 5 supplies the keyed bank, six alternatives and ownership indexes for all three assessments.
2. Field 5 specifies written feedback, revision and the evidence, look-fors and two scoring samples for each teacher judgment.
3. Field 4 supplies four readiness items, the reteach and in-course retrieval.
4. Fields 1 to 3 and the field 5 goal map connect the daily field decisions to the private plan, portfolio and later checks. Field 10 supplies the source and year distinctions.
5. Fields 8 and 9 make the advance bilingual notice, leave-out decisions, same-cluster alternatives and hands-on controls explicit.
6. Fields 6 and 7 pair each error with a repair and separate classroom marking, teacher scoring and response time.

unitplan.py check: 0 failures on s02.md. Result after fixes: FAIL.

<!-- read-hashes {"unit:career-pathways-grades-9-to-12:2": {"docs/courses/career-pathways-grades-9-to-12/s02.md": "238d8f5e3580c216"}} -->
