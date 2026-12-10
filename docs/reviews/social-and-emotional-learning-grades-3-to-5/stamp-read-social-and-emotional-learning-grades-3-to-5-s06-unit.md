STATUS: PASS
Line: unit social-and-emotional-learning-grades-3-to-5 6

The cold read found an unfinished starter for grade 3 Unit 6, *Goals that stretch me*. Its 11 day rows matched the ledger, but the teacher had no complete assessment, rehearsal sequence or response plan. I read s06.md in full with its rendered facts, the governing frame and scope, the eight progression rows and their handoffs, the eight named standards, and the shared unit and SEL guidance. The verdict as found was FAIL. The repaired unit passes its contributor read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s06.md:1, 7, 11–23 | FIRM | Skill sequence and handoffs | The title repeats the number. Empty fields leave the three sections unnamed and give no model, independent trial or handoff for the year's cards. | Restore the frame's title and section names. Give the hook, grade 3 steps, model and rehearsal for each group, withdraw the models on days 56, 59 and 62, and place the grade 4 returns, including the day 79 if-then item. |
| s06.md:36 | FIRM | Retrieval | The assigned openings have no prompts or way to respond to a missed grade 2 step. | Supply one brief invented case per earlier row on days 54, 57 and 60, with a criterion, two responses and the step to model again. Fit them inside five minutes. |
| s06.md:46–55 | FIRM | Assessment and key | All eight evidence cells are placeholders. A teacher cannot administer or judge the required unseen page, team rehearsal or earlier work. | Write the page and the two rehearsal cards. Map the three-week goal, vote, focus demonstration, planner and kit start to their codes, with look-fors, contrasting examples, feedback and revision before scoring. |
| s06.md:49–53 | FIRM | Assessment ownership | Section 6.1 claims the vote, focus, planner, initiative and teamwork that other sections teach. | Give SM7, SM3 and SM5 to 6.2 and SM6 and RS4 to 6.3. Keep the Check and Respond calendar rows in 6.1. |
| s06.md:57 | FIRM | Daily evidence | The goal map is an instruction to the writer. None of the nine teaching days has an exit mapped to its goal. | Give each day one observable response on a fresh case, its kind, a distinct rehearsal and a criterion with meeting and missing examples. |
| s06.md:63–71 | FIRM | Marking and response | No usable error register, observation schedule or reteach allocation exists for 30 students. | Define errors A through H. Observe eight pairs on day 62 and seven on day 63 alongside the page. Budget marking separately and assign day 64's four response groups from the missed steps. |
| s06.md:75, 83–85 | FIRM | Access, safety and materials | The day list gives tower precautions, but the unit fields omit a private rehearsal path, clear-space directions for the body routine, and materials and cases for the teacher to use. | Specify the paper set, private and accessible rehearsal choices, clear space, low desk builds and disclosure route. Identify the invented scenes and the items for the sensitivity and safety reads. |
| s06.md:79 | FIRM | Family handoff | The family field is a placeholder in both languages. | Supply English and Spanish wording for the goal steps and the private three-week family practice record, with the omitted skill IDs if the school skips the unit. |

Counts: 8 FIRM, 0 SOFT.

For the layer above: none
For the layers below: none

Checked:

- Compared all 11 day rows across all six printed columns with days.csv. Verified section assignments, skills, assessed days, retrievals and the day 63 evidence mapping against the data. The grade 3 year-end check is on days 52 and 53, before this unit.
- Traced all eight grade 2 to 3 to 4 row chains. Checked the goal, focus and talk turn wording, the optional health retrieval, the social studies link and library seams. The vote can run for ten school days, 147 through 156, before the Check on school day 157.
- Solved the unseen items and matched the criteria to each code. The practice record gains are 2, 4 and 1. A viable block plan names an action Dev can take with a helper. Both team partners get an observed turn. Earlier products receive feedback and time to revise.
- Checked the 30-minute schedule for 30 students. Eight pairs take 16 minutes on day 62. Seven take 14 on day 63. Within that day's 20-minute concurrent block, a student who rehearses for two minutes still has 18 for a 15-minute page. Paper marking is budgeted separately at 60 minutes.
- Checked privacy, disclosure, body and tower safety, the supervised PE limit, private self-check, class-sheet disposal and the bilingual family handoff. Checked all unit fields against the SEL approach. No band DEFAULTS.md was present.
- Initial unitplan.py output for s06.md reported TODOs at rendered lines 11, 34, 35, 36 and 37, then “... and 24 more TODO(writer) lines” at 40, missing Spanish at 133, the file summary FAIL (7), and a separate exit-kind failure for the missing goal map. Final output was PASS for s06.md. Neither run reported a Unit 6 section-file failure. Finding locations in the table refer to the original source lines.

Not checked: section plans, days, items.

The read found 8 FIRM. Fixed in the unit plan and re-checked:

1. Header and fields 2–3 now name the sections, teaching sequence and handoffs.
2. Field 4 now supplies all eight retrieval items and repairs.
3. Field 5 now supplies the assessment, evidence, look-fors and sample answers.
4. Field 5 now assigns each item to its teaching section.
5. Field 5 now maps the exits on days 54 through 62.
6. Fields 6–7 now connect each error to a response and budget observation and marking.
7. Fields 5, 8 and 10 now give access choices, safe setup, materials and scene records.
8. Field 9 now supplies both versions of the family note.

unitplan.py check: 0 failures on s06.md. Result after fixes: PASS.
<!-- read-hashes {"unit:social-and-emotional-learning-grades-3-to-5:6": {"docs/courses/social-and-emotional-learning-grades-3-to-5/s06.md": "827c65a49a1e5ec1"}} -->
