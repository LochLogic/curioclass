STATUS: FAIL
Line: unit health-grades-3-to-5 08

I read the full Unit 8 plan with its generated facts against the frame, scope and sequence, four day rows, progression and named standards. As found, it was a starter with the correct four day-list rows but no runnable assessment. The teaching and assessment now fit the four meetings. Two conflicts in the course data and generated facts still prevent a pass. Locations in the table refer to the text as found.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s08.md:16 (generated view) | FIRM | Standard ownership | Field 2 says NHES.S1.5.1 begins here and is assessed later. The progression assigns it to g3-phw-grow-strengths, and the grade 3 year-end check already samples it. | Render previously owned indicators as practice of earlier learning. For this indicator identify grade 3 Unit 5 as the owner. Open. |
| days.csv:32,34 and s08.md:85,87 | FIRM | Practice codes | The copied rows agree exactly with days.csv. Day 31 omits the practice mark on NHES.S1.5.1 and day 33 omits it on NHES.S6.5.3. The corresponding skill rows and the frame's Unit 8 narrative mark both uses as practice. | Correct just those two codes cells as specified below, then refresh the copied rows. Open. |
| s08.md:46 | FIRM | End-of-unit evidence | Both owned indicators had empty item cells. There was no plan to score, unseen block to solve, facts-in-use item, valuing item or scoring guide. | Supply independent day 34 cases, look-fors, meeting and nonmeeting answers, accessible response modes and section 8.1 ownership. |
| s08.md:10 | FIRM | Skill arc and safety | The model, pair rehearsal, withdrawal, decision facts, sources and supplies were instructions to a writer. A teacher lacked the means to teach the steps that day 34 assesses. | Model a safe one-week goal on day 31, rehearse with the card on day 32 and apply it independently on day 33. Supply the facts, privacy and movement controls, materials and sources. |
| s08.md:35 | FIRM | Prerequisites | The three openers named topics but contained no prompt or response to a missed prerequisite. The handoffs were blank. | Give each retrieved row a prompt, expected evidence and same-day repair. Place the returns in health, PE and SEL. |
| s08.md:51 | FIRM | Daily evidence | The plan specified no independent exit for any teaching day. | Give days 31 to 33 fresh cases requiring students to produce a plan or adjustment. Include the practice shape, look-fors and two responses. |
| s08.md:57 | FIRM | Marking and response | Empty error and response fields left no way to choose the step a student must redo at the next lesson's exit. | Connect errors A to F to specific repairs, budget after-class marking and count the day 35 response once. |
| s08.md:73 | FIRM | Family task | Field 9 had no usable home task in either language. | Give the day 34 character-plan conversation in English and Spanish, with a chosen adult, a school option and a private-plan route. |
| s08.md:1,5 | FIRM | Course identification | The title repeated “Unit 8” and the header's unqualified school days 3 to 18 disagreed with its own band school-day column. | Use the frame title and distinguish grade 4 weeks 1 to 4 from band school days 153, 158, 163 and 168. |

Counts: 9 FIRM, 0 SOFT.

For the layer above: In data/plans/health-grades-3-to-5/days.csv set day 31 codes to `NHES.S6.5.3; ~NHES.S1.5.1` and day 33 codes to `~NHES.S6.5.3; ~NHES.S7.5.2`, following frame.md:315 and data/progressions/health.csv:90,94. Keep the day 34 assessment codes. In the shared unit-plan facts renderer, distinguish earlier ownership from future ownership when labeling practice. For day 31, display “revisits grade 3 Unit 5” for NHES.S1.5.1. Day 33 applies NHES.S6.5.3 taught on day 31 of this unit and practices NHES.S7.5.2 toward grade 5 Unit 15. Refresh the verbatim day list after the source correction.

For the layers below: none.

Checked:

- Section 8.1, days 31 to 34, their goals, kinds, skills, codes, retrieval and assessment. All six printed cells in each day row match days.csv word for word.
- Four incoming and four outgoing progression skills, grade 4 checks on days 44 and 59, PE unit 9 and SEL unit 8. Compared NHES and HECAT IDs with their named standard-file entries.
- The day 34 goal requires the student's or a character's plan “scored on the plan steps, with one unseen block-and-way-around item.” The frame places the same task on day 4 of the unit. Both performances and the facts-in-use and valuing items are in field 5.
- The dated sources for the activity hour, the reasons for warm-up and cool-down, water and stopping for pain. Checked safe-list goals, fictional cases, access, the two self-checks, the family conversation and privacy. The unit is core.
- All four lessons total 30 minutes with 30 students working concurrently. Day 33 includes five minutes for clean-up. The check uses 2 + 8 + 4 + 10 + 3 + 3 = 30 minutes. Teacher marking takes about 30 × 3 = 90 minutes after class. The five-minute response is on day 35.
- Initial unitplan.py output on s08.md cited writer prompts at rendered lines 27, 28, 29, 30 and 33, then line 34 summarized 18 more. It also cited the missing Spanish note at line 113 and the missing goal map. The final run printed `PASS docs/courses/health-grades-3-to-5/s08.md` and no Unit 8 section-file findings.

Not checked: section plans, days, items.

The read found 9 FIRM. Fixed in the unit plan and re-checked:

1. Field 5 now has eight scored responses, including a new goal plan and an unseen block, with a teacher key and two samples per item.
2. Fields 2, 8 and 10 now give the teaching sequence, dated facts, limits, safety controls and supplies.
3. Fields 3 and 4 now place the handoffs and supply all three retrieval openers and repairs.
4. Field 5 now gives the three independent teaching-day exits and distinguishes them from practice.
5. Fields 6 and 7 now give the error register, marking time and next-lesson response.
6. Field 9 now gives both language versions of the family task.
7. The header now names the unit and gives its band calendar dates.

unitplan.py check: 0 failures on s08.md. Result after fixes: FAIL.
<!-- read-hashes {"unit:health-grades-3-to-5:8": {"docs/courses/health-grades-3-to-5/s08.md": "b5964f54e639ce36"}} -->
