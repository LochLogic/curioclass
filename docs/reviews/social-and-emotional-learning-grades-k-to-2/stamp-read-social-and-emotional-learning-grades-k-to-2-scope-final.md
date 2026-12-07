STATUS: PASS
Line: ss social-and-emotional-learning-grades-k-to-2 (trusted final read)

Read in full: docs/courses/social-and-emotional-learning-grades-k-to-2/scope-and-sequence.md and the scope columns of all 192 rows of data/plans/social-and-emotional-learning-grades-k-to-2/days.csv. They were judged against the frame (frame.md, plus the course's rows in frames.csv and course-list.csv), the 120 K, grade 1 and grade 2 rows of data/progressions/sel.csv, and the CASEL 5 and AASL code lists. Both the scope and days.csv match the frame on all of these: the 18 units in order, the per-unit day spans and week spans, the six course-level checks and their respond days, the twelfth sessions (days 16, 44, 55), unit 18 group 2's Understanding-Application-Application, the evidence rules, the leave-out bridges, the safety controls and the disclosure controls. Every owned row is taught before it is assessed and is assessed at an end-of-unit Check. The read found two FIRM faults. The first is a wrong cross-subject fact in day 60: it names the wrong PE unit and weeks. The second is a scope claim about where disclosure notes sit, which days.csv contradicts. Both are fixed, and the read is green.

| file:line (or days.csv day N) | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| days.csv day 60 (note) | FIRM | fact / contradicts frame | The note says "PE K unit 6 (weeks 24 to 27)" picked one thing to work on. The frame's PE table and unit 6 Why both say PE K unit 5, weeks 19 to 24, and PE's own days.csv confirms this (k-class-chances, school days 92 to 118). | "PE K unit 6 (weeks 24 to 27)" -> "PE K unit 5 (weeks 19 to 24)" |
| scope-and-sequence.md:15 | FIRM | scope vs days.csv contradiction | The scope says each unit's disclosure route sits "on the unit's first Understanding day at least". In days.csv, units 2, 5, 10, 14 and 16 carry it on a later Understanding day instead: 12, 42, 100, 140 and 164. Every unit does have it, so this is a placement claim only. | The scope now says the route sits on the first Understanding day or, in units 2, 5, 10, 14 and 16, on the Understanding day where the sensitive topic starts (days 12, 42, 100, 140, 164). |
| scope-and-sequence.md:61 / day 103 | SOFT | precision | The scope says the page has "one prompt for each of the eight sub-skills". Day 103's page has seven prompts, and RS9 is covered by the watched stand-with rehearsal. | Accepted. |
| scope-and-sequence.md:79 / day 143 | SOFT | wording | The quiet-signal trial is called "the carry-out cue", but the unit's frame cue is "one more try" (day 147). The scope names both. | Accepted. |
| scope-and-sequence.md:8 | SOFT | precision | "a `~` code where a grade 1 row is sampled (day 148)": day 149, the respond day, carries it too. | Accepted. |

Counts: 2 FIRM, 3 SOFT.

For the layer above: none
For the layers below: none

Checked:
- Totals: frames.csv gives 18 units, 192 days, 20 minutes, 2 sessions a week and 96 weeks, which matches the scope and days.csv. That is 64 days a year, 60 in units plus 4 for checks. frame.py notes K 60 / 1 60 / 2 60.
- Unit spans against the frame's sessions and weeks, all 18 units: K 1-8, 9-20, 23-30, 31-38, 39-50, 53-64; grade 1 65-72, 73-80, 83-93, 94-104, 105-115, 118-128; grade 2 129-136, 137-147, 150-160, 161-168, 169-179, 182-192.
- Course-level checks: days 21/22 (week 11), 51/52 (26), 81/82 (9), 116/117 (26, 27), 148/149 (10, 11), 180/181 (26, 27). The sampled rows and codes on each check day match the frame's "What it checks" column. The collect-once calm-down records fall within ten school days of the check (45/48 to 53, 195/198 to 203, 363/365 to 370).
- days.csv: days 1..192 with no gaps. school_day = ceil(5n/2) on every row. Kinds and units are valid, `unit` reads <unit>.<group>, and each unit has one `observe` on its last Application day and one `end` on its Check day.
- Ladder: all 120 owned rows are placed, each has an Understanding day before any assessed day (the only exception is day 1's readiness observation), and each is in an `end` set. Every `assumes` order holds. In every row, `codes` equals the union of its skills' standard cells: `~` for K and grade 1, plain for grade 2, and the three AASL ids only on g2-sm-stay-on-task, g2-sa-skills-grow and g2-rel-teamwork. All 40 CASEL codes are in casel-5.txt and the 3 AASL ids are in aasl-2018.txt.
- Owned codes not sampled at course level: 8 + 35 = 43 = 40 CASEL + 3 AASL. This matches the scope's list.
- Short path: grades 1 and 2 run 4+5+5+5+5+6+2 = 32, with checks in sessions 10 and 26. K runs 4+6+4+4+6+6+2 = 32, with checks in sessions 11 and 26. All are clear of health's weeks (K 12/27, grades 1-2 11/27). The fold-ins (12 Fluency days with no assess) total 240 minutes, which leaves 180 sessions.
- Leave-out bridge days 23, 31, 39, 65, 73, 76, 83, 111, 118, 140, 153, 161 and 182 all carry the bridge note. The shared-card days 42, 60, 73, 83, 86, 89, 121, 140, 161 and 175 match the frame's health and PE tables. The safety-note days 2, 40, 47, 67, 102, 126, 186 and 187 hold the frame's controls: cleared floor, child-safe scissors, a school walk inside the grounds with adults at front and back, gloves on checked ground with no glass, sharps, medical items or chemicals.
- Sensitivity: the teacher voices every pressure or unkind part. Feelings are always a character's. SA6 rests on a neutral trait only. Private pages are never recorded. Every unit carries the disclosure route. Families of every kind appear. Ampe and acchi muite hoi are each shown as one game children play in one place, and the facts given for them (a clapping and jumping game in Ghana; a pointing game played after jan-ken in Japan) are correct.
- ELA, social studies and math leans were checked against the frame's tables. The social studies ssk-traditions lean is taught before the SEL day (SS school day 112, SEL day 46 at school day 115).
- Commands: sequence.py check gave 0 failures before and after the fixes. frame.py check gave 0 failures for this course. gate gave 0 new failing lines.

Not checked: unit plans, section plans, days, items.

The read found 2 FIRM. Fixed in the scope and re-checked:
1. days.csv day 60 note: "PE K unit 6 (weeks 24 to 27)" -> "PE K unit 5 (weeks 19 to 24)". Only that one field changed; the file still parses as 192 rows.
2. scope-and-sequence.md line 15: the disclosure placement claim now names the actual Understanding days for units 2, 5, 10, 14 and 16.
SOFT fixes applied: none. Other SOFTs accepted. sequence.py check: 0 failures; gate: 0 new failing lines. Result after fixes: PASS.

Final message to the lead: STATUS: PASS. 2 FIRM (both fixed), 3 SOFT (accepted). Files changed: data/plans/social-and-emotional-learning-grades-k-to-2/days.csv (day 60 note: PE K unit 5, weeks 19 to 24) and docs/courses/social-and-emotional-learning-grades-k-to-2/scope-and-sequence.md (line 15: where the disclosure route sits in units 2, 5, 10, 14 and 16). sequence.py check: 0 failures; frame.py check: 0 for this course; gate: 0 new failing lines.

<!-- read-hashes {"ss:social-and-emotional-learning-grades-k-to-2": {"docs/courses/social-and-emotional-learning-grades-k-to-2/scope-and-sequence.md": "9b817ba87cbb5aa1", "data/plans/social-and-emotional-learning-grades-k-to-2/days.csv": "c7b273c1cf73b1a4"}} -->
