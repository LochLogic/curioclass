STATUS: FAIL
Line: unit health-grades-3-to-5 2

I read the merged unit 2 plan and its rendered facts against the frame, scope and sequence, day rows, progression and named standards. The influence card moves from a teacher model to pair work and then to independent use before day 9. As found, the read failed on two scoring faults, a survey claim inherited from the frame and a misplaced assessment in the rendered facts. The two scoring faults are fixed. The other two findings require changes outside the written plan.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s02.md:158, day 8 copied goal | FIRM | Survey population | The frame and day row require the teacher to say “most people your age” to third graders. The cited survey sampled older students. Field 2 correctly limits the claim to middle school, so the plan gives two incompatible directions. | Change the frame and day 8 goal to the grade-band statement below, then refresh the copied day list. |
| s02.md:11, rendered field 2 | FIRM | Assessment placement | The generated annotation for ~NHES.S1.5.2 says the expectation is begun here and assessed later. Unit 1 already checked it on day 4. The authored paragraph and progression agree that unit 2 practices it. | Have the shared renderer say “practiced here” for this use of ~NHES.S1.5.2. Remove the claim about later assessment. |
| s02.md:49 | FIRM | Prompt and key | “What fact might change that plan?” allowed a correct answer such as “Someone nearby could breathe in the aerosol.” The key credited only difficulty stopping nicotine use. | Ask how nicotine could affect Jay's plan to quit. Credit an explanation of difficulty stopping. |
| s02.md:106 | FIRM | Exit scoring | Under the general rule, “Ren should pass because nicotine can make stopping hard” earns met for an action and its reason. It omits the poster's influence, which the day 8 goal and exit both require. | Score the parts in the individual row. Day 8 requires the poster's pull and fact-supported advice for met. |
| s02.md:112 | SOFT | Label reading | The day 7 exit supplies the two added-sugar values in the question. The child can compare them without finding the right line, a step the day 9 item does test. | Give two equal-serving mini-labels with total and added sugars. Keep the single drink recommendation and ask for its label evidence. |
| s02.md:102 | SOFT | Source preparation | The pending sensitivity read names family food guidance and eating-disorder prevention guidance in broad terms. A reader would still have to choose the pages. | Before the expert read, give the exact title, link and date of the USDA family page and the school prevention page to be used. |

Counts: 4 FIRM, 2 SOFT.

For the layer above: In frame.md lines 60 and 309 and the day 8 goal in days.csv line 9, replace the grade 3 “your age” norm with “In the 2025 US survey, most students in grades 6 to 8 reported no cigarette or e-cigarette use in the past 30 days.” Specify the same grades in scope-and-sequence.md lines 111 to 112. Keep progression row g3-t-tobacco-facts, which already requires the actual survey population. For the shared facts renderer, label ~NHES.S1.5.2 “practiced here” in unit 2. The owning row is g3-phw-wellness-actions and the full assessment is day 4.

For the layers below: none.

Checked:

- All five printed rows match days.csv word for word. Section 2.1 owns days 5 to 9 and all eight check items. Days 5 to 8 are Understanding and day 9 is the check.
- Checked the four assigned skills, their grade 2 prerequisites and grade 4 handoffs, both NHES indicators and the named HECAT outcomes. Retrieval is on days 5, 6 and 8. The course checks return to the skill on days 15 and 29, with response on days 16 and 30. Unit 2 has no direct cross-subject prerequisite.
- Checked the three objectives, model, rehearsals, card withdrawal, both self-checks, the shortened schedule, all four exits and eight check cases, look-fors and paired samples. The day 8 goal says “run the influence check alone on an invented vape ad without the card.” Its exit asks for advice “using the poster's message and one fact about vaping.” The corrected scoring retains both.
- Checked the survey denominators and time periods. In 2025, 4.1% of middle school students reported any current tobacco use and 2.6% reported current e-cigarette use. The 2024 figure of 12.9% describes ever use of any tobacco product in grades 6 to 8. The USDA food-group guide remains marked “browser check.” [FDA 2025 results](https://www.fda.gov/tobacco-products/youth-and-tobacco/results-annual-national-youth-tobacco-survey-nyts) and [CDC 2024 table 1](https://www.cdc.gov/mmwr/volumes/73/wr/mm7341a2.htm).
- Checked the private alternative cases, disclosure route, food and body language, no tasting, container controls, tobacco imagery, and English and Spanish home task with a school-adult option. The unit is core.
- Fifteen pairs practice concurrently. Teaching days use 5 + 10 + 7 + 3 + 5 = 30 minutes. The check uses 3 + 6 + 15 + 3 + 3 = 30 minutes. Teacher marking is separate, 30 × 2 = 60 minutes. The marked sheet returns on day 10 and the redo uses its exit time once.
- The course checker printed `PASS docs/courses/health-grades-3-to-5/s02.md` before and after the fixes. It printed no unit 2 section-file lines.

Not checked: section plans, days, items.

The read found 4 FIRM. Fixed in the unit plan and re-checked:

1. Field 5, item 5 now asks how nicotine could affect a character's plan to quit. Its look-for and two sample answers address that question.
2. U3 now uses each exit's own look-fors. A day 8 answer that gives safe advice but omits the poster's influence earns partly.

unitplan.py check: 0 failures on s02.md. Result after fixes: FAIL.

<!-- read-hashes {"unit:health-grades-3-to-5:2": {"docs/courses/health-grades-3-to-5/s02.md": "97d58193ac4a4072"}} -->
