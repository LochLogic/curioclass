STATUS: PASS
Line: unit health-grades-3-to-5 3

On December 10, 2026, I read the rendered Unit 3 plan against the grade 3 progression and its handoffs, the course frame, the scope and sequence, the five day rows, the grade-span indicators and the health approach, standard and lens. The written plan passes. Each owned indicator has student evidence, the paper activities preserve the safety and privacy limits, and the assessment fits one 30-minute session using short responses in parallel.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| None | | | | |

Counts: 0 FIRM, 0 SOFT.

For the layer above:

- `data/plans/health-grades-3-to-5/days.csv:15–16`. Day 14 sends the marked sheet and a retry exit ticket to the next lesson. Day 15 is the mid-year assessment and its note gives no time for that retry. Field 7 fits both in 30 minutes. Add to day 15's note “Use two minutes at the start to set up and return the Unit 3 sheets. Reserve three minutes at the end of work for one Unit 3 retry exit ticket. The mid-year response is on day 16.”
- `data/progressions/health.csv:73`. The medicine and alcohol row says the topic skips grade 2, yet its own prerequisite is the grade 2 safety row, which includes medicine. The K to 2 course explicitly teaches that medicines stay with adults on day 64 (`data/plans/health-grades-k-to-2/days.csv:65)), and this course retrieves it on day 11. Suggested wording “Retrieve grade 2 medicine safety from its safety unit. Grade 3 introduces the plain alcohol rule.”

For the layers below: none.

Checked:

- The five generated day rows match the ledger verbatim. Field 4 supplies the four retrieval days, with a new case and prompt for a miss. The cards are withdrawn on day 13 and stay away on day 14.
- Day 11 drafts get written feedback and five minutes to revise on day 12. Day 14 uses the revised list or its spoken, pointed or written equivalent. The child keeps the list, and the record sheet holds the evidence marks.
- Assessment items 1a to 1c sample trusted-adult choice, another person's help and a suitable resource. Item 2 covers home, school and community. Item 3 requires the child to notice and explain the risk. The remaining cases sample the facts in use and a reason for what matters to a character. Each item has scoring evidence and a sample on each side of the criterion.
- Day 13 allows 12 minutes for seven short cases. Day 14 adds to 30 minutes, with all students responding in parallel, setup and cleanup included. Day 15 has one three-minute retry after the mid-year assessment, with the day 16 response reserved for the mid-year assessment.
- Checked the named source pages and the relevant grades 3 to 5 HECAT expectations. The alcohol survey figure describes ages 12 to 17 and is teacher background. No unit facts require a browser check. Predicted first ideas are labeled “From memory” and are not presented as observed student data.
- The bilingual note offers a school adult. The plan uses fictional cases, print only for online scenarios and medicine and alcohol labels, paper emergency practice, and no identifying details in the resource list. Local role and clinic availability remain for local confirmation.
- `plan_facts.py` rendered the plan. `unitplan.py check health-grades-3-to-5` printed PASS for s03.md, with failures confined to the out-of-scope s04.md starter. `check_safety.py` reported all tools clean. The runner owns the course gate.

Not checked: section plans, days, items.

The read found 0 FIRM. Fixed in the unit plan and re-checked: none after the final read. The mechanical length check on the draft passed after trimming the plan.
unitplan.py check: 0 failures on s03.md. Result after fixes: PASS.

<!-- read-hashes {"unit:health-grades-3-to-5:3": {"docs/courses/health-grades-3-to-5/s03.md": "e67fb73c275be846"}} -->
