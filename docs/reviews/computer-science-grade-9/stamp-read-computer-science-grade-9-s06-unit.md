STATUS: FAIL
Line: unit computer-science-grade-9 6

I read Unit 6, its rendered plan facts, the course frame and scope, the day rows, the progression handoffs, the named standards and the shared unit guidance. As found, the plan had seven FIRM findings. Five could be fixed within the unit. Two factual errors remain in the required day list because it reproduces the parent rows verbatim. The teaching notes already give the accurate account in both cases.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s06.md:139 | FIRM | Historical fact in the day 55 goal | The goal says only the military could use the early system. Civilians received the experimental signal in 1978. The 1983 promise concerned access to the completed system for civil aviation. | Change the frame anchor and day 55 goal as specified below, then refresh the day list. |
| s06.md:143 | FIRM | Quantum computing fact in the day 59 goal | The goal says a qubit combines 0 and 1 until measurement. A qubit can also be prepared in a definite 0 state, which gives 0 on an ideal measurement in that basis. | Correct the claim in the frame, scope and day 59 goal as specified below, then refresh the day list. |
| s06.md:67 | FIRM | Scored historical analysis | Item 1a asked for the public value of forecasts. A student could describe how a warning helped residents without explaining how a public need shaped the use of forecasting technology. | Ask how a public need changed the use of models from 1950 to 1993. Score the link from the need to the use of forecasts for advance warnings. |
| s06.md:106 | FIRM | Shorter-year timing | Day 64 left one minute to record both support and gains for 30 students, or two seconds per student after the retry. | Use 2 minutes to group, 7 per reteach round, 8 to retry, 11 to record on the marked roster and the last 10 for the private career task. |
| s06.md:69 | FIRM | Prompt and scoring key | Item 1c allowed a detail and source letter for each explanation from the same reading. Its key required evidence from both. | State “Use both readings” in the student prompt and retain one annotation per explanation. |
| s06.md:55 | FIRM | Error-letter assignment | The scored revision's weak sample was labeled B for confusing a technical or economic factor with an environmental one. “The environment was important” makes no such substitution. It also cites no source for the bare-citation diagnosis C. | Replace the sample with a student who treats event order as proof of causation and assign A, the error the sample demonstrates. |
| s06.md:34 | FIRM | Readiness answer key | R2's passing sample inferred that a borrower owed money on a returned book. The case establishes that two borrowers received each other's fines. | Credit a borrower being asked to pay the other person's fine because the file confused their names. |
| s06.md:87 | SOFT | Day 55 exit | The three-slip sample ends in 2000, so the teacher sees event order but little evidence that the student can carry the trajectory through to the phone. | Use the phone milestone as the third slip and show that endpoint in the sample. |

Counts: 7 FIRM, 1 SOFT.

For the layer above:

- In the Unit 6 anchor in frame.md:258, replace “a 1970s defense project that only the military could use” with “a 1970s defense project whose test signal civilians could receive.” In days.csv:56 (day 55), replace “a 1970s defense project only the military could use” with the same phrase. The progression's “start as a defense project” is accurate. [May 2023 federal advisory board minutes, pp. 14 to 15](https://www.gps.gov/governance/advisory/meetings/2023-05/minutes.pdf#page=14) and [European Space Agency interview with the project director](https://www.esa.int/Applications/Satellite_navigation/Father_of_GPS_meets_Europe_s_Galileo_team).
- In frame.md:258, scope-and-sequence.md:190 and days.csv:60 (day 59), replace “a qubit's state combines 0 and 1 until it is measured” with “a qubit can be prepared in state 0, state 1 or a superposition of the two.” Retain the single 0-or-1 measurement outcome. [NIST, Quantum Computing Explained](https://www.nist.gov/quantum-information-science/quantum-computing-explained).

For the layers below: none.

Checked:

- Compared all seven printed rows word for word with days.csv. Verified sections 6.1 and 6.2, four Understanding and three Application days, skills, codes, six retrieval openers and the day 58 draft-based opener. Day 54 holds the ten-minute readiness check for all four incoming grade 8 rows. The grade 10 handoffs match the progression.
- Traced the timeline from the whole model to students' tested cause arrows, independent draft, written feedback and revision. Checked the chart from modeling to independent comparison, all seven unplugged days, dated case perspectives, private career reflection, paper path and optional local display. No program runs in this society unit. The course has no DEFAULTS.md.
- Solved the readiness, exit and scored prompts against their samples, look-fors and error letters. Day 58 scores the revised day 57 product before day 62. The begun human-choice and career standards stay unscored. Day 63 samples earlier units and day 64 serves both the unit and the course check.
- Verified the 1950 and 1955 forecast milestones and the 1993 five-day forecast and two-day warning. The transfer card distinguishes radar observations from an ensemble's possible future tracks. [NOAA numerical forecasting history](https://vos.noaa.gov/MWL/dec_07/weatherprediction.shtml), [NOAA 1993 storm account](https://www.noaa.gov/heritage/stories/how-historic-storm-swept-in-new-era-in-forecasting) and [NOAA severe storms laboratory](https://www.nssl.noaa.gov/projects/wof/).
- Day 58 takes 45 minutes with 15 pairs working concurrently. Day 62 gives 5 minutes for 85 words across W and X, 12 minutes per owned standard and 1 minute to collect, totaling 30 of 45 minutes. Each marking pass allows 60 minutes for 30 students. Timing was checked on paper.
- The checker printed `PASS docs/courses/computer-science-grade-9/s06.md` before and after the edits. It printed no Unit 6 section-file findings.

Not checked: section plans, days, items.

The read found 7 FIRM. Fixed in the unit plan and re-checked:

1. Item 1a now scores how a public need shaped forecast use (line 67).
2. The shorter-year schedule preserves 11 minutes for the handoff record and 10 for the private task within 45 minutes (line 106).
3. Item 1c now tells students to use both readings (line 69).
4. The revision's weak sample now demonstrates error A directly (line 55).
5. The R2 answer now follows from the fine assigned to the wrong person (line 34).

unitplan.py check: 0 failures on s06.md. Result after fixes: FAIL.
<!-- read-hashes {"unit:computer-science-grade-9:6": {"docs/courses/computer-science-grade-9/s06.md": "ed20473306fc45e3"}} -->
