STATUS: PASS
Line: ss english-language-development-grades-3-to-5 (trusted final read)

Read cold: scope-and-sequence.md in full and all 480 rows of days.csv (scope columns only). I judged them against the frame, its frames.csv and course-list rows, the 38 grade 3 to 5 rows of eld.csv, the ELD lens, STANDARD, APPROACH, the edges file and wida-2020.txt. The count of units, their order and names, every unit's day span and kind counts, the six course-level checks (days, weeks, respond days), the retrieval tables and the help-withdrawn days all agree with the frame and with each other. All 42 owned ids exist, and each is taught before it is assessed. The read found 11 FIRM faults, all inside the scope's home: content or forms used before they were met, days that used a host before the host opens (against the frame's "If later" lines), two owned SI 4-12 ids left off their end-of-unit assessments although the scope says they are on them, one wrong owner fact, a cloze-withdrawal claim the frame contradicts, and two withdrawals the scope names that days.csv did not carry. All 11 are fixed and re-checked.

| file:line (or days.csv day N) | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| days.csv day 8 | FIRM | ladder | Fluency builds sentences on the paired book-carriers article, which is first met on day 9 (scope arc: "Day 9 meets the second part") | goal now "on the packhorse librarian article" |
| days.csv day 143 | FIRM | ladder | Fluency on the school event, which is first met on day 144 | goal now "on the well story's problem, events and solution" |
| days.csv day 168 | FIRM | ladder / host order | Fluency on fractions on grade 4 day 8, before math's fractions unit opens (host day 9) and before day 169 meets them; contradicts the "Days 1 to 8 come before math's fractions unit" line | goal now "on the factor puzzle claims from math unit 1" |
| days.csv day 328 | FIRM | ladder | Fluency practices the "Looking back" ending, which is first taught on day 329; the scope says a form is taught before Fluency practices it | goal now "on the novel's key moment, slowed down or passed over" (the pacing form taught on day 327) |
| days.csv day 24 | FIRM | host order | The SI Narrate talk move is "practiced on what one level of government does" on grade 3 day 24, before the host's government pages (host day 25); contradicts the scope's and frame's "If later" line | "practiced on the unit 1 land-change record" |
| days.csv day 198; scope-and-sequence.md:249 | FIRM | host order / scope vs days.csv | Grade 4 days 36 to 38 must come before ELA's book opens (host day 39). The scope arc said day 197 takes apart the armor and camouflage book (days.csv maps ELA unit 1's writing), and day 198 practiced on an animal defense | scope arc day 197 now maps "a section of ELA unit 1's informative writing ... before the book opens"; day 198 "practiced on a section of ELA unit 1's informative writing" |
| scope-and-sequence.md:452 | FIRM | scope vs days.csv / host order | The arc said day 410 takes a worked decimal solution apart. days.csv and the scope's own "If later" line put grade 5 day 90 on math unit 4's fraction problems | "takes a worked fraction problem from math unit 4 apart" |
| days.csv days 175, 176; scope-and-sequence.md:223 | FIRM | owned id not assessed / scope vs days.csv | WIDA.ELD-SI.4-12.Argue (owned, unit 9) was missing from its end-of-unit assessment. Scope line 9 says every owned id is on one, and the unit 9 candidate says SI Argue meets "in the end-of-unit talk task" | added g4-si-argue and the code to both days; the talk task now answers "a different view with 'I see it differently because ___'" (days.csv and scope) |
| days.csv days 250, 251; scope-and-sequence.md:283 | FIRM | owned id not assessed / scope vs days.csv | WIDA.ELD-SI.4-12.Explain (owned, unit 13) was missing from its end-of-unit assessment. The unit 13 candidate says the guidance is "used again in the end-of-unit talk" | added g4-si-explain and the code to both days; the talk task now says "explain it to the teacher, and why the group changed its plan" (days.csv and scope) |
| days.csv day 346; scope-and-sequence.md:406 | FIRM | wrong fact | SI Explain is called "(review; owned in unit 22)"; SI 4-12 Explain is owned in grade 4, unit 13 (frame unit 19) | "(review; carried, owned in grade 4)" |
| days.csv day 161; scope-and-sequence.md:13 | FIRM | contradicts frame and rows | "Grade 4 removes the grade 3 clozes for entry points 3 and 4". The frame says grade 4 gives 3 and 4 its own new frames in place of grade 3's, and no grade 4 row names a grade 3 cloze withdrawn | day 161: "Grade 4 gives entry points 3 and 4 its own new frames in place of grade 3's."; line 13 now states each year's own rule |
| days.csv days 114, 443 | FIRM | scope vs days.csv (help withdrawn) | The scope's candidate lines say day 114 removes the grade 2 drawing frame and day 443 the grade 4 cloze for 3 and 4; days.csv carried neither | added a note sentence to each day naming the withdrawal (g3-ma-argue, g5-ma-argue rows) |
| days.csv days 81, 100, 118, 124, 257, 261, 274, 291, 310, 390, 396, 447, 464, 470, 476 | SOFT | consistency | Review days list the SI code but leave the SI row out of `skills`, while unit 2 lists it and the scope's "Rows:" names it | none (sequence.py is clean; left for a tidy pass) |
| days.csv days 423, 424 | SOFT | consistency | The carried row g5-si-explain is not on unit 22's end-of-unit days (it is checked on days 458 and 459) | none |
| scope-and-sequence.md:137 | SOFT | wording | "(last used the year before, so retrieval)" also covers g3-sc-explain, which was last used earlier this year (unit 4); the table is right | none |
| scope-and-sequence.md:3, 564 | SOFT | stale | The C11 banner says no read has run; For the lead item 2 says sequence.py prints "None" notes, and it now prints none | none (lead's call) |

Counts: 11 FIRM, 4 SOFT.

For the layer above: none. (The frame's For the lead item 1, the C11 gate, is still open, and the scope's banner and item 1 repeat it.)
For the layers below: Unit plans should carry the SI 4-12 Argue and Explain prompts in the unit 9 and unit 13 end-of-unit talk tasks. The unit 11 plan should keep days 196 to 198 on ELA unit 1's writing. The unit 9 plan should keep days 161 to 168 on the factor puzzle. Day 470's look-for ("the key moment was") does not fit its task (answering another reading).

Checked:
- 480 days numbered 1 to 480 with no gaps; school_day equals day; kinds valid. Every unit's span and its Understanding, Fluency, Application, Check and Respond counts match the scope's unit header lines and the frame's Days column; year totals are 154 unit days plus 6 check days.
- Course-level checks: band 93/94/95, 133/134/135, 232/233/234, 303/304/305, 406/407/408, 458/459/460 match the frame's days within each year. Weeks by (d-1)//5+1 are 19, 27, 15, 29, 18, 28. Every year-map and header week range was recomputed.
- Ids: all 42 owned ids, and every code in days.csv, are in wida-2020.txt. Each of the 38 rows is placed and taught before its end-of-unit or course check. The scope's table of unsampled ids reconciles: grade 3 has 20 owned (16 sampled, 4 listed); grade 5 has 18 (12 sampled, 6 listed); grade 4's four SI ids are all sampled.
- The retrieval tables match the `retrieves` column exactly (both directions). Each assumes order holds, including g4-la-argue on g3-si-argue and g3-la-inform.
- Help-withdrawn days: the first Application per row, the self-check day and the first check day match the scope for all 25 units.
- Host windows: science at four days a week (120 course days over 150 school days) gives host ends on school days 73 and 98 and the science weeks quoted. The scope's host course days match the frame's host column (unit 25's "141 to 146" covers SS days 141 to 144 plus the MA return).
- Facts: the packhorse librarians (1930s), the Erie Canal memorial of 1816 and Haudenosaunee lands, Jackie Robinson's 1949 testimony, El Yunque in Puerto Rico and the coquí, the Boston engraving.
- Safety and sensitivity: no status, immigration or home-language-ranking prompt; own-story controls on days 136, 147, 214, 223, 321 and 332; a sensitivity line on each unit's first day; paper path and no student device; the newcomer strand outside the 160 days.
- The shorter path's 30 fold-in days are all Fluency days, none in units 5, 9, 16, 17 or 24.

Not checked: unit plans, section plans, days, items.

The read found 11 FIRM. Fixed in the scope and re-checked:
1. days.csv day 8 goal: the packhorse librarian article.
2. days.csv day 143 goal: the well story's problem, events and solution.
3. days.csv day 168 goal: the factor puzzle claims from math unit 1.
4. days.csv day 328 goal: the novel's key moment, slowed down or passed over.
5. days.csv day 24 goal: practiced on the unit 1 land-change record.
6. scope line 249 (unit 11 arc, day 197) and days.csv day 198 goal: ELA unit 1's informative writing, before the book opens.
7. scope line 452 (unit 22 arc, day 410): a worked fraction problem from math unit 4.
8. days.csv days 175 and 176 (skills, codes, day 175 goal) and scope line 223: SI 4-12 Argue on the unit 9 end-of-unit assessment.
9. days.csv days 250 and 251 (skills, codes, goals) and scope line 283: SI 4-12 Explain on the unit 13 end-of-unit assessment.
10. days.csv day 346 and scope line 406: "carried, owned in grade 4".
11. days.csv day 161 note and scope line 13: grade 4's own new frames in place of grade 3's. days.csv days 114 and 443 notes: the withdrawals the scope names.
SOFT fixes applied: none. Other SOFTs accepted. sequence.py check: 0 failures; frame.py check: 0 failures for this course; gate: 0 new failing lines. Result after fixes: PASS.

Final message to the lead: STATUS PASS. 11 FIRM, all fixed; 4 SOFT, accepted. The FIRMs were: Fluency days run before their content or form was met (days 8, 143, 168, 328); days that used a host before it opened (day 24, day 198 and the unit 11 and 22 arcs); the owned SI 4-12 Argue and Explain ids missing from the unit 9 and unit 13 end-of-unit days; "owned in unit 22" corrected to grade 4; and the grade 4 cloze claim, plus two withdrawal notes, aligned with the frame and rows. Files changed: docs/courses/english-language-development-grades-3-to-5/scope-and-sequence.md and data/plans/english-language-development-grades-3-to-5/days.csv. sequence.py 0 failures; gate 0 new failing lines.

<!-- read-hashes {"ss:english-language-development-grades-3-to-5": {"docs/courses/english-language-development-grades-3-to-5/scope-and-sequence.md": "96d5b3b8724c04af", "data/plans/english-language-development-grades-3-to-5/days.csv": "2cc14188796ba1a7"}} -->
