STATUS: PASS
Line: unit social-and-emotional-learning-grades-9-to-12 4

Unit 4 was read in full with its rendered facts, the grade 9 frame and scope, all 11 day rows, and the seven progression rows with their grade 8 and 10 handoffs. As found, the day list matched the ledger, but the unit was a starter: a teacher could see when to teach and check each skill without having the prompts, cases, keys or response plan to do it. The seven hard faults below were fixed and the revised plan passed the contributor read. Locations in the table refer to the original s04.md.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s04.md:48 | FIRM | Missing end-of-unit evidence | All five item rows were blank. Neither an independent plan nor an individual refusal turn could be judged. | Supply two day 40 plan items, a two-part day 41 friendship page and the two-push rehearsal. Give each item a look-for and two answers. Budget individual turns for 15 pairs. |
| s04.md:56 | FIRM | Assessment ownership | All three day 41 items named section 4.3, which teaches care and thanks. | Assign the talk and friendship items to 4.1 and refusal to 4.2. Keep the two day 40 items with 4.3. |
| s04.md:11 | FIRM | Skill progression | Fields 2 and 3 left the hook, modeling, partner work, withdrawal, independent use and handoffs to the writer. The day list alone supplied no usable sequence from a worked case to an unaided attempt. | Use the frame's question, the five-part I-statement and the carried card words. Model on days 32, 35 and 38, rehearse on 33, 36 and 39, and withdraw the models on 34, 37 and 40. Supply invented scenes, safety controls, sources and handoffs. |
| s04.md:36 | FIRM | Retrieval | The opening prompts and actions after a miss were blank. Several assumed rows appeared only in the day list or rendered facts. | Use one five-minute case on each of days 32, 35 and 38, with one short prompt for each of its three, two and two grade 8 rows. Supply keys, re-modeling and the leave-out bridges. |
| s04.md:62 | FIRM | Teaching-day evidence | The goal map and all eight exits were absent. The teacher had no task to show whether students could perform the goal on another case. | Add one fresh exit for each of days 32 to 39 with its goal verb, exit kind, practice shape, look-for and two sample responses. |
| s04.md:68 | FIRM | Response to errors | An empty register and a response placeholder left no way to use the step sheet to teach on day 42. | Key misses to errors A through G, budget marking separately, and assign at most four step groups followed by a fresh rehearsal. Include the one-child route and sheet disposal. |
| s04.md:84 | FIRM | Family choice and access | Field 9 had no note in either language. Families could not see the unit's skill, try its activity or identify what leaving it out would omit. | Give the family talk and check-back in English and Spanish, name all seven omitted skill IDs and state how students 18 or older receive the note and choose. |

Counts: 7 FIRM, 0 SOFT.

For the layer above: none.
For the layers below: none.

Checked:

- Compared the full day-list text to all six displayed CSV columns. All 11 rows match word for word. Checked section spans, skills, codes, kinds, retrieval and assessment against the ledger. The year-end written sample returns to RS1 on day 63, with response on day 64.
- Checked the seven named standards and their progression rows, the shared card wording, subject seams, leave-out bridges, invented-only prompts, access options, disclosure route and scope of health. Checked the ten unit fields against the SEL approach and lens. The course has no DEFAULTS.md.
- Traced each final item to earlier instruction, its teaching section, a new case, a look-for and two sample answers. On day 40, 11 pairs × 2½ minutes = 27½ minutes. The other four pairs take 10 minutes on day 41. The day 36 probe identifies when parallel written turns are needed. The 40-minute allocations and day 42 response are planned timings.
- The initial unitplan.py check reported s04.md:11, :34, :35, :36 and :37, “TODO(writer) left”, and :40, “... and 23 more TODO(writer) lines”. It reported :141, “field 9 has no Spanish family note”, FAIL s04.md (7), and FAIL exit-kind for the missing goal map. Those line numbers are from the rendered plan. The last run printed `PASS docs/courses/social-and-emotional-learning-grades-9-to-12/s04.md` and no unit 4 section-file diagnostics.

Not checked: section plans, days, items.

The read found 7 FIRM. Fixed in the unit plan and re-checked:

1. Field 5 now contains the five keyed assessment items and the two-day rehearsal schedule.
2. The owner cells in field 5 now point to the sections that teach the sampled skills.
3. Fields 1 to 3, 8 and 10 now give the teaching arc, handoffs, printed materials, sources and sensitivity instructions.
4. Field 4 now retrieves all seven assumed rows on the three scheduled openings.
5. Field 5 now includes all eight teaching days in the goal map, with contrasting practice and exit tasks.
6. Fields 6 and 7 now connect the class sheet to timed, step-specific reteaching.
7. Field 9 now provides both family-note languages, the skill IDs and the student's choice at 18.

unitplan.py check: 0 failures on s04.md. Result after fixes: PASS.
<!-- read-hashes {"unit:social-and-emotional-learning-grades-9-to-12:4": {"docs/courses/social-and-emotional-learning-grades-9-to-12/s04.md": "049f64e093e52e81"}} -->
