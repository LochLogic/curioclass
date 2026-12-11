STATUS: FAIL
Line: unit health-grades-6-to-8 8

I read s08.md in full with its generated facts, the frame, scope and sequence, five day rows, linked progression rows, named standards and health planning guidance. As found, the five-day sequence taught the goal steps before the unaided check, and all five day-list rows matched days.csv word for word. Two requirements above the unit conflict. Three faults in the unit plan were fixable here.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s08.md:3, frame.md:341 | FIRM | Day kinds | The frame's Unit 8 row calls days 38 and 39 Application and Fluency. The day rows call both Understanding. Changing the header or copied list would put the plan out of agreement with days.csv. | In the frame's Unit 8 row label days 2 and 3 Understanding, consistent with the frame's first-teaching rule at lines 71 to 78. Keep the private application on day 38 and the pair rehearsal on day 39 within those lessons. |
| s08.md:22, health.csv:130 | FIRM | Math handoff | The progression places the behavior-log summary after grade 6 statistics. Day 37 requires counts and a tally on school day 124. Math statistics starts on school day 142 according to frame.md:397. | With owner approval, clarify the progression's cross_subject cell to allow counts and tallies before statistics, as proposed in frame.md:481. |
| s08.md:85 | FIRM | Scoring the goal steps | One overall mark for item 4 hid which of the four steps a student could use. A student with a backup but no way to check the goal could get the same mark as one with a check but no backup. | Record each goal-plan step separately. Identify the specific step to retry when returning the marked work. |
| s08.md:52 | FIRM | Error key | Item 5's original wrong answer gave a circular reason. Its assigned letter A diagnosed reliance on willpower, which the response never mentioned. | Keep the choice of asking about the room and give it a willpower-based reason so A describes the actual error. |
| s08.md:28 | FIRM | Short-period timing | The plan directed ten minutes of retrieval on each named day. The 40-minute route in scope-and-sequence.md:345 allows seven. | Use ten minutes in a 45-minute lesson. In a 40-minute lesson use seven for retrieval and three for the opening scenario. |
| s08.md:68 | SOFT | Exit cue | Jules explicitly wishes for a pause from the tablet, so a student can echo the goal area without interpreting the check. | Replace the wish with an observation, such as Jules feeling ready to draw again after stepping outside between sketches. Keep the request for a choice and its reason. |
| s08.md:69 | SOFT | Exit transfer | Mika's trip adds a sink and a lunch bag, but students already know that the day's handwashing example was classified as an independent goal. | Give the exit a different goal, such as choosing quiet reading time at a club where a staff member controls the quiet room. Keep the look-for about who can act. |

Counts: 5 FIRM, 2 SOFT.

For the layer above: In frame.md:341 change the two day-kind labels to Understanding. In data/progressions/health.csv:130 set the cross_subject cell of g6-pa-habits-supports-barriers to “math:6.SP.B.5 (summarize a behavior log after grade 6 statistics. Before that unit, use counts, tallies and the most common entry only).” The progression change needs the owner's decision.

For the layers below: none.

Checked:

- All six displayed columns matched each of the five CSV rows, including the entire notes. Section 8.1 owns days 37 to 41 and all five end items. Only day 41 has an assessment flag. Days 37, 38 and 39 retrieve the three named grade 5 rows. Day 47 samples the three owned indicators on fresh cases.
- Checked the three NHES actions, six HECAT outcomes, grade 5 and grade 7 handoffs, and the PE, SEL and math seams. The goal-plan card returns for modeling, paired practice and feedback on day 39, then comes away before the class goal on day 40. Two reserved cases test the steps, access fact and valuing on day 41.
- Checked the knowing, valuing and doing objectives, exit and check prompts, keys, sample answers, responses, supplies, safe goal choices, private self-checks and access options. The bilingual home task offers a school adult. The advance notices on days 38 and 41 give the opt-out route for units 9 and 10. Unit 8 includes the disclosure steps.
- Day 41 uses 3 + 7 + 18 + 4 + 10 + 3 = 45 minutes, or 2 + 6 + 16 + 4 + 9 + 3 = 40. Thirty first slips at 30 seconds take 15 minutes inside the 18- or 16-minute independent block. The plan separately budgets 60 minutes after class for the remaining answers.
- The dated access fact is supported by CDC's 2025 guidance on opening school and recreation spaces. The linked 2018 PDF did not open in this read, so its page 97 citation remains unverified. The sensitivity toolkit's printed page 3 addresses respect for bodies. [CDC guidance](https://www.cdc.gov/physical-activity/php/strategies/access-to-places.html) and [Educator and School Staff Toolkit](https://www.nationaleatingdisorders.org/wp-content/uploads/2026/06/EducatorToolkit2026.pdf)
- No band DEFAULTS.md was present. Both runs of unitplan.py check printed `PASS docs/courses/health-grades-6-to-8/s08.md`. Neither printed a Unit 8 section-file finding.

Not checked: section plans, days, items.

The read found 5 FIRM. Fixed in the unit plan and re-checked:

1. In field 7, item 4 now has a mark for each step and a follow-up prompt for a later-marked miss.
2. In field 5, item 5's wrong-reason sample now shows error A. The choice remains acceptable and only the reason is scored.
3. In field 4, the seven-minute retrieval and three-minute opening match the 40-minute route.

unitplan.py check: 0 failures on s08.md. Result after fixes: FAIL. The day-kind and math-handoff conflicts require changes above the unit.

<!-- read-hashes {"unit:health-grades-6-to-8:8": {"docs/courses/health-grades-6-to-8/s08.md": "f4aa77190afe0c44"}} -->
