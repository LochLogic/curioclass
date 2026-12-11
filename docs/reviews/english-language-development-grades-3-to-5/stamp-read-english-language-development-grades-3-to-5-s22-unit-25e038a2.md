STATUS: FAIL
Line: unit english-language-development-grades-3-to-5 22

I read the complete Unit 22 plan with its generated facts against the frame, scope and sequence, 17 day rows, progression handoffs, three standards codes and ELD planning guidance. The plan as found needed a model for explaining a group's choices and their effects, and its day 420 ticket gave students someone else's sentence to revise. Both are fixed. Two errors persist in the required facts view. It assigns the SI standard to the wrong owner and omits one of the two day 410 retrievals. The teaching plan gives the correct owner and both retrieval tasks.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s22.md:3, generated field 2, line 16 | FIRM | Standard ownership | The facts say SI Explain is “owned and assessed in this unit on its unmarked days.” The frame's Unit 22 row and the grade 5 progression carry it from grade 4 Unit 13. Only the mathematics codes occur on assessment days 423 and 424. | In the shared facts output, label this SI code “carried from grade 4 Unit 13, practiced on days 413 and 419.” The two mathematics codes keep their end-of-unit items. |
| s22.md:3, generated field 4, lines 60 to 62 | FIRM | Retrieval inventory | The generated table lists only g4-ma-explain. The day 410 retrieves cell and the scope's retrieval table both name g4-ma-explain and g4-si-explain. A teacher using that table alone misses the change-of-plan task. | Render both IDs from the day 410 retrieves cell, each as grade 4 retrieval on day 410. The two tasks already appear at s22.md:41 and 42. |
| s22.md:13, 17 and 21 | FIRM | Progression handoff | The SI supports stopped at the group's choice or purpose. The grade 5 row supplies a result clause at levels 1 and 2 and a causal follow-up at levels 3 and 4. The plan named the group routine without a worked chain showing how choices on a longer problem lead to a result. | Fixed. Teach the result clause, trace two cart totals into a single comparison, and give each entry point its choice-and-effect support. |
| s22.md:98 and 117 | FIRM | Day 420 evidence | The ledger goal is “Self-check page: name a form and its job (what \"which means\" adds after a step), judge one's own piece against the unit's goal, and revise one part.” The plan called for revision “on another step of one's own piece,” but the ticket supplied the writer's draft. | Fixed. Each student now writes the jar step, marks their own wording against the self-check, and revises that ending for a grade 4 reader. |
| s22.md:107 | SOFT | Day 410 exit | A slash immediately before “because” earns the sample key even if the reader cannot identify the reason in a differently ordered sentence. | Use a fresh sentence with the reason first. Ask which words explain why the step fits. |
| s22.md:109 | SOFT | Day 412 exit | The bell prompt elicits a reason for multiplying. Its passing example can omit what the product measures, the second link in the rehearsed form. | Ask for one sentence explaining what the bell calculation finds and why it fits. Accept a reason and a total length expressed in the student's own words. |
| s22.md:110 | SOFT | Day 413 exit | The key assumes the group wants the original length of the broken stick. The prompt leaves its purpose implicit, although subtraction could answer a question about the difference between the pieces. | Give the group's purpose before its “Why not subtract?” question: “The group wants to know how long the stick was before it broke.” |

Counts: 4 FIRM, 3 SOFT.

For the layer above: Correct the shared facts output for standard ownership and day 410 retrieval as specified in the first two findings. The frame, scope, day ledger and progression already agree.

For the layers below: none.

Late leans

- g5-ma-explain → math:m5-decimal-operations: (d) stands as written. Band days 409 and 410 use previously taught Unit 4 fractions and grade 4 retrieval. The first decimal model is on band day 411, grade 5 day 91, when math Unit 7 opens.

Checked:

- The raw day list matches all 17 ledger rows word for word. Section 22.1 owns all three items. The day kinds total 5 Understanding, 3 Fluency, 6 Application, 2 Check and 1 Respond. The mid-year and year-end references match the scope.
- Checked the grade 4 and grade 6 handoffs, both mathematics modes, the carried SI standard, host timing, talk before writing, support withdrawal, the three entry points and the shorter-year fold-in. Read the ELD lens, rubric criteria, subject approach and unit-plan field definitions. The course has no DEFAULTS.md.
- Solved each assessment case and checked its owner, prior teaching, look-fors and samples. The sign-tie sequence is H M K T (0.46 m per tie), the available clay is 1.15 kg, and each bottle gets 0.30 L. Reviewed all 14 teaching-day exits.
- Day 410 takes 3 + 10 + 7 + 7 + 3 = 30 minutes. Fifteen talk turns at 72 seconds take 18 minutes. Day 423 takes 4 + 6 + 18 + 2 = 30. On day 424 the other 15 turns run within the 25-minute writing block, leaving each speaker over 23 minutes to write. Day 425 takes 3 + 18 + 6 + 3 = 30. Marking and grouping after class have a separate 35-minute budget.
- Checked the error explanations and remedies, print materials, disability accommodations, paper records, family note in both languages and sources. The tasks use school or invented situations, allow home-language rehearsal and both decimal separators, and require no personal disclosure.
- `unitplan.py check` printed `PASS docs/courses/english-language-development-grades-3-to-5/s22.md` and no Unit 22 section-file lines. Rendering the facts again after the edits reproduced findings 1 and 2.

Not checked: section plans, days, items.

The read found 4 FIRM. Fixed in the unit plan and re-checked:

1. Field 2 now models the effect of a choice on day 413 and supplies the progression's result language at the named entry points. The two branch totals are 0.86 m and 0.64 m. Their difference is 0.22 m.
2. Field 5 now has students revise their own jar explanation on day 420. The goal map, ticket and sample ending agree.

unitplan.py check: 0 failures on s22.md. Result after fixes: FAIL.

<!-- read-hashes {"unit:english-language-development-grades-3-to-5:22": {"docs/courses/english-language-development-grades-3-to-5/s22.md": "25e038a23ae76c01"}} -->
