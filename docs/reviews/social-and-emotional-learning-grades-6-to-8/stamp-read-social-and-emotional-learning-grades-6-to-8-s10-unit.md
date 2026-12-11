STATUS: PASS
Line: unit social-and-emotional-learning-grades-6-to-8 10

The cold read found an unfinished starter for grade 7's *Inside and shown*. Its 11 day rows matched the ledger, but a teacher could not teach or assess the unit from the placeholders. I read the full plan with its rendered facts against the frame, scope and sequence, progression, named standards and SEL guidance. The initial verdict was FAIL. All seven hard faults were repairable within the unit plan. The locations in the findings table refer to the file as found.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s10.md:53 | FIRM | End-of-unit assessment and ownership | All four item rows are blank. All are assigned to 10.3, though two assess the work of 10.1 and coaching belongs to 10.2. | Give 10.1 the inside/shown ratings and both value-linked chains, 10.2 the individual coaching turns, and 10.3 the honest action and cost. Write unseen cases, separate prompts, look-fors and paired samples. |
| s10.md:60 | FIRM | Application evidence | The goal map is a placeholder. There is no instrument for seeing SM1 on day 101 or SA7 and SA8 on day 104. | Supply nine distinct exit and practice shapes with prompts and keys. Collect the teammate-reading slip on 101 and the feedback response on 104. Check the private SA7 plan at the student's desk. |
| s10.md:17 | FIRM | Safe participation | The copied day notes protect against personal disclosure, but the plan gives no procedure for checking SA7 privately or for a student who cannot rehearse publicly. | Use invented characters throughout. Have the card or adult supply pressure. Provide private, written and accessible rehearsal choices, the disclosure route and step-only marking. |
| s10.md:7 | FIRM | Teaching sequence and handoffs | The title, three section names, models, withdrawal dates, handoffs and materials are empty or generic. A teacher cannot take students from a model to independent work. | Name the sections, show the seven skills on cases and identify the first independent days. Name the cards, originals, earlier and later units, core link and year-end sample. |
| s10.md:36 | FIRM | Retrieval | Nine openings name a row but supply neither the question nor what to do on a miss. | Give one keyed scenario per opening, with the scheduled parts on days 96, 99 and 102. Fit the repair inside five minutes and specify the replacement ten-minute bridge on day 96. |
| s10.md:66 | FIRM | Marking, time and response | The error register and marking plan are blank. No schedule lets the teacher hear both coaches in 15 pairs or form the prescribed response groups from evidence. | Key each error to a repair, allocate coaching across days 101, 104 and 105, separate after-class marking from instruction, and allocate the full day 106 to response and self-check. |
| s10.md:82 | FIRM | Family handoff | Day 106 calls for a bilingual family note. Field 9 contains only a writer instruction. | Give the five shared cue words and an invitation to agree on a home signal in both languages. Supply the seven grade 7 row IDs for a school omitting the unit. |

Counts: 7 FIRM, 0 SOFT.

For the layer above: none
For the layers below: none

Checked:

- Compared all 11 day-list lines, including goals, codes and notes, directly with days.csv. Each matched word for word. Checked section boundaries, kinds, skills, assessment and retrieval placements, and school-day numbering.
- Traced all seven grade 7 progression rows one hop back and forward. Compared the named CASEL lines, card words, grade 8 ownership, the grade 7 mid-year and year-end checks, and the ELA, PE, health and library links. The unit 14 contrast uses the owner case in the frame and progression.
- Checked the subject standard, lens, approach fields and shared unit-plan fields, invented scenes, family privacy, body-tool choices, disclosure route, paper materials, fidelity checklist and English and Spanish notes. The course has no DEFAULTS.md.
- Checked cases, keys, samples, exit kinds and the shortened path. For 30 students, 8 + 2 + 5 pairs each get both coaching turns. The remaining five pairs take 10 teacher minutes on day 105, while each called student still gets 21 minutes of page time. Day 106 totals 5 + 16 + 6 + 3 = 30 minutes.
- Initial unitplan.py output for s10.md (rendered line numbers): lines 11, 34, 35, 36 and 37 reported `TODO(writer) left`. Line 40 reported 27 more such lines. Line 135 reported no Spanish family note. The checker printed `FAIL docs/courses/social-and-emotional-learning-grades-6-to-8/s10.md (7)` and a separate `FAIL exit-kind` for the missing goal map. After the last edit it printed `PASS docs/courses/social-and-emotional-learning-grades-6-to-8/s10.md`. No line named a u10 section file.

Not checked: section plans, days, items.

The read found 7 FIRM. Fixed in the unit plan and re-checked:

1. Field 5 now assigns each check part to its teaching section and gives usable unseen prompts, keys and samples.
2. Field 5 now maps all nine teaching days and locates the three Application evidence points.
3. Fields 2, 5 and 7 now specify private checks, accessible rehearsal, disclosure and disposal of the class sheet.
4. The header and fields 2, 3, 8 and 10 now name the sections, show the skill sequence, identify the handoffs and list the paper materials and source records.
5. Field 4 now gives the nine retrieval prompts, the repairs and the leave-out bridge.
6. Fields 5 to 7 now allocate the 15 pairs, after-class marking, eight error repairs and the day 106 groups.
7. Field 9 now supplies the family note in both languages and the leave-out IDs.

unitplan.py check: 0 failures on s10.md. Result after fixes: PASS.
<!-- read-hashes {"unit:social-and-emotional-learning-grades-6-to-8:10": {"docs/courses/social-and-emotional-learning-grades-6-to-8/s10.md": "e1e62a6851f6b3e4"}} -->
