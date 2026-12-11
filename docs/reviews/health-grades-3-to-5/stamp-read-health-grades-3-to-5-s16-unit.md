STATUS: PASS
Line: unit health-grades-3-to-5 16

I read the unit plan and its rendered facts against the frame, scope and sequence, five day rows, four grade 5 progression rows and their handoffs. As found, the plan had the correct day list but still contained writer prompts in place of the instruction, checks and responses that a teacher would need. It failed the initial read. The revised plan passes the contributor read. Locations in the table refer to the file as found.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s16.md:46 | FIRM | End-of-unit assessment | The four code rows have no items or keys. A teacher cannot assess the day 69 goal or the required valuing reason. | Write four unseen facts-in-use cases and a separate valuing case. Specify each look-for, a meeting answer, a missed answer and section 16.1 ownership. |
| s16.md:10 | FIRM | Skill progression | The title repeats the unit number. The plan has no opening case, source-check model, rehearsal or objectives leading to the unaided task. | Restore the frame title. Teach the four source questions with the picnic case, rehearse with the card on day 65, withdraw it on day 66 and practice with three claims before the check. |
| s16.md:55 | FIRM | Teaching-day evidence | The goal map and every independent exit are missing. | Give each teaching day a fresh production task matching its goal, a contrasting practice task, look-fors and two example answers. |
| s16.md:35 | FIRM | Retrieval and handoffs | Days 65, 67 and 68 have no prompts or repairs for the three assumed grade 4 rows. The handoffs are blank. | Put a five-minute prompt, expected evidence and same-day repair on each scheduled day. Identify the earlier units, later uses and course checks. |
| s16.md:61 | FIRM | Marking and response | There is no usable error register, marking allocation or way to return and act on the check as the scope requires. | Key errors A to F to repair moves. Time the concurrent sitting, budget teacher marking separately and redo one missed step at the day 70 exit. |
| s16.md:81 | FIRM | Facts and safety | The required health facts have no sources or dates in the plan. The safety field gives the writer instructions instead of giving the teacher controls. | State four decision facts with dated sources. Use fictional care and food cases, an alternate case, a private route to help and a disclosure procedure. Bound the task to seeking help. |
| s16.md:73 | FIRM | Materials and home task | The print path and bilingual task required by the day rows are absent. | Specify the printed inputs for each day and the one-screen equivalent. Give the same fictional home task in English and Spanish with a trusted school adult option. |

Counts: 7 FIRM, 0 SOFT.

For the layer above: In scope-and-sequence.md:290, change unit 16's PHW entry from `16 (6, 10, 11, 12)` to `16 (5, 6, 10, 11, 12)`. In the day 65 note in days.csv, add `HECAT.PHW.HBO5` alongside the existing outcomes. Frame row 16 and progression row `g5-phw-health-information` already name germ prevention. The day 65 picnic sign serves it within the scheduled source-check task, so the omission in the coverage records does not prevent teaching or assessing the unit.

For the layers below: none.

Checked:

- Verified section 16.1, four Understanding days, one Check day and exact text in all five day-list rows. Checked the grade 4 retrievals, later progression handoffs, day 75 and day 88 samples and the optional return in unit 21.
- Checked the five named NHES codes and six HECAT outcomes against their entries. NHES.S3.5.3 is practice from grade 4. The four grade 5 assessment codes each have a distinct task.
- Checked the health standard, lens, approach, shared unit fields and read-severity rules. No course DEFAULTS.md was present. Checked the named health sources, both private self-checks, fictional cases, access routes and the bilingual family task.
- Solved each exit and assessment case against its look-fors. Verified the card is withdrawn before the check and the teacher scores the valuing reason independently of the choice.
- Day 69 takes 3 + 4 + 7 + 5 + 5 + 4 + 2 = 30 student minutes. The 30 students work concurrently. Marking takes about 30 × 3 = 90 teacher minutes after class. Five response minutes count once on day 70.
- The initial unit checker reported remaining writer prompts, the missing Spanish note and the missing goal map. The final command printed `PASS docs/courses/health-grades-3-to-5/s16.md` and no lines naming a unit 16 section file.

Not checked: section plans, days, items.

The read found 7 FIRM. Fixed in the unit plan and re-checked:

1. Field 5 now has five scored cases, including the independent source check and the valuing item.
2. The title and field 2 now name the unit, teach the source check and specify the card withdrawal.
3. Field 5 now maps and keys all four independent exits.
4. Fields 3 and 4 identify the handoffs and supply all three retrievals and repairs.
5. Fields 5 to 7 allocate the check, teacher marking and subsequent response and link errors to specific repairs.
6. Fields 2 and 10 supply the safety controls, decision facts, sources and outstanding expert-read record.
7. Fields 8 and 9 specify paper materials and the English and Spanish home task.

unitplan.py check: 0 failures on s16.md. Result after fixes: PASS.
<!-- read-hashes {"unit:health-grades-3-to-5:16": {"docs/courses/health-grades-3-to-5/s16.md": "f3cd6c4c024c5022"}} -->
