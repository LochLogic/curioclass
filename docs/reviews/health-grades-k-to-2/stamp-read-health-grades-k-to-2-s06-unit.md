STATUS: FAIL
Line: unit health-grades-k-to-2 6

I read the full unit 6 plan in its stored and rendered forms against the course frame, scope and sequence, day rows, progression and health guidance. As found, it was a starter with 24 writer prompts. The four day rows matched the ledger word for word, but the ledger assigned an eye-and-ear outcome to the germ lesson. Two generated statements also contradicted the frame or ledger. Five hard faults could be repaired in the unit plan. The three source faults remain visible to the next reader.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| days.csv:31, days.csv:32 | FIRM | Outcome placement | Day 30 claims HBO3 for germs. Day 31 teaches eye and ear protection without HBO3. HBO5 belongs on both days because the cough routine returns on day 31. | Set day 30 to HBO1 and HBO5, and day 31 to HBO3, HBO4 and HBO5. Retain the day goals and skills. |
| s06.md:75 (final rendered view) | FIRM | Assessment time | The generated time line tells the teacher to fit the items into five minutes. The day 32 note reserves those five minutes for response. The actual directions, concurrent work and collection take 25 minutes before response. | Render 25 minutes for the check and collection, followed by 5 minutes for response. Exclude response-only minutes from the item budget. |
| s06.md:20 (final rendered view) | FIRM | Carried model | The generated field says the frame names no model. The frame's unit 6 row explicitly names and models the cough-and-wash card. | Qualify the empty models-table message or read the card from the frame's unit row. |
| s06.md:10 (as found) | FIRM | Instruction and safety | The goals and day notes named a skill, but the steps, teaching sequence, decisions, sourced facts and practical arrangements for rehearsing safely were writer prompts. A teacher had no model to demonstrate. | Supply the three pictured steps, a teacher demonstration, rehearsal with feedback, day 31 withdrawal, day-specific safety arrangements and dated fact sources. |
| s06.md:35 (as found) | FIRM | Retrieval | All three retrieval rows lacked a prompt or a response to a miss. The plan did not show how to use the kindergarten handoffs before teaching. | Supply a five-minute prompt and retry for each day, identify the four earlier skills and name where the grade 1 skills return. |
| s06.md:46 (as found) | FIRM | Assessment | All three assessment rows were empty. There was no scorable task, sample, or teaching-day exit. | Write unseen day 32 items and the school-routine observation rubric. Give each item look-fors, examples and an owner. Add exits and contrasting practice for days 29 to 31. |
| s06.md:58 (as found) | FIRM | Marking and response | There were no usable error letters or directions for responding from the school record. Nothing allocated the check and response within 30 minutes. | Match errors A to G to specific repairs. Give the class a concurrent check, the teacher a separate marking estimate, and the five-minute response a place before follow-up on day 40. |
| s06.md:74 (as found) | FIRM | Home task | Day 29 required a home task. The family field had only a writer prompt. | Supply the English and Spanish task, a trusted school adult option and a private chart. |
| s06.md:1 (as found) | SOFT | Title | “Unit 6: Unit 6” did not identify the unit. | Use the frame title “Habits that keep germs away.” |

Counts: 8 FIRM, 1 SOFT.

For the layer above:

- In `data/plans/health-grades-k-to-2/days.csv`, start the day 30 note with “HECAT.PHW.HBO1, HBO5.” Start the day 31 note with “HECAT.PHW.HBO3, HBO4, HBO5.” Update the unit's verbatim day list when the ledger correction lands.
- For the lead's shared renderer, change the time rule in `scripts/unit_skeleton.py:2026` so a response-only allowance is subtracted from the day length, rather than assigned to the items. For this unit the rendered line should say “Day 32: 25 minutes for the check and collection, then 5 minutes for response.”
- In the same renderer at line 1833, replace the empty-table fallback with “No entry for this unit in the frame's Models carried table.” This preserves the distinction between that table and the unit-specific card named in `frame.md:248`.

For the layers below: none.

Checked:

- The section 6.1 span, both school-day numberings, day kinds, goals, skills, codes and assessment placement. All four published day-list rows were compared in full to the CSV.
- All four grade 1 rows, their four kindergarten prerequisites and their three grade 2 handoffs, retrieval only, and the grade 1 course-level checks on days 39 and 55 with follow-up on day 40.
- NHES.S1.2.1, NHES.S1.2.3 and NHES.S7.2.2, HECAT.PHW.HBO1 through HBO5, and the pre-K to 2 PHW expectations. School hearing and vision screenings are absent from the knowledge list, so day 31 uses the scope's conditional slot for protection practice. [CDC HECAT 2021, module PHW](https://www.cdc.gov/healthy-youth/hecat/pdfs/full-hecat-2021.pdf#page=270)
- The unit's facts, skill steps, card withdrawal, private and accessible strengths task, voluntary unscored chart, observed daily routines, optional cough evidence and truthful anonymous class norm. The day 29 note, teacher-only paint and cleanup, and picture-only sunscreen are in place. This ordinary unit relies on no removable unit.
- For 30 children the day 32 plan budgets 3 + 4 + 6 + 5 + 4 + 3 = 25 minutes before the five-minute response. The teacher marks in-class observations in the regular snack routine and allows a separate 60 minutes after class for the sheets. The estimates are untested.
- Initial unit checker output named s06.md at rendered lines 25 to 28 and 31 for writer prompts, line 32 for 19 more, line 112 for the missing Spanish note, and a separate exit-kind failure for the missing goal map. The final check printed `PASS docs/courses/health-grades-k-to-2/s06.md` and no unit 6 section-file line.

Not checked: section plans, days, items.

The read found 8 FIRM. Fixed in the unit plan and re-checked:

1. Fields 2, 8 and 10 now give the skill steps, model, feedback, withdrawal, health sources, class norm rule, teaching supplies and paint cleanup.
2. Fields 3 and 4 now supply the handoffs, later checks, three retrieval prompts and responses to misses.
3. Field 5 now supplies each check item and scoring examples, the carried daily performance record, access options and the three teaching-day exits.
4. Fields 6 and 7 now link the error letters to repairs, give a workable day 32 schedule and identify the day 40 follow-up.
5. Field 9 now has a usable day 29 home task in both languages. The SOFT title correction was also made in the header.

unitplan.py check: 0 failures on s06.md. Result after fixes: FAIL.
<!-- read-hashes {"unit:health-grades-k-to-2:6": {"docs/courses/health-grades-k-to-2/s06.md": "b436285afb0306bc"}} -->
