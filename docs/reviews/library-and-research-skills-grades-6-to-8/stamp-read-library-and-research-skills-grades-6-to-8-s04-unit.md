STATUS: FAIL
Line: unit library-and-research-skills-grades-6-to-8 4

I read the full Unit 4 plan with its rendered facts against the frame, scope and sequence, four day rows, named standards, progression and library guidance. The day list was accurate. As found, the starter still had 23 writer prompts, including all four assessment rows. The revised plan can run the inquiry and sitting, but the rendered standards block still gives the wrong ownership history for all four codes.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s04.md:44 and rendered field 2, lines 13 to 16 after revision | FIRM | Standards ownership | The starter's four item rows and the rendered field say the standards begin here and are owned later. Frame line 233 identifies an earlier owner for each. | Remove the claim from the authored items and name the earlier owners in field 2. Correct the shared unit-plan renderer to distinguish review from work begun for a later owner. The rendered half remains open. |
| s04.md:5 | FIRM | Calendar | The header says the course meets about weekly. The grade 7 scope schedules these meetings in weeks 2, 4, 6 and 8. | Use the frame's unit name, the band school days 169, 178, 187 and 196, and the roughly fortnightly frequency. |
| s04.md:10 | FIRM | Research arc and withdrawal | Fields 2 and 3 leave the host question, search rule, independent inquiry, card withdrawal and handoffs as instructions to a future writer. | Model both navigation routes, check the three media, then have students share and reflect on a sourced finding. Place the paper T-shirt inquiry in week 6, the conditional ELA host, both grade 6 handoffs and the grade 8 returns. |
| s04.md:35 | FIRM | Retrieval | The five-minute slot has neither of the two required prompts nor a response to a miss. | Give separate grade 6 lateral-check and search-plan prompts, keys and a ten-minute practice-block reteach. |
| s04.md:44 | FIRM | Assessment | Section 4.1 has no actual items, records, keys or rubric. A teacher cannot administer the day 22 sitting from the specifications alone. | Supply a new question, navigable index, separate original and independent records, five judged prompts with paired samples, and two keyed prompts. Budget 35 minutes. |
| s04.md:51 | FIRM | Daily evidence | The goal map and evidence for days 19 to 21 consist of a writer prompt. | Map each day's production to a fresh search slip, upstream trace or individual log judgment, with its criterion and responses. |
| s04.md:57 | FIRM | Feedback and response | The single empty error row and blank marking plan cannot support the frame's day 24 corrections or day 29 groups. | Define five observable errors. Allocate marking outside class and prescribe the correction and fresh try for each group. |
| s04.md:69 | FIRM | Print access, safety and family communication | Fields 8 and 9 supply neither the closed paper route nor the adult response to unsafe results or disclosures. The family note is empty in both languages. | Supply the reference and source records, controls for paired devices and personal data, adult response and disclosure procedures, and English and Spanish home instructions. |
| s04.md:77 | FIRM | Sources and sensitivity | Field 10 leaves the provenance of the cases, the voices represented and the conditions for using the real historical host unspecified. | Distinguish original cases from the proposed licensed base. Identify the source voices, make the optional historical case contingent on checking its original record and the community's accounts, and identify materials still to prepare. |

Counts: 9 FIRM, 0 SOFT.

For the layer above: Correct the shared rendering of carried standards. Unit 4 reviews IV.B.1 from grade 4, IV.A.3 and IV.B.3 from grade 5, and VI.A.3 from grade 6. Its frame, progression and day rows already support those owners. Separately, remove the optional transfer of day 21's ten-minute share and self-check to day 22 in scope-and-sequence.md, lines 252 to 253. The ordinary path fits. The optional transfer needs 10 + 35 + 6 = 51 minutes in a 45-minute meeting.

For the layers below: none.

Late leans: none listed for Unit 4. The optional ELA host starts in week 7; the defined stand-alone case carries day 21 in week 6.

Checked:

- Compared all four printed day rows word for word with days.csv. Checked section, kinds, per-day skills and codes, retrieval on day 20, the assessment on day 22, later samples on days 28 and 35, and response on days 24 and 29.
- Checked both owned progression skills, their one-hop handoffs, the four local AASL phrases, and the course and subject requirements for search, judging, paper access, safety and the source record. No course DEFAULTS.md was present.
- Solved the assessment against its supplied records. The photo is a rehearsal, the bus tally covers helpers and two sources support the Saturday gate finding. Each decision requires a traceable reason. The simulated paragraph receives the same check as the other sources.
- Costed the sitting at 8 + 6 + 15 + 3 + 3 = 35 minutes for simultaneous work. Six groups of five can share in seven minutes on day 21, leaving three for individual reflection. Marking is budgeted separately at 30 × 3 = 90 minutes.
- The initial unitplan.py check reported s04.md writer prompts at rendered lines 28 to 31 and 34, then 18 more, a missing Spanish note at rendered line 112, and a missing goal map. After edits it printed PASS for s04.md and no lines naming u04 section files. A fresh plan_facts.py render independently reproduced the four incorrect ownership labels.

Not checked: section plans, days, items.

The read found 9 FIRM. Fixed in the unit plan and re-checked:

1. Corrected the unit title and meeting schedule in the header.
2. Completed the inquiry, skill-card sequence and handoffs in fields 2 and 3.
3. Supplied both retrieval tasks and their reteach in field 4.
4. Wrote and solved the timed assessment in field 5.
5. Added the goal map and three pieces of daily evidence in field 5.
6. Linked the error register to marking and response in fields 6 and 7.
7. Supplied the paper path, adult safety response and bilingual home note in fields 8 and 9.
8. Documented source status, voices and sensitivity work in field 10.

The ninth finding is partly corrected in fields 2 and 5. The shared renderer still inserts the false later-owner claim.

unitplan.py check: 0 failures on s04.md. Result after fixes: FAIL.
<!-- read-hashes {"unit:library-and-research-skills-grades-6-to-8:4": {"docs/courses/library-and-research-skills-grades-6-to-8/s04.md": "4133b07d2cea730f"}} -->
