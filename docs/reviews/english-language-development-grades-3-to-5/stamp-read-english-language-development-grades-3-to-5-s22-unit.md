STATUS: FAIL
Line: unit english-language-development-grades-3-to-5 22

I read the complete Unit 22 plan, its generated facts, the grade 5 frame and scope entries, all 17 ledger rows, the relevant progression handoffs and the three named standards. As found, this was a starter with a correct day list and no usable checks. Seven hard faults were repaired in the unit plan. One remains in the generated facts: field 2 assigns assessment of SI Explain to Unit 22, although the frame assigns that standard to grade 4 Unit 13 and neither Unit 22 check day lists it. Locations below refer to the plan as found unless marked “rendered.”

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s22.md:16 (rendered, field 2) | FIRM | Standard ownership | The generated line says SI Explain is “owned and assessed in this unit on its unmarked days.” Days 413 and 419 teach or practice it. Days 423 and 424 assess mathematics Explain. | Correct the generated ownership line to “Carried from grade 4 Unit 13. Practiced here on days 413 and 419.” The written plan now gives that allocation. The generated assertion persists. |
| s22.md:45 | FIRM | End-of-unit evidence | All three item cells and the teacher's key were blank. Students could neither take the assessment nor show the goal at any entry point. | Supply the new reordered solution, individual talk and independent writing tasks, with answers, error letters, entry-point look-fors, sample responses and accommodations. |
| s22.md:36 | FIRM | Retrieval | The ten-minute slot contained no prompt, and the facts table named only g4-ma-explain. The scope and the ledger's retrieves cell require g4-si-explain as well. | Ask for a partial-products explanation and the reason for changing a plan on a fraction problem. Give the teacher a model and retry for each miss within day 410. |
| s22.md:11 | FIRM | Language instruction | The title and field 2 did not identify the host problem or supply the model, language sequence, entry points or withdrawal days. Students were asked to explain independently on day 418. | Restore the frame title and hosts. Start with a familiar fraction, open decimal work on day 411, model and jointly build the form, then withdraw each support on its named day. |
| s22.md:57 | FIRM | Daily evidence | The goal map was a writer instruction. None of the 14 teaching days specified how to elicit the day's language on a fresh case. | Supply the goal, exit kind, distinct practice and exit shapes for days 409 to 422, with a case, one ask and two sample responses per day. |
| s22.md:63 | FIRM | Marking and response | An empty error register and no marking or response schedule left the teacher without a way to hear 30 students or group the next day's repairs. | Map three errors to distinct repairs, allocate 15 individual talk turns per check day, and budget marking outside class and response on day 425. |
| s22.md:22 | FIRM | Handoffs | Field 3 left the grade 4 links, their transfer to grade 6 and the return on the grade 5 year-end check unwritten. | State what Units 13 and 15 hand on, name the two grade 6 uses, place the return after Unit 24 on days 458 to 460, and give the host teacher the two-line note. |
| s22.md:75 | FIRM | Access, family communication and sources | Fields 8 to 10 had no usable print or access plan, English or Spanish family message, or record of the host and original materials. | Supply the print materials and learner supports, write both family notes including the two decimal conventions, and identify the original texts, source limits and sensitivity and Spanish reads. |
| s22.md:7 | SOFT | Section length | The starter called for a possible break in the 17-day section but did not propose one. | Record a possible break after day 417. Keep section 22.1 as the owner of all three items under the existing ledger. |

Counts: 8 FIRM, 1 SOFT.

For the layer above: The frame, scope and progression already agree on SI ownership. In scripts/unit_skeleton.py, have the ELD ownership note use the frame's owned-standards cell and the progression's owner grade. A code on an unassessed teaching day cannot establish ownership. For Unit 22 the generated note must identify grade 4 Unit 13 as owner and days 413 and 419 as practice. Keep the ledger's two end-of-unit days and their mathematics codes. The proposed section break after 417 is optional.

For the layers below: none. The checker printed no Unit 22 section-file lines.

Late leans

- (d) g5-ma-explain → math:m5-decimal-operations stands as written. ELD uses the already-taught Unit 4 fraction problems on grade 5 days 89 and 90. The first decimal model is on grade 5 day 91, when math Unit 7 begins.

Checked:

- Compared the six printed day-list columns word for word against all 17 CSV rows. Checked section, skills, assessed codes, retrieval, school-year and band-day numbering against the frame and scope.
- Checked the ELD rubric, lens, approach, unit fields and read rules. The course has no DEFAULTS.md. Verified the named standards and the grade 4 to grade 5 to grade 6 handoffs.
- Traced instruction to the audience change, independent use and assessment. Verified SI withdrawal after day 352, mathematics withdrawal after day 414 for levels 5 and 6, day 420 for levels 3 and 4, and removal of clozes before the check for levels 1 and 2.
- Solved the three assessment cases. The sign-tie order is H M K T (0.46 m per tie), the clay available is 1.15 kg, and each bottle gets 0.30 L. The cards supply the arithmetic and the expressive answers must supply the reasons. Checked the exit tickets, error keys, read-alouds, paper access and voluntary home-language use.
- Checked 15 turns × 72 seconds = 18 minutes on each day. Day 423 totals 4 + 6 + 18 + 2 = 30 minutes. Day 424 totals 3 + 25 + 2 = 30, with the last 15 turns during writing. Day 425 totals 3 + 18 + 6 + 3 = 30.
- Initial unitplan.py check reported the TODO(writer) groups at rendered lines 11, 27, 28, 29, 30 and 33 (18 further lines summarized), the missing Spanish note at rendered line 124, and the missing goal map. The final run printed PASS for s22.md.

Not checked: section plans, days, items.

The read found 8 FIRM. Fixed in the unit plan and re-checked:

1. Field 5 now supplies the three assessment tasks, entry-point keys and access arrangements.
2. Field 4 now retrieves both grade 4 rows on day 410.
3. The header and field 2 now name the hosts and teach the language through independent use.
4. Field 5 now maps and keys all 14 teaching-day exits.
5. Fields 6 and 7 now connect errors to repairs, individual talk turns and a timed response.
6. Field 3 now identifies both handoffs, the year-end return and the host-teacher note.
7. Fields 8 to 10 now supply paper access, learner supports, both family notes and source and sensitivity notes.

unitplan.py check: 0 failures on s22.md. Result after fixes: FAIL. The rendered field 2 ownership claim still conflicts with the frame.

<!-- read-hashes {"unit:english-language-development-grades-3-to-5:22": {"docs/courses/english-language-development-grades-3-to-5/s22.md": "1ec5431457b6837b"}} -->
