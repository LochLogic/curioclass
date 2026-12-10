STATUS: FAIL
Line: unit career-pathways-grades-9-to-12 6

I read the applied-project plan in full with its rendered facts, the frame and scope provisions for unit 6, the day ledger, the progression handoffs, the named standards and the career education planning requirements. The cold read found seven hard faults. Five were corrected in the unit plan. The frame and scope still disagree about day 80, and the rendered plan still misstates ownership of nine indicators. Locations below refer to the text as found.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| frame.md:145, scope-and-sequence.md:82, s06.md:32 | FIRM | Readiness | The frame's unit row puts correlation versus causation on day 80. The scope specifies source checking and evidence sufficiency for the two grade 8 slots. The day 80 ledger expressly reserves correlation versus causation for day 88. | In the frame row, replace “a link in data that is not a cause” in the readiness sentence with “enough facts for a choice (g8-cd2-3-facts-for-choices).” Keep the day 88 retrieval. |
| s06.md:18, rendered field 2 | FIRM | Standards ownership | The rendered facts say nine K and A indicators begin here and are owned and assessed later. Their grade 8 progression rows own them. The grade 10 rows carry them, as the written plan correctly says. | For those carried CTE codes, render “owned in grade 8 and practiced again here,” deriving the owner from the progression. |
| s06.md:41 | FIRM | Grade 9 handoff | The placement note changes the grade 8 prompts to retrieval but still sends a grade 9 class into an Algebra I retrieval without first teaching the distinction required by frame.md:167. | Model a second explanation for a shop's delivery and return counts before asking about routes. Use the grade 9 presentation model on portfolio day. |
| s06.md:61, 118 | FIRM | Feedback before scoring | The practice attachments were scheduled for revision without a written feedback step on each. The shortened schedule also collected portfolio choices without scheduling the separate list of four employer-facing methods and examples scored by item 2. | Collect and comment on the three practice attachments and the employer examples before plan day. Schedule them on days 86 and 89 on the full path and days 82 and 88 on the nine-session path. |
| s06.md:61, 118 | FIRM | Folds in a shortened year | The collection instructions require day 87 even when the six-session loss folds it away. With ten sessions lost, day 85's effects map also loses its work period. | Collect the two learning reflections on day 86 after the replan. When day 85 folds, map effects on day 83 after the second test. |
| s06.md:133 | FIRM | Short-path scoring | Item 10's only meeting example gives a measured second result. The nine-session path asks students to describe that trial on paper, so they have no second measured result to offer. | Keep the full-path second test. Give credit on the short path for a specific change and proposed test grounded in the first result, with a matching sample. |
| s06.md:127 | FIRM | Lateral-reading key | The meeting sample says both reports repeat the ad's completion claim. The assigned packet has one report that agrees and one that disputes it. | Model tracing the disagreement to the register: 64 entered and 41 finished. Use the two counts to rate the ad. |
| s06.md:41 | SOFT | Reteach timing | “Three on a changed line for each missed move” can be read as three minutes per move. | Specify three minutes total for practice, within five minutes of modeling and two minutes of checking. Fixed on the line edited for grade 9. |
| s06.md:152 | SOFT | Day 82 exit | A student can name layout A by elimination. The look-for expects reasoning about both limits, but the prompt asks only for a recommendation. | Ask for a one-sentence justification of the layout using both cost and changeover time. |

Counts: 7 FIRM, 2 SOFT.

For the layer above: Correct the readiness phrase in frame.md:145 as specified in the first finding. In the shared plan-facts output, show grade 8 ownership for CD3.K3/A3, ALL1.K8, ALL2.K3/A3, CD2.K3/A3 and ALL1.K6/A6. The progression already records the correct ownership.

For the layers below: none.

Checked:

- All 14 day-list rows match days.csv word for word. Section 6.1 owns every panel item. Days 91 to 93 assess, day 94 responds, and check 2 reuses the panel record unscored.
- Checked the four readiness items, ten teaching-day exits, fourteen rubric cells, three short data keys, teacher-judged samples, and the route from practice through feedback, revision and scoring.
- Four readiness items at two minutes plus two minutes for papers fit ten minutes. Each shortened work session totals 45 minutes. Ten four-minute panel slots plus five minutes for opening and collection fit 45 minutes. Students answer and mark the short items during their desk time.
- Checked paper tests, the hazard check before testing, public and private portfolio materials, panel questions, bilingual family choices, the same-cluster swap and direct choice for students 18 or older.
- Verified the May 2025 US median wage of $82,320 for logisticians and the entry-route qualification. [US Bureau of Labor Statistics, Occupational Outlook Handbook](https://www.bls.gov/ooh/business-and-financial/logisticians.htm)
- Checked all ten unit fields and the subject approach. No course DEFAULTS.md was present. The checker printed no section-file lines for this unit.

Not checked: section plans, days, items.

The read found 7 FIRM. Fixed in the unit plan and re-checked:

1. Field 4 gives the grade 9 first-teaching example and presentation handoff.
2. Field 5 schedules written feedback on the practice attachments and employer examples before revision and scoring.
3. Field 5 moves reflections and effects work to the sessions that meet when six or ten course sessions are lost.
4. Item 10 gives a scoring rule and meeting sample for the paper second try.
5. Item 4 models checking conflicting reports against the original register.

unitplan.py check: 0 failures on s06.md. Result after fixes: FAIL.
<!-- read-hashes {"unit:career-pathways-grades-9-to-12:6": {"docs/courses/career-pathways-grades-9-to-12/s06.md": "dae1f01b20c802c6"}} -->
