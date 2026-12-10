STATUS: PASS
Line: unit computer-science-grade-4 1

Read docs/courses/computer-science-grade-4/s01.md in full with its plan_facts view, against the frame (unit 1 row, seams, models carried, course-level checks, safety, sensitivity, cross-subject), the scope and sequence (unit 1 section, mid-year and year-end checks, shorter path), days.csv days 1 to 6 (and days 8 to 11, 24 and 29 for "comes back"), the four progression rows and their grade 3 and grade 5 ends, APPROACH, UNIT-PLAN, the lens and the four CSTA statements. Verdict as found: no FIRM. Day span, section, kinds, codes, retrievals, assessed day, respond day, seams, safety and sensitivity lines all match the layers above; the four end-of-unit items each test their code on a new case with look-fors and two samples; every timing adds up (day 1: 4+3+7+17+5+4 = 40; day 5: 4+30+2+4 = 40, items 10+7+6+7 = 30; 30-minute: 2+26+2 = 30, items 8+6+5+7 = 26; day 6: 4+12+5+15+4 = 40; four devices x four rounds = 16 pair slots for 15 pairs).

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s01.md:94 | SOFT | field 8 | "Tools: None" while the frame's unit 1 row names device stations as day 1's tool; no day, job or verdict line for them (house convention elsewhere reads "None" as no Curio Class tool) | Add: "Day 1 device stations: school devices with their own settings, practice with feedback on staged faults (light); no Curio Class tool is needed." |
| s01.md:83 | SOFT | time | Day 6 gives 15 minutes of retries; a child who missed all four parts needed 30 on day 5 | Say retry forms are short (one fault, three cards, one need, one trace) on the teacher page |
| s01.md:53 | SOFT | carried model | Frame's models table uses the network-diagram again at the end-of-unit assessment; item 2 gives the room in words only | Add a pictured room diagram beside item 2 |
| s01.md:66 | SOFT | evidence form | Frame Evidence: impact sessions end in a short claim on the chart; day 4 exit is a drawn life trace | Add one written claim line on the chart to the day 4 exit |
| s01.md:41 | SOFT | time | Day 1 retrieval packs a four-item sort, two input-process-output strips and a fault point into 3 minutes (as days.csv sets) | Keep strips prefilled so students only mark |
| s01.md:81 | SOFT | field 7 | Marking text departs from UNIT-PLAN's default wording; justified since every item is teacher-judged | none needed beyond saying so |

Counts: 0 FIRM, 6 SOFT.

For the layer above: none for the frame, scope or days.csv. Generator note (scripts/unit_skeleton.py / plan_facts.py): the field 5 facts line "The note budgets its own minutes (30-minute, four minutes)" misreads day 5's note (the 30-minute period and the four-minute device close are not the sitting's budget); the parser should not lift those numbers as the item budget.
For the layers below: none (no section plan files exist yet).

Checked:
- Header, day span, section, kinds against days.csv and scope calendar.
- Field 2 parts by verb, limits, practices (CT9, CT6, ESR2, ESR1), carried models, unplugged days counted.
- Field 3 builds on, leads to, comes back (days 8, 9, 10, 11, 13, 19, 24, 29 confirmed in days.csv).
- Field 4 retrieval rows and days match the retrieves column; no readiness check, as the frame sets.
- Items 1 to 4: one ask each, new cases (no reuse of day examples or tickets), keys traced, look-fors and two samples, error letters filed under matching register text.
- Minutes for days 1, 5, 6 and the 30-minute sitting; marking time.
- Safety (devices, cords, cases, yarn) and sensitivity (paper accounts, health steps on day 3, no home-device questions, no family blame).
- Sources: CSTA, archived base pages, EPA page; no web fetch needed for unit 1.
- unitplan.py check: PASS on s01.md.

Not checked: section plans, days, items.

The read found 0 FIRM. Fixed in the unit plan and re-checked: none
unitplan.py check: 0 failures on s01.md. Result after fixes: PASS.

<!-- read-hashes {"unit:computer-science-grade-4:1": {"docs/courses/computer-science-grade-4/s01.md": "d45bd6962bfbc726"}} -->
