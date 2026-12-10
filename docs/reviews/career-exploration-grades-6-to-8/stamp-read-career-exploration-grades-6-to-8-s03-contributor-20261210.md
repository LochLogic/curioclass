STATUS: FAIL
Line: unit career-exploration-grades-6-to-8 3

I read Making and building in full with its rendered facts, course frame, scope and sequence, 15 day rows, progression handoffs, named standards and subject guidance. The cold read found six FIRM findings. Five were repairable in the unit. One remains because the required verbatim day list carries a different SEL start day from the frame and scope. Locations below refer to the text after fixes.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s03.md:208 | FIRM | Cross-subject calendar | The day 40 note puts SEL unit 13 on school days 3 to 25. The frame at line 130 and scope at line 126 both say 13 to 25. Editing the plan's copy would break its word-for-word agreement with days.csv. | In the source note change “school days 3 to 25” to “school days 13 to 25”, then refresh the copied day row. Open for the layer above. |
| s03.md:49 | FIRM | Short-path readiness and timing | The nine-session path folds away day 32, the only scheduled reteach. Day 34 becomes the second meeting. Adding 10 minutes to its existing 45 would take 55, even before accounting for the original timed run. | Put the reteach first on short-path day 34 and give all six tables a 35-minute production and cleanup schedule. Fixed. |
| s03.md:118 | FIRM | Individual performance evidence | The passing CD4.A3 sample showed the student's repair but attributed the second test entirely to the team. A student could receive credit for someone else's problem solving. | Collect each student's own test action and result on day 34, give written feedback, revise on day 43, and mark that evidence beside the role note. Fixed. |
| s03.md:93 | FIRM | Prompt and scoring disagree | The coverage row requires “use the bottleneck to justify the assignment.” The slip requested only the assignment and final number. It gave the scorer no way to tell whether the student compared all three stations. | Use one recommendation line for the helper assignment, three new times and the station setting the resulting pace. Fixed. |
| s03.md:26 | FIRM | Teaching before assessment | Day 32 asked students to name a skill and say where it mattered at school. The progression calls for explaining why the skill matters in both settings, and item 5 scores both consequences. | Have students explain a workplace and classroom consequence for each of the two cases before the new scored case. Fixed. |
| s03.md:169 | FIRM | Error D response | Field 6 identifies a stereotype about who can inspect a product. Field 7 sent that student to compare training routes, which would leave the claim about the worker untested. | Keep the job-card group and give D its own task within it: judge Jo's folds against the width guide. Fixed. |
| s03.md:127 | SOFT | Day 32 exit | The slip supplies the station order, so a student can fill in two time intervals without deciding which handoff comes first. | Give the two durations in reverse order and the requirement that folds must be complete before inspection. Ask for the resulting timeline. |
| s03.md:135 | SOFT | Day 40 exit | The stem offers the later stop that the sample answer accepts. The student still has to explain the effect. | Give the clinic's opening time and a second stop's delivery window, then ask for a change that keeps the entrance clear. |
| s03.md:173 | SOFT | Instrument reference | Field 8 gives the dates, job and paper equivalent for the pay and outlook reader. It omits the instrument ID and the course tool-asks reference. | Identify the frame's outlook and pay figure reader by its instrument ID beside days 31, 35 and 38 and link the course tool-asks reference there. |

Counts: 6 FIRM, 3 SOFT.

For the layer above: In data/plans/career-exploration-grades-6-to-8/days.csv:41, change the day 40 note for g8-rds-who-is-affected from “school days 3 to 25” to “school days 13 to 25”, matching frame.md:130 and scope-and-sequence.md:126. Then refresh the day 40 row in s03.md. The skill is available before day 40 under either date.

For the layers below: none.

Checked:

- All 15 day-list rows match the six displayed CSV fields exactly. Section 3.1 owns days 31 to 45, with eight understanding, five application, one check and one respond day. Checked all 16 owned skills, the 19 assessed codes, the eight retrieval days, readiness on day 30, and the seams at days 46, 47 and 95.
- Checked the three cluster tasks, seven training routes, four practice attachments, three private plan lines, written feedback, revision and portfolio choice. Traced the grade 10 handoffs and checked all ten unit fields with rendered facts. The course has no DEFAULTS.md.
- Solved the fixed-key items independently. The limiting station runs at 18 seconds per piece. The order is 54 tiles. Pine takes 42 minutes and 3 gallons, Oak takes 36 minutes and 2 gallons, and the two terms cost $370 in 2026. Checked the teacher-judged evidence, look-fors, samples and all 13 teaching-day exits.
- For 30 students the short production meeting totals 10 + 4 + 6 + 5 + 6 + 9 + 5 = 45 minutes. Assessment day totals 3 + 12 + 20 + 5 + 5 = 45. Private marking after class takes the budgeted 30 × 5 = 150 minutes. The revision day and respond day each total 45 minutes.
- Checked the three May 2025 US median annual wages in the handbook. The other six job profiles and the route costs have named sources to check. [Quality control inspectors](https://www.bls.gov/ooh/production/quality-control-inspectors.htm), [electricians](https://www.bls.gov/ooh/construction-and-extraction/electricians.htm), [logisticians](https://www.bls.gov/ooh/business-and-financial/logisticians.htm).
- Checked bilingual family choices, private plan handling, representation, military-route neutrality, paper alternatives, seated scissor use, tool counts, cleanup and the school-lab restriction. The checker returned `PASS docs/courses/career-exploration-grades-6-to-8/s03.md` and printed no unit 3 section-file lines.

Not checked: section plans, days, items.

The read found 6 FIRM. Fixed in the unit plan and re-checked:

1. Fields 3 and 4 place the short-path reteach and fit all three production runs and cleanup into the second meeting.
2. Field 5 records each student's part in the second test and shows the evidence needed for CD4.A3.
3. Field 5 prints the bottleneck justification on item 1's answer line.
4. Field 2 teaches the classroom and workplace explanation that item 5 scores.
5. Field 7 assigns error D the worker-evidence repair from field 6.

unitplan.py check: 0 failures on s03.md. Result after fixes: FAIL.
<!-- read-hashes {"unit:career-exploration-grades-6-to-8:3": {"docs/courses/career-exploration-grades-6-to-8/s03.md": "453eca87012da0a9"}} -->
