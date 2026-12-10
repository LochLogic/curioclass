STATUS: PASS
Line: unit social-and-emotional-learning-grades-k-to-2 14

I read the unit file in full, including its rendered facts, against the band frame, scope and sequence, eleven day rows, seven progression skills and their grade 1 and 3 handoffs. As found, the day list matched its source, but the file was still a starter: a teacher had neither a complete skill sequence to rehearse nor items with which to assess it. The eight findings below refer to the original file's line numbers. All were fixed and the revised plan passes the contributor read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s14.md:47 | FIRM | End-of-unit evidence | All 12 item cells were empty. There was no actual rehearsal to observe or unseen page to administer, including the separate mixed-feeling picture. | Supply the day 145 and 146 prompts, look-fors, meeting and missing samples, and error keys. Give each child one unseen SM2 performance and reuse that record. |
| s14.md:50 | FIRM | Section ownership | The starter assigned all items to 14.3, including those that teach or check the first two sections' skills. | Assign SA1/3/5 to 14.1 and SM1/2 to 14.2, including the observation. Keep SM3, AASL.V.D.1 and SM7 with 14.3. |
| s14.md:11 | FIRM | Teaching sequence | The frame's three groups had no names in the header and field 2 gave no model, paired rehearsal or independent turn for the assessed skills. | Restore the frame title, name the sections and specify models on 137/140/143, partner practice on 138/141/144 and withdrawal on 139/142/145. Use the shared calm-down cue and the two-step grade 2 form. |
| s14.md:23 | FIRM | Handoffs and retrieval | The inherited skills had no runnable prompts or response to a miss. The retrieval task table omitted day 137 altogether. | Name the grade 1 handoffs and grade 3 destinations. Give the earlier-depth prompt, expected response and repair for each row on 137/140/143, with the conditional day 140 bridge. |
| s14.md:67 | FIRM | Daily evidence | The goal-map instruction stood in place of all nine teaching-day exits. | Write each exit and its look-for with meeting and missing answers. Match its form to the day's verb and distinguish practice from the exit. |
| s14.md:73 | FIRM | Marking and response | The empty error register and response allocation left no way to schedule 15 pairs, mark the page or decide what to reteach. | Key the misses to seven errors. Time the pairs and class page, budget teacher marking separately, group by missed step and state which column survives to day 149. |
| s14.md:85 | FIRM | Materials and safe delivery | The hook story, print supplies and sources were unspecified. The teacher had directions to write a sensitivity note, with no application to the unit's scenes and private pages. | Identify the original story and cards, print quantities, attribution and materials still to make. Specify teacher-only pressure roles, body choices, the disclosure route, private responses and the scenes for sensitivity reading. |
| s14.md:89 | FIRM | Family activity | Day 147 directs the teacher to send the home calm-plan activity, but field 9 contained only a placeholder. | Provide the two-step activity in English and Spanish and name the seven uncovered skills if the school omits the unit. |

Counts: 8 FIRM, 0 SOFT.

For the layer above: none
For the layers below: none

Checked:

- All eleven day-list rows matched days.csv word for word, including codes and notes. Section spans, day kinds, skills, retrievals and assessment flags matched the source rows.
- Seven named CASEL codes matched casel-5.txt. AASL.V.D.1 matched the SM3 progression row. Checked grade 1 prerequisites, grade 3 handoffs, ELA and health seams, and the day 148 and 180 course-level checks.
- Checked each SEL unit field against STANDARD.md, APPROACH.md, the lens and UNIT-PLAN.md. Checked new cases, teacher-only keys, access, family choice, unsupported claims and the disclosure route. No course DEFAULTS.md was present.
- At 30 children, day 145 assigns 12 pairs × 45 seconds = 9 minutes. The remaining three pairs use 2 minutes 15 seconds inside day 146's four-minute opening. The whole-class read-aloud page gets 14 minutes and collection gets two. Teacher marking and day 147 response are separate.
- Initial unitplan.py output for s14.md (rendered lines): 11, 32, 33, 34 and 35 reported writer placeholders, and 38 reported 29 more. Line 99 reported the empty AASL.V.D.1 observation, line 144 the missing Spanish note and the exit-kind check the missing goal map. Final output: PASS docs/courses/social-and-emotional-learning-grades-k-to-2/s14.md. No output named a u14 section file.

Not checked: section plans, days, items.

The read found 8 FIRM. Fixed in the unit plan and re-checked:

1. Field 5 now supplies the observed performances and all page prompts with keys.
2. Field 5 now identifies the teaching section that owns each item.
3. The header and field 2 carry the frame title, section names, teaching models and independent turns.
4. Fields 3 and 4 explain handoffs, retrieval and the leave-out bridge.
5. Field 5 maps all nine teaching days to scored or formative evidence on a fresh case.
6. Fields 6 and 7 connect each error to a response and budget the checks and marking.
7. Fields 2, 8 and 10 specify safe rehearsal, original print materials, sources and pending production.
8. Field 9 supplies the home activity and leave-out text in both languages.

unitplan.py check: 0 failures on s14.md. Result after fixes: PASS.

<!-- read-hashes {"unit:social-and-emotional-learning-grades-k-to-2:14": {"docs/courses/social-and-emotional-learning-grades-k-to-2/s14.md": "8590de06a42a18f1"}} -->
