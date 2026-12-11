STATUS: PASS
Line: unit health-grades-3-to-5 12

The cold read found a starter plan with a correct five-day list. Its assessment rows named the standards but contained no tasks, and the teacher had no prompts, scoring guide or route from rehearsal to independent performance. I read the complete plan with its rendered facts against the grade 4 frame, scope, day rows, linked progression skills, named standards and health planning requirements. Seven hard faults made the original plan unusable. All seven were fixed in s12.md and the revised plan passed the contributor read. Locations in the table refer to the plan as found.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s12.md:47 | FIRM | Assessment | All four indicator rows end in writer placeholders. There is no task or key for either half of setting and respecting limits, refusal across settings, the speak-up plan, or explaining the team message. The two facts and valuing are also untested. | Supply items 1a to 7, all owned by 12.1, with unseen cases, one performance or explanation per prompt, look-fors, contrasting responses, private accommodations and a separate score for each card. |
| s12.md:10 | FIRM | Instructional sequence | The objectives, modeling, practice and transfer are prompts to the writer. Nothing in the teaching fields shows how a newcomer learns the refusal before being assessed or how pairs practice the new advocacy skill. The handoff and materials fields are also blank. | Model limits on day 50 and the full refusal on day 51. Rehearse on day 52. Model advocacy on 52 and give the card to pairs on 53. Withdraw refusal on 53 and advocacy on 54, as the scope specifies. Supply realistic cases, paper materials and the incoming and returning uses. |
| s12.md:68 | FIRM | Individual evidence and response | There is no plan for one teacher to hear 30 individual refusals, mark the other work or select a repair. Field 6 has only an empty error row. | Use two stations for five pairs on day 53 and ten pairs on day 54 while classmates work. Budget moves, reading, writing and collection. Record each refusal once, mark the sheets privately and use one error-specific retry at the next lesson's exit. |
| s12.md:35 | FIRM | Retrieval | Four openers name the previous learning but give the teacher neither a prompt nor an action on a miss. | Put the five-minute prompt, expected response and same-day model or retry beside each of the four retrieval days. Include the full refusal model when grade 3 SEL was missed. |
| s12.md:54 | FIRM | Daily evidence | The instruction to create a goal map is the entire field. There is no independent exit on any teaching day. | Map days 50 to 53 to four produce exits. Write E50 to E53 with new cases, teacher look-fors and two sample responses for each. |
| s12.md:80 | FIRM | Evidence for health facts | The only figures behind the grade 4 norm describe middle school. Past-month vaping and lifetime tobacco use measure different things. No source supports the secondhand-smoke line in the original plan. | Ground the plain-word norm in the ABCD cohort at ages 9 to 10, label the two NYTS figures as older-student background, and source the smoke-free choice to CDC's May 2024 public-places guidance. |
| s12.md:76 | FIRM | Family access | A writer placeholder leaves no English or Spanish home task and no instructions for sending the two advance notices the day list assigns to day 53. | Supply both language versions with a school-adult option. Specify the two notices, dates to localize, preview, private leave-out process and recipient. |
| s12.md:5 | SOFT | Calendar labels | The header calls 98 to 118 “school days” and the table starts at school day 248. The scope's calendar formula reconciles the numbers, but the plan does not label the two counts. | Name grade 4 school days 98 to 118 and band school days 248 to 268 together in the header. |

Counts: 7 FIRM, 1 SOFT.

For the layer above: In the grade 4 source note at frame.md:61, scope-and-sequence.md:341 and days.csv:52, add “For the grade 4 plain-word norm, see Doran et al. (2025), ABCD baseline, ages 9 to 10. The National Youth Tobacco Survey figures describe grades 6 to 8.” Field 10 supplies the age-matched evidence, so the unit can teach the existing goal. [Doran et al., methods and table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC12312093/)

For the layers below: none.

Checked:

- All six printed cells in each of the five day rows match days.csv verbatim. Section 12.1 owns all five days. The four Understanding days have retrieval only, and day 54 is the sole Check.
- Four owned progression skills, five assumed grade 3 rows and six receiving grade 5 rows. The SEL handoff, day 59 sampling and carried refusal record agree with the course layers. The speak-up card follows the scope's explicit day 54 exception.
- All four NHES indicators, seven named HECAT outcomes, dated health facts and the health approach fields. The NYTS source measures and age bands agree with [FDA's 2025 results](https://www.fda.gov/tobacco-products/youth-and-tobacco/results-annual-national-youth-tobacco-survey-nyts) and [CDC's 2024 table 1](https://www.cdc.gov/mmwr/volumes/73/wr/mm7341a2.htm).
- Blind-solved the unit-plan items against the teaching cases and keys. Checked the no-card performances, separate facts and valuing, usable refusal without a reason, alternate case, nonspoken responses, disclosure route, and advance notices two and four weeks ahead.
- For 30 students, the two station groups take 7.5 and 15 minutes of direct observation, plus 1.5 and 3 minutes for movement. The second group works within the 24-minute independent block. Opening and collection add 6 minutes, totaling 30. After-class marking and the next lesson's private retry are counted separately.
- The initial checker reported writer placeholders, a missing Spanish family note and a missing goal map for s12.md. The final line was `PASS docs/courses/health-grades-3-to-5/s12.md`. No line named a unit 12 section file.

Not checked: section plans, days, items.

The read found 7 FIRM. Fixed in the unit plan and re-checked:

1. Field 5 now contains the complete day 54 assessment and scoring guide.
2. Fields 2, 3 and 8 give the teaching sequence, handoffs, card dates, materials and safeguards.
3. Fields 6 and 7 assign each error a repair and each refusal an observation slot.
4. Field 4 now supplies all four retrieval prompts and same-day responses.
5. Field 5 and the merged section fields supply the goal map, exits and independent examples.
6. Fields 2 and 10 now distinguish the children's age norm from the survey background and source both facts used on the check.
7. Field 9 now gives the bilingual home task and the two advance notice arrangements.

unitplan.py check: 0 failures on s12.md. Result after fixes: PASS.
<!-- read-hashes {"unit:health-grades-3-to-5:12": {"docs/courses/health-grades-3-to-5/s12.md": "ca982788379861e2"}} -->
