STATUS: PASS
Line: unit career-pathways-grades-9-to-12 1

Read docs/courses/career-pathways-grades-9-to-12/s01.md in full, with its facts from scripts/plan_facts.py. I judged it against the frame's unit 1 row, Seams, Models carried, course-level check 1 and the SEL cross-subject row; the scope's unit 1 section, readiness table and shorter-path folds; and days.csv days 1 to 12. The day list matches days.csv word for word on all six columns (checked by script). The kinds count (4 understanding, 6 application, 1 check, 1 respond) and the readiness items (a percent, a dated pay figure, the plan's parts and goals, the decision steps) agree, and so do the reteach on day 2, the scored set on day 11 and the unit 2 readiness on day 12. Every timed session adds up to 45 minutes. That covers days 8 to 12, both folded days and the readiness check (1 + 4 x 2 + 1 = 10). The weighted-table keys are right (10 and 6; 14 and 12; unweighted 5 to 4). The figures I checked against the live BLS projections table 1.2 match: $61,860 for computer user support, and $21.43 an hour for library technicians, which is $44,580 / 2,080. The privacy, family note and sensitivity controls follow the frame. Verdict as found: PASS, no FIRM.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s01.md:145-147 | SOFT | tools | "Tools: None" sits beside "The teacher secures display cables on days 1 and 11." The frame names a private plan template and a dated job profile on one shared screen, each with a paper path. | Write "Tools: a dated job profile on the shared screen (day 1), paper path in full; the plan template on paper." |
| s01.md:35 | SOFT | wording | "Unit 2 supplies goal review, unit 5 ..., unit 7 ..." means Exploration's units, but a reader could take them as this course's units. | Write "Exploration unit 1 ... Exploration unit 2 ... Exploration unit 5 ... Exploration unit 7". |
| s01.md:66-78 | SOFT | check | Items 1 to 9 read as prompts to answer on day 11, but the day gives only 10 minutes to assemble evidence. The intro says the lines were revised on day 10. | Add "Items 1 to 9 score the lines revised on day 10; nothing new is written for them on day 11." |
| s01.md:77 | SOFT | item | Item 8 asks several things at once: both workings, a comparison, a preference, two dated cards and a revised plan line. | Split the dated-card claim into its own look-for line. |
| s01.md:79 | SOFT | item | Item 10 asks two things: what the figure tells, and whether it gives a local clinic's pay. | Leave as is, or make it one ask about the scope. |

Counts: 0 FIRM, 5 SOFT.

For the layer above: none. Generator notes (scripts/unit_skeleton.py facts view, not a fault in s01.md): the readiness facts table marks all eight assumed grade 8 rows "readiness check, day 1". days.csv samples only three of them and names the other five as taught again on days 2 to 6. The same table gives g8-cd2-2-decision-steps as last used on Exploration day 46, while the frame's Seams give Exploration unit 1 (days 1 to 16). One of the two needs reconciling.
For the layers below: none.

Checked:
- The day list against days.csv (script), the kinds count, the codes for each day, the assessed days and the readiness/respond days.
- The readiness items and reteach against the frame, scope and days.csv; the retrieval days 2 and 8.
- The end test: items, keys, look-fors and two samples per teacher-judged item; arithmetic; minutes.
- The minutes on days 8 to 12, the 64-session folds and the 10-days-short folds.
- APPROACH unit fields 1 to 10, the error register's four errors, the family note in two languages, privacy and sensitivity.
- BLS table 1.2 (2025 to 35): $61,860, and $21.43 derived from $44,580. Not verified: $37,390 for cooks, $44,770 for customer service, $51,140 for medical records specialists.
- unitplan.py check: PASS on s01.md.

Not checked: section plans, days, items.

The read found 0 FIRM. Fixed in the unit plan and re-checked: none
unitplan.py check: 0 failures on s01.md. Result after fixes: PASS.

<!-- read-hashes {"unit:career-pathways-grades-9-to-12:1": {"docs/courses/career-pathways-grades-9-to-12/s01.md": "72fb1e747ba1fab9"}} -->
