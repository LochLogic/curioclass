STATUS: FAIL
Line: unit english-language-development-grades-6-to-8 8

Unit 8 was a starter plan. Its 26 day rows matched the ledger, but a teacher could not administer the blank checks or follow the stated retrieval schedule. I read the complete plan with its rendered facts against the band frame, scope and sequence, day rows, standards and progression. Six hard faults were fixed in s08.md. The assessed talk still lacks its full code coverage in days.csv, and the generated facts still attribute a reviewed skill to the wrong unit. Both prevent a passing contributor read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| days.csv:156–157 (days 155 and 156), scope-and-sequence.md:18–19 | FIRM | Assessed modes | Both halves of the class must explain a method and argue a judgment to the teacher. Day 155 lists only interpretive codes. Day 156 lists expressive argument but omits expressive explanation and its skill. | Add both mathematics expressive codes to day 155. Add the Explain expressive code and g6-ma-explain to day 156. Keep the same task and days. |
| s08.md, rendered field 2:24, frame.md:270 and :275 | FIRM | Skill ownership | The rendered “Progression skills owned” line includes g6-si-explain. Unit 3 places that row. Unit 8 retrieves it on day 145, as its own rendered field 3 also shows. | Render the two mathematics rows as placed in unit 8 and g6-si-explain as reviewed from unit 3. Preserve the day 145 retrieval. |
| s08.md:39, :46–56 (as found) | FIRM | Assessment | Every item cell was a writer prompt. There was no individual task to hear, key, or entry-point evidence for judging talk and writing. | Supply the stencil ratio item, the Mosaic drawers text, two interpretive prompts, one talk prompt and one written critique, with owner, look-fors, paired samples at all three entry points and access directions. |
| s08.md:27 (as found) | FIRM | Retrieval | Field 4 explicitly denied any retrieval in the unit. The ledger names three rows on day 133 and SI Explain on day 145. | Restore the ten-minute day 133 retrieval and the day 145 conditional survey plan, with prompts, sample responses and a modeled repair. |
| s08.md:11–23 (as found) | FIRM | Language sequence | The plan left the hook, forms, limits, scaffold withdrawal and handoffs blank. Students had no planned path from the host text to an independent critique. | Use the frame's question and hosts, model a ratio relationship, build and rehearse explanations and critiques, then withdraw the supports on the ledger's days. Name the grade 5, unit 7 and grade 7 handoffs. |
| s08.md:58 (as found) | FIRM | Teaching-day evidence | The required goal map had no rows. There was no way to check the taught forms before the assessment. | Add one fresh exit for each of the 22 teaching days, with its verb, kind, examples of meeting and missing the goal, and a different practice task. |
| s08.md:64–72 (as found) | FIRM | Response | The error register and group instructions were blank, so day 157 could not deliver its planned reteaching. | Connect four observable errors to specific repairs. Budget the teacher's marking separately and give the 45-minute group and one-child schedules. |
| s08.md:76–85 (as found) | FIRM | Language access | The bilingual family note required by the frame was absent. The unit gave no family-facing example of the language goal or invitation to practice it in a chosen language. | Supply the English and Spanish note, the practiced form and an optional sharing task. Specify the paper materials, school-only survey constraints, home-language supports and sensitivity reads. |
| s08.md:7 (as found) | SOFT | Section length | The plan flagged its single 26-day section but offered the lead no usable break. The existing section can run as scheduled. | Replace the writer prompt with a proposed break after the mid-unit check on day 146. Keep the current section and item ownership. |

Counts: 8 FIRM, 1 SOFT.

For the layer above:

- In data/plans/english-language-development-grades-6-to-8/days.csv, append `~WIDA.ELD-MA.6-8.Explain.Expressive` and `~WIDA.ELD-MA.6-8.Argue.Expressive` to day 155's codes. Append `~WIDA.ELD-MA.6-8.Explain.Expressive` to day 156's codes and `g6-ma-explain` to its skills. The existing interpretive items, writing task and private talk turns all still fit. Refresh the plan's day list from the approved rows.
- Correct the field 2 fact rendered by plan_facts.py so that unit 8 places `g6-ma-explain` and `g6-ma-argue`, and reviews `g6-si-explain` from unit 3. The frame and the day 145 skills and retrieval cells already distinguish these roles.

For the layers below: Identify the classroom host ratio page and its printed credit. At section assembly, compare the final student-only check sheets with the host, section materials and item ledger before release. The cold read compared the new cases with the permitted materials only. The checker named no u08-*.md file.

Late leans: none in unit 8 in the course's school_year.py pack.

Checked:

- Read the ELD rubric criteria, lens, subject approach, unit fields and the applicable repository read rules. The course has no DEFAULTS.md. Checked the five named standards entries and the three grade 6 rows with their grade 5 and grade 7 links.
- Independently compared all six day-list columns word for word with all 26 rows. Section 8.1 owns days 132 to 157, comprising 7 understanding, 5 fluency, 10 application, 3 check and 1 respond. The goal map covers exactly days 132–145 and 147–154.
- Checked the ratio key (24 ÷ 4 × 7 = 42), the new equation (91 ÷ 13 = 7), and the first invalid transition (subtracting 13). Checked role-circle practice, the audience change, the support withdrawals on days 137 and 154, and the unscored handoff through days 158–160.
- Day 146 uses 5 + 30 × 1 + 5 + 5 = 45 minutes. Day 155 uses 10 + 15 × 2 + 3 + 2 = 45. On day 156 the 15 remaining talks occur inside a 35-minute writing window, leaving each speaker at least 32 minutes to write. Day 157 uses 5 + 4 × 8 + 8 = 45. Marking the writing takes 30 × 2 = 60 minutes outside class.
- The initial unitplan.py check named s08.md at rendered lines 11, 30, 31, 32 and 33 for writer markers, at line 36 for 18 additional markers, and at line 133 for the absent Spanish family note. It also reported a missing goal map. Final checker line: `PASS docs/courses/english-language-development-grades-6-to-8/s08.md`.

Not checked: section plans, days, items.

The read found 8 FIRM. Fixed in the unit plan and re-checked:

1. Field 5 now has usable checks for days 146, 155 and 156, including timing, access, look-fors and samples by entry point.
2. Field 4 now places the specified retrieval on days 133 and 145.
3. Fields 1–3 name the host texts and tasks, model the forms, withdraw supports, and trace the handoffs and unscored record.
4. Field 5 now maps all 22 teaching days to exits.
5. Fields 6–7 supply error-specific repairs, marking time and a response schedule for 30 students or one learner.
6. Fields 8–10 now supply the bilingual note, paper path, privacy controls and source and sensitivity follow-up.

unitplan.py check: 0 failures on s08.md. Result after fixes: FAIL. Two FIRM remain outside the unit plan.
<!-- read-hashes {"unit:english-language-development-grades-6-to-8:8": {"docs/courses/english-language-development-grades-6-to-8/s08.md": "dbcf5e12fdcdd198"}} -->
