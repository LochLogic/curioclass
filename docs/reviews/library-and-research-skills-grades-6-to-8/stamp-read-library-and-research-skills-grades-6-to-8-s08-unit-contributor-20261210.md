STATUS: FAIL
Line: unit library-and-research-skills-grades-6-to-8 8

I read the written and rendered Unit 8 plan against the frame, scope and sequence, day rows, library progression and subject guidance. As found, the four day rows matched exactly and both owned skills had assessments, but the host cards, image task, course check and shorter schedules needed repairs. Those repairs passed the unit-plan check. The rendered plan still tells the reader that a standard owned by grade 4 will first be assessed after grade 8. Locations in the table refer to the plan as found.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s08.md:6, rendered field 2 line 15 | FIRM | Standard ownership | The generated line calls AASL.VI.A.2 “begun here” and assessed later. The grade 4 owner is `g4-honest-use`, and grade 8 carries it as review. The written explanation at line 10 already gives the correct owner. | In the shared facts renderer, resolve the owning progression row before labeling a carried code. Print “Review of grade 4, g4-honest-use” here. An edit to s08.md cannot replace this generated line. |
| s08.md:89 | FIRM | Evidence for item 1 | The three 1906 entries gave conclusions, and the slips named primary sources, but the entries lacked the references the student was scored on tracing. A student had to infer which passage each editor had used. | Attach the message, p. 1, to Civic File and the report, p. 4, “Lighting” and “Ventilation,” to Workroom Notes and Yard Record respectively. Supply the underlying observations on separate labeled slips. |
| s08.md:12, 89 | FIRM | Image choice and credit | The host assigned a student-drawn lighting diagram. The overview placed credit on day 44 although the day 43 goal requires students to choose the safer use and credit it on their draft. | Give both sets a sketch with express classroom permission and the option to draw from the evidence. Have pairs choose, explain and credit the image on day 43. |
| s08.md:79, 81 | FIRM | Mid-year sample and response | Day 45 reserved eight minutes for an expectation, four findings and an update, but gave no case, findings or scoring key. Day 46 named unit 7 in the grouping instructions without giving that group a repair for a missed prediction or update. | Supply a fresh two-group label trial, four findings, look-fors and contrasting answers. Have the group sort findings against its prediction, revise, then try the shelf-arrow case. |
| s08.md:39, 77, 81 | FIRM | Shorter schedules | In a 35-working-minute period, the two 15-minute cases plus the five-minute sample used all 35 minutes before the deferred self-check. In the shorter year, item 1 still depended on day 44 revision even though that session folds. | Budget 2 + 14 + 14 + 5 = 35 for day 45. In the folded year, exchange written cues and revise and collect the chart on day 43, then share pages and self-check at the opening of day 46. |
| s08.md:40 | SOFT | Scoring consistency | Item 2 gives an accurate model, but “one point per look-for” leaves room for two teachers to count the date, change in count and change in bank coverage differently. | Specify one point for each dated entry traced to its page and one for explaining why the two counts cannot establish the change on the east bank. |

Counts: 5 FIRM, 1 SOFT.

For the layer above: Keep the standard and its grade 4 owner. Correct the shared renderer as described in the first finding. For calendar clarity, qualify the host timing at scope-and-sequence.md:186 and in the day 43 note: “Use the 1906 packet if ELA unit 3 has begun. Otherwise start with the closed waterfall set and keep it through sharing.” The reference-year pack puts the ELA start in week 14, between the two inquiry sessions.

For the layers below: none. The checker printed no Unit 8 section-plan lines.

Late leans

- (d) `g8-fair-use-basics` to `ela:e8-self-generated-research` stands as written. Library retrieves grade 7 image citation and teaches all four fair use factors in week 11. The waterfall packet supports both inquiry sessions if the ELA project has yet to start.

Checked:

- Compared all 24 displayed day-list cells, plus the underlying skills, assessment and retrieval columns. Section 8.1 owns items 1 to 3. Course day 45 scores them, day 46 responds and day 53 samples fair use again.
- Checked both owned phrases, the carried standard, grade 7 prerequisites, grade 9 handoffs, both host options and all ten unit fields. The day 43 strip supports only fair use. The scored comparison runs without it, and it is collected before day 44.
- Solved both comparison cases and weighed the new calendar use. Checked individual evidence on the pair chart, the two fresh exits, teacher look-fors, sample answers, accessible response options, feedback and revision.
- Checked each teaching day's 39 working minutes. For 30 students, 15 pairs share simultaneously in five groups of three pairs. Three four-minute turns fit in 12 minutes. Day 45 needs 38 working minutes plus six for materials. The plan reserves 120 minutes after class for teacher scoring.
- Checked paper and device paths, the stop and reporting steps, privacy, private correction of copying, family options and whose voice each source represents. Roosevelt requested inspection on p. 1 of the June 4, 1906 document. The findings on lighting and ventilation on p. 4 are the investigators' observations. [House Document 873](https://www.govinfo.gov/app/details/SERIALSET-04990_00_00-110-0873-0000), [scan of the cited pages](https://wp-cpr.s3.amazonaws.com/uploads/2019/06/rooseveltletter.pdf)
- Verified the distinction between a measurement and its illustration and the four-factor guidance against the sources named by the plan. [What Is Copyright?](https://www.copyright.gov/what-is-copyright/), [About Fair Use](https://www.copyright.gov/fair-use/)

Not checked: section plans, days, items.

The read found 5 FIRM. Fixed in the unit plan and re-checked:

1. Field 5 now pairs each host entry with its primary-source reference and supplies the three evidence slips.
2. Fields 2 and 8 give both inquiry paths a choice of image and place credit on the day 43 draft.
3. Fields 5 and 7 supply the unit 7 sample and its repair, with fresh cases and scoring examples.
4. Field 7 fits the self-check into the short period and gets revised charts to the teacher before the mid-year check in the folded year.

unitplan.py check: 0 failures on s08.md. Result after fixes: FAIL. The generated grade-ownership error remains.
<!-- read-hashes {"unit:library-and-research-skills-grades-6-to-8:8": {"docs/courses/library-and-research-skills-grades-6-to-8/s08.md": "dae94479fb9c1e6b"}} -->
