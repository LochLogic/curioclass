STATUS: PASS
RIPPLE: yes (units 2, 4, 5, 6 and 7, whose days.csv rows changed: day 33 goal, days 74, 78 and 88, days 104, 119 and 120, days 134 and 135, days 148, 158 and 159; the shorter path now folds 10, 32, 97 and 148 in place of 22, 46, 66 and 134. Their generated day tables already show the new rows; unitplan.py check passes for every grade 3 plan)

Small-change read of scope-and-sequence.md and days.csv; parent diff none. The owner's answers are applied as decided: day 88's goal and its item map say "where the nation is today", and the unit 4 line follows; day 159 keeps "two questions about a person", and the unit 7 line now says one is on the test and one comes from the revised notes; days 135 and 159 list D1.1.3-5 and D2.His.1.3-5, with items s06-R1, s06-R4, s06-R4b and s07-R1, s07-R3, s07-R3b, s07-R4c in place. Sixteen days carry "compressible (shorter block)" in days.csv, the same sixteen the scope names and the frame's count. The ten folds are each into a different neighbor, none is a readiness, assessment or respond day, and each folded day's own work is marked practice (days 10 and 148 say so; their items are scored only from later revisions). 160 minus 10 gives the 150. Day 120's map now names a short prompt for each first-half part (s05-S1 to S8, all in items.csv); day 33's goal adds a school rule, a raise, mapped to none. Day 74's and 78's new exits (Snow Records, Choctaw Card) match items.csv and s04.md. Day 104 and 134 minutes still total 40. No hard fault.

| file:line | FIRM or SOFT | what | fix |
|---|---|---|---|
| data/plans/social-studies-grade-3/days.csv:136, 160 | SOFT | Line 12 of the scope says a code judged from a product says so in the note. Days 135 and 159 now list D1.1 and D2.His.1, which no goal part asks; the notes cover them only in general ("earlier-day parts use only day 134 revisions"; "score only revised earlier records"), not by name as day 23 does. | Next edit of these rows: name them, e.g. "D1.1 and D2.His.1 judged from the revised day 141 record and day 148 strip". |
| docs/courses/social-studies-grade-3/scope-and-sequence.md:82, 93 | SOFT | The unit 6 and unit 7 assessment lines do not name the importance record and timeline now scored on days 135 and 159. | Add a few words on each when next edited. |
| docs/courses/social-studies-grade-3/scope-and-sequence.md:93 | SOFT | "one judged from the revised day 150 notes": s07-R4c and s07.md:59 score the day 149 person question (P149c), kept with the day 150 notes and revised on day 158. Same record, looser words. | "one from the day 149 question kept with the revised day 150 notes". |

Counts: 0 FIRM, 3 SOFT. No file changed.

For the lower layers:
- Unit 2: day 33 now traces a school rule as well as a town law (taught, not checked); section 2.3 should teach both.
- Unit 7: on the shorter path day 148 folds into 147, so the timeline strip scored by s07-R3 and R3b (as revised on day 158) is made on day 147; s07.md does not say so.

<!-- read-kind delta -->

<!-- read-hashes {"ss:social-studies-grade-3": {"docs/courses/social-studies-grade-3/scope-and-sequence.md": "fc00eb0b299f2fc0", "data/plans/social-studies-grade-3/days.csv": "ea655963fbc97ff1"}} -->
