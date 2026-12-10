STATUS: FAIL
Line: unit library-and-research-skills-grade-3 4

I read the Research teams plan in full, including its rendered facts, against the grade 3 frame, scope and sequence, eight day rows, library progression and named standards. All eight day-list rows match the CSV word for word. The team observation, revised product and written check measure different work. Three hard faults could be repaired in the unit file. Two remain in the generated facts that accompany it.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s04.md:42 (rendered field 5) | FIRM | Assessment time | The generated time note directs the teacher to fit both observation items into eight minutes. Seven teams at three minutes each need 21. The day 23 CSV reserves eight minutes for setup and the exit. | Correct the facts renderer to show 21 minutes for observing teams and eight for setup and exit. The source row and the unit's own schedule already say this. |
| s04.md:19 (rendered field 2) | FIRM | Standard ownership | The generated entry says ~AASL.VI.B.2 begins here and is owned later. Library progression row g2-credit-line owns and assesses it in grade 2. Grade 3 adds year and kind to the source list. | Have the renderer distinguish an earlier owner from a later owner. Label VI.B.2 as grade 2 review here and keep the later-owner label for I.D.4. |
| s04.md:29 | FIRM | Retrieval and reteaching | Field 4 omitted the search-plan and note-box retrievals named on day 22. Its quick retries also left out the frame's ten-minute earlier-grade reteach when many children miss. | Add the two inquiry prompts and their repairs. Place the team-turn reteach inside day 22 inquiry and the credit or poster reteach at the start of day 24, using the earlier show-me cases. |
| s04.md:50 and s04.md:66 | FIRM | Short-session pacing | Both check schedules used 29 working minutes. The scope's 30-minute route provides 26. On day 28 even the sitting and marking alone took 22 + 5 = 27. | On day 23 use 2 + 21 + 3 for setup, observation and exit. On day 28 handle papers at arrival and dismissal and use 22 + 4 for the sitting and marking. |
| s04.md:83 | FIRM | Error key | The day 23 exit assigns B when a child attributes Min's work to Sol. B described only a vague statement that a teammate helped, so the register did not cover the keyed response. | Define B as failing to match the named teammate with that teammate's specific contribution. Both wrong answers now lead to the same repair. |
| s04.md:35 | SOFT | Retrieval cue | The kite poster gives a count in words. The retry pointed to a tally the child could not see. | Point to “twice in four tries” on the poster. The waiting pair can use that cue while the teacher observes another team. |

Counts: 5 FIRM, 1 SOFT.

For the layer above: none. The frame, scope, day rows and progression supply the correct timing and ownership. The two open fixes belong to the shared facts renderer.

For the layers below: none.

Checked:

- The unit and section span, day kinds, goals, skills, codes, five owned standards, two carried standards, grade 2 and grade 4 handoffs, and the seven own-words phrases. Day 29 carries a class count. Day 30 reserves 12 minutes for unit 4, 12 for the year-end check and five for reflection.
- The ELA host, closed pond inquiry, source search and comparison, notes and credits, card withdrawal, gallery share and self-check. The six invented source records identify the makers and their evidence. The plan specifies paper access, privacy, the close-and-tell rule, disclosure handling, private copying repairs, screened gallery notes and the bilingual family note. The grade 3 course has no DEFAULTS.md.
- The goal-map exits, item owners, keys, look-fors and sample answers. Each child reports a finding and identifies a teammate's contribution after practice. The product receives written feedback and revision before scoring. Day 28 uses three new covers and a new display. Its 8 + 2 + 12 minutes fit the sitting.
- One adult can observe five teams of four and two of five in 21 minutes. Day 26 uses 5 + 6 + 12 + 6 = 29 working minutes. Screening 60 slips at 15 seconds each takes 15 minutes after class.
- **Late leans.** The school-year pack flagged units 1 and 3 only. It listed no late lean for unit 4.
- The course checker printed `PASS docs/courses/library-and-research-skills-grade-3/s04.md` before and after edits. It printed no line naming a unit 4 section file.

Not checked: section plans, days, items.

The read found 5 FIRM. Fixed in the unit plan and re-checked:

1. Field 4 now covers the same-year retrievals and the grade 2 reteach, including how to group children and where the ten minutes fit. The kite-poster cue was corrected on the same retrieval row.
2. Field 5 now fits both checks into the shorter session while keeping all seven team observations and the full written sitting.
3. Field 6 now maps a vague contribution and a swapped speaker to the same attribution repair.

unitplan.py check: 0 failures on s04.md. Result after fixes: FAIL. The two generated statements in fields 2 and 5 still contradict the source data.

<!-- read-hashes {"unit:library-and-research-skills-grade-3:4": {"docs/courses/library-and-research-skills-grade-3/s04.md": "f1a93fc056da40f4"}} -->
