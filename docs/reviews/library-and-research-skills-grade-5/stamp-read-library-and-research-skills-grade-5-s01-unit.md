STATUS: PASS
Line: unit library-and-research-skills-grade-5 1

I read Unit 1 through plan_facts.py against the grade 5 progression and its linked handoffs, the course frame, the Unit 1 scope and sequence, the six ledger rows, the four local AASL skill phrases and the library read guidance. The plan gives students a complete closed-set inquiry, practice with feedback before the assessment, an independent use of the skill card steps on day 4 and a fresh assessment on day 5. The unit passes.

| File and line | FIRM or SOFT | Kind | What is wrong | Exact fix |
|---|---|---|---|---|
| None | | | | |

Counts: 0 FIRM, 0 SOFT.

For the layer above:

- In `data/plans/library-and-research-skills-grade-5/days.csv:3`, the ordinary day 2 split uses 5 + 9 + 3 + 7 + 5 = 29 working minutes. The frame reserves the other six for setup and cleanup. The same note calls for a ten-minute reteach when many miss. Label the existing split as the ordinary path and add the plan's alternate split, 5 retrieval + 10 reteach + 5 query and results + 2 menu + 3 log + 4 exit = 29. The plan keeps both paths within the frame.
- In `data/plans/library-and-research-skills-grade-5/days.csv:5`, “judge the host question” can point at science's matter question, while the prescribed search uses a bat set. Clarify that the class sorts the matter question when science is in step and carries the bat question through the full inquiry with the supplied sources. The plan identifies both cases and uses the bat sources to support the bat answer.
- The fact view labels both carried AASL codes as owned later, and its earlier-row table picks up day 1 mentions as retrieval. The frame places ownership of AASL.I.A.1 in grade 3 and AASL.IV.B.1 in grade 4. The ledger's `retrieves` column places the three rows on days 2 and 3. Have the unit fact view distinguish earlier ownership from future ownership and use the retrieval column for day placement.

For the layers below:

- Preserve the fresh paper-boat and leaf-rubbing cases for the end-of-unit assessment. Keep the result labels beside their titles and print the menu branches as separate page cards so a student can actually trace the path.

Late leans:

- `g5-research-or-guess` → `science:s5-protect-resources` (first taught in week 25). Stands as written. The plan runs on the grade 5 matter questions and the closed bat set. Neither requires resource-protection instruction.
- `g5-search-revise` → `ela:e5-locate-sources` (first taught in week 10). Stands as written. Library models query repair, source labels, ads, the menu and the log on day 2 using supplied cases.

Checked:

- Preserved the generated Day list and confirmed UTF-8 with LF. The three grade 4 handoffs use retrieval, with the self-chosen question inside day 3's sort.
- Day 4 uses 15 + 8 + 6 working minutes. Day 5 uses 8 + 10 + 8 for the written sitting and 9 for setup, reread and cleanup. Day 6 uses 5 + 18 + 6 working minutes plus six for setup and cleanup. Written assessment marks are made between sessions.
- Solved the three-way sort as researchable for a and d, opinion for b and f, and new data for c and e. Checked the rewrite and new question against the supplied records, traced Tests to Boat Load, and verified that the accepted look-back responds to the missing pencil comparison. The sort uses an answer key and the open responses give look-fors and meeting and missing samples.
- Checked the refuge image credit and public-domain label and the federal and Queensland source pages supporting the bat facts. The sources used in the plan opened, so no browser checks remain. The anticipated errors are marked from memory.
- Checked the closed set, privacy and disclosure steps, the handling instructions on days 1 through 6, and the English and Spanish family note. `check_safety.py` reported all tools clean.

Not checked: section plans, days, items.

The read found 0 FIRM. Fixed in the unit plan and re-checked: none required on the completed plan.
unitplan.py check: 0 failures on s01.md. Result after fixes: PASS. The course command returned 1 for the existing s02.md starter.

<!-- read-hashes {"unit:library-and-research-skills-grade-5:1":{"docs/courses/library-and-research-skills-grade-5/s01.md":"62a9f65209142a99"}} -->
