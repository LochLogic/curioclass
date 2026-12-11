STATUS: PASS
Line: unit health-grades-6-to-8 17

Read docs/courses/health-grades-6-to-8/s17.md in full with its plan_facts output, against the frame row for unit 17 and every frame line naming it (product units, carried models, sensitivity sources, seams), the scope-and-sequence unit 17 section and course-level checks, days.csv days 81 to 84 (with days 47, 71 to 73, 95 and 123 to 129 for the handoffs it names), the progression rows g7-phw-write-goal-link and g7-phw-plan-supports-barriers and one hop along assumes and hands_on, health APPROACH.md, STANDARD.md, the health lens and UNIT-PLAN.md. Verdict as found: no FIRM. The day list matches days.csv word for word. Kinds, codes, retrieval rows and days (81; 82 for both), self-checks (82, 84), the body sensitivity flag, the safe-list and own-goal limit, the private plan, the home task and the check shape (two unseen cases, one facts-in-use item per listed fact, a valuing item scored on the reason) all match the layers above. The NHIS 2024 figure (87.4% of ages 11 to 13 with a regular bedtime, NCHS Data Brief 551, 2026) was checked at its source and matches, including the "most days or every day in a typical school week" definition. Every day fits 45 minutes by its stated sums, and the end test (items 1 and 2 in 7 minutes, items 3 to 5 in 17) fits.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s17.md:30 (field 4, day 81 row) | SOFT | retrieval prompt | "Uma wants time outside ... What goal area fits?" names the answer in the stem, so a student can pass without using the self-check. | Give Uma's self-check with one area marked "hard" and ask which area fits a goal, with no area named in the wish. |
| s17.md:91 (field 7, Response on day 84) | SOFT | response groups | The day 84 response uses a mid-sitting scan, while APPROACH.md field 7 says respond groups come from the class record sheet. | Say the scan is a provisional sort and the record sheet sets groups for any later reteach. |
| s17.md:54 (item 5) | SOFT | valuing item | Only the earlier-bedtime choice can be backed by a unit fact, so "accept different choices" is mostly nominal. | Say plainly that the reason must use the sleep or survey fact whichever choice is made, and give one sample for the later-banner choice. |
| s17.md:15 (day 81) | SOFT | fact wording | "households reported" is a fair paraphrase, but the source names the respondent only as the household interview. | "In the 2024 National Health Interview Survey, an adult in each household reported ..." |

Counts: 0 FIRM, 4 SOFT.

For the layer above: none
For the layers below: none

Checked:
- Header, day span, section, kinds and weeks against days.csv and scope (school days 270 to 280, weeks 22 to 24).
- Day list word for word against days.csv (unitplan.py check PASS).
- Codes, skills, HBOs (PHW.HBO2, HBO7) against days.csv, the progression rows and hecat-topics.txt; NHES S6.8.3 and S6.8.4 in own words.
- Retrieval rows and days against the frame row and days.csv `retrieves`; no readiness check due.
- Handoffs: unit 8 rows, day 47 sampling all three grade 6 rows, unit 15 day 72, day 95 sampling S6.8.3 and S6.8.4, unit 26 days 123 to 128, SEL g7-sm-set-goal, PE grade 8 unit 15.
- Skill arc: card steps, model on day 81 and 82, pairs with card on 82, card withdrawn on 83, check without card.
- Every exit and check item: one ask, new case, look-fors and two samples; item 3 goal given only after items 1 and 2 are collected.
- Facts: NHIS 2024 figure (fetched NCHS Data Brief 551) and the CDC sleep and mood fact.
- Time: all four days sum to 45; marking scan 30 x 25 s = 12.5 min inside 17.
- APPROACH fields: standards, outcomes, three objectives, skill steps, dated facts, scenarios, self-checks twice, family note in English and Spanish, health words and frames, body and food limits, disclosure route.

Not checked: section plans, days, items.

The read found 0 FIRM. Fixed in the unit plan and re-checked: none
unitplan.py check: 0 failures on s17.md. Result after fixes: PASS.

<!-- read-hashes {"unit:health-grades-6-to-8:17": {"docs/courses/health-grades-6-to-8/s17.md": "07a76d28eb950d0e"}} -->
