STATUS: PASS
Line: ss library-and-research-skills-kindergarten (trusted final read)

I read the scope and sequence in full and every row of days.csv in the scope columns, cold. I judged them against the frame, the course's rows in frames.csv and course-list.csv, the seven grade K rows in data/progressions/library.csv (library-excluded.csv excludes nothing at K), the library lens, AGENTS.md read rules, and the AASL ids named. The scope agrees with the frame on units, spans, day kinds, checks, respond days, forms, timings and hosts. The read found 2 FIRM: one false claim about where the begun ids sit, and the frame's seed safety control was not carried into days.csv or the scope. Both are fixed in the scope's home. The read passes.

| file:line (or days.csv day N) | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| scope-and-sequence.md:153-155 (Codes sampled) | FIRM | scope contradicts days.csv | It says I.B.3, I.C.1, III.D.1, II.A.1 and VI.B.2 "sit only in the end-of-unit assessments and the reused class counts". Day 5 lists only AASL.V.C.1, and no assessment day lists I.B.3 or I.C.1. | Reworded: no course-level check samples these ids. III.D.1, II.A.1 and VI.B.2 sit in day 25 and its class count. I.B.3 sits on days 3, 4, 10, 17 and 23, and I.C.1 on days 6 and 24. |
| days.csv day 1 note; scope Unit 1 | FIRM | safety control not carried | The frame's Safety read (a large seed such as a soaked bean, never a nut or peanut; children look and do not handle or taste; the teacher puts them away) is missing on day 1, the hook on seeds, and in the scope. | Added a "Seeds: ..." sentence to the day 1 note and a Safety bullet to the scope's Unit 1. |
| days.csv days 8, 16, 21, 22 retrieves | SOFT | retrieval differs from frame line | The frame names one opening retrieval for each unit. Some days retrieve other earlier rows. Every retrieval is still of a row taught earlier. | none (accepted) |
| days.csv day 30 retrieves | SOFT | precision | k-who-made-book is retrieved on the reflect day, but the day's goal does not mention it. | none (accepted; for the day layer) |

Counts: 2 FIRM, 2 SOFT.

For the layer above: none
For the layers below: day 30's k-who-made-book retrieval should be visible in the day plan, or dropped there.

Checked:
- Units and days: 4 units of 6, 6, 5 and 7 days (24). The mid-year check is day 13 with respond day 14. The year-end check is days 27 and 28 with respond days 29 and 30. That makes 30 days, 1 session a week of 25 minutes for 30 weeks, matching frames.csv. Days run 1..30 with no gaps, and stretch and unit values are correct.
- school_day = 5n, so week n = (5n-1)//5+1. Units fall in weeks 1-6, 7-12, 15-19 and 20-26, the checks in weeks 13 and 27-28, and the respond days in weeks 14, 29 and 30. None of these falls in a K core check week (14-17, 29-32), so CALENDAR.md rule 1 is not needed for them.
- Each unit's day kinds follow the frame's Days list in order. The skill card is withdrawn on the first inquiry day. Day 7 has no retrieval.
- Assessment timings: day 5 is 30 x 30 s, about 15 min. Day 11 is 6 x 2.5 + 2, about 17. Day 18 is 2 + 30 x 15 s, about 10. Day 25 is 10 x 1.5 + 2, about 17. Day 13 is about 15. Day 27 is 2 + 30 x 25 s, about 15. Day 28 is 6 x 2.5, about 15. All fit the 19 working minutes. No form repeats within two weeks (circle round in weeks 5 and 13, station in weeks 11 and 28, whisper walk in weeks 18 and 27).
- Rows: all 7 K rows are placed, taught before they are assessed, and handed on as the frame states. No rows have assumes. AASL.V.C.1 is the only unmarked code: taught on days 1-4, assessed on day 5, sampled on days 13 and 27. The nine carried ids all carry `~`, all exist in aasl-2018.txt, and match the row standards.
- Hosts and weeks match calendar.csv: science K unit 1 weeks 1-5, unit 2 weeks 5-9, unit 4 weeks 15-20; ELA K unit 2 weeks 7-16, unit 3 weeks 16-24; ssk-talk-together on school days 14 (week 3) and 115 (week 23).
- Controls: no device, only pretend stop cards, a mild described picture on day 11, the visiting staff member rule on day 4, borrowing only from the class corner, plant eaters only, honest use without shaming, and seeds (now carried).
- sequence.py check: 0 failures. frame.py check: 0 failures for this course.

Not checked: unit plans, section plans, days, items.

The read found 2 FIRM. Fixed in the scope and re-checked:
1. scope-and-sequence.md, Codes sampled paragraph: the begun-ids sentence now says where each id actually sits.
2. days.csv day 1 note: the seed safety sentence is added (the edit was a direct substring replace; csv parses with 11 fields in every row, and no other row changed). scope-and-sequence.md Unit 1: a Safety bullet is added.
SOFT fixes applied: none. Other SOFTs accepted. sequence.py check: 0 failures; gate: 0 new failing lines. Result after fixes: PASS.

<!-- read-hashes {"ss:library-and-research-skills-kindergarten": {"docs/courses/library-and-research-skills-kindergarten/scope-and-sequence.md": "a3f80e651df5d373", "data/plans/library-and-research-skills-kindergarten/days.csv": "dd639bf555568116"}} -->
