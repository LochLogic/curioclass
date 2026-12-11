STATUS: PASS
Line: unit social-and-emotional-learning-grades-6-to-8 10

Read cold: s10.md in full with its plan_facts view, against the frame's unit 10 row and the lines naming it (leave-out bridges, models carried, cross-subject rows, the grade 7 year-end check), the scope's unit 10 section and course-level checks, days.csv rows 96 to 106, the seven g7 rows in sel.csv with their g6 assumes and g8 hands_on, and the SEL STANDARD, APPROACH, lens, UNIT-PLAN fields and casel-5.txt codes. The day list matches days.csv word for word (checked by script on school day, kind, goal, codes and note). The sections, kinds, codes, retrieval rows, evidence days (SM1 on day 101, SA7 private and SA8 on day 104, the rest on the day 105 Check), card steps, owner units, health and PE links, family activity, cost and safety controls all agree with the layers above. Each sub-skill is modeled, rehearsed in pairs on invented cards and done alone after the card is withdrawn (days 98, 101, 104). The time arithmetic holds. Verdict as found: PASS, no FIRM.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s10.md:42 | SOFT | key | Day 99 retrieval key: part (a) chooses "a pause" as the tool and part (b) chooses "count in place". The key disagrees with itself on the tool. | In (a) write "choose counting in place" so both parts name one tool. |
| s10.md:56 | SOFT | wording | "a model wobbles" can be read as a person or a built model. The item 4 sample then says "the builder". | Write "a cardboard model wobbles". |
| s10.md:70 | SOFT | time | Once a week, 15 pairs × (2 × 35 s + 20 s) = 22½ minutes after a 5-minute opening leaves 2½ minutes to close. In 35 seconds a coach has to lead five steps, a tool choice, a signal and the restart. It fits, but only just. | Allow 30-second turns or a 3-minute opening. |
| s10.md:70 | SOFT | time | On the once-a-week shared Check, 12 minutes covers six items in nine parts, two of them chains. That is about 80 seconds a part. | Allow arrows-only chains (already allowed) and say so on the page. |
| s10.md:99 | SOFT | item | Day 102 slip: "How might the teacher see Kai's choice?" does not say which choice Kai makes. | "If Kai tells the teacher the truth, how might the teacher see it?" |
| s10.md:66 | SOFT | sample | The item 4 Meets sample does not show the "go on" step. The steadying line only implies it. | Add "Ready to go on?" before "Then let's steady the base." |

Counts: 0 FIRM, 6 SOFT.

For the layer above: none
For the layers below: none (no u10 section plans exist yet). The section plans should carry the step card words exactly as frame "Models carried" gives them.

Checked:
- Header days, school days (sessions 32 to 42 of year 2: ceil(2.5·s) = 80 to 105), weeks and kinds by count.
- Day list against days.csv, by script: no drift.
- Retrieval rows per day against days.csv's retrieves column. Leave-out bridge on day 96 as the frame and days.csv set it.
- Check items against day 105 codes (SA3, SA5, SA4, SM2): one ask per part, new cases, look-fors and two samples for each.
- Evidence placement against the scope and the day 101, 104 and 105 notes. Watched coaching 8 + 2 + 5 = 15 pairs.
- Time: day 105 3 + 23 + 4 = 30. Day 106 5 + 16 + 6 + 3 = 30. Day 101 16 watched minutes inside 20. Once a week 5 + 12 + 8 + 5 = 30, as the scope sets it.
- Card steps (calm-down five, stop-think-choose five, goal steps four) against frame "Models carried".
- Safety and sensitivity: invented cases only, no clinical words, disclosure steps, health owns stress and mental health, no family asked about.
- APPROACH fields: cue, family note in English and Spanish, leave-out row ids, fidelity checklist, sources with no claim of effect and a pointer to the logic model.
- unitplan.py check: PASS on s10.md.

Not checked: section plans, days, items.

The read found 0 FIRM. Fixed in the unit plan and re-checked: none
unitplan.py check: 0 failures on s10.md. Result after fixes: PASS.

<!-- read-hashes {"unit:social-and-emotional-learning-grades-6-to-8:10": {"docs/courses/social-and-emotional-learning-grades-6-to-8/s10.md": "e1e62a6851f6b3e4"}} -->
