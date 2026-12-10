STATUS: FAIL
Line: unit english-language-development-grades-k-to-2 13

Read cold: docs/courses/english-language-development-grades-k-to-2/s13.md in full with its plan_facts data, against the frame (unit 13 row, models carried, seams, checks, Weeks paragraph, cross-subject math rows), the scope and sequence (unit 13 section, course-level checks), days.csv days 299 to 320 (and 341, 404, 405 for the handoffs), progression rows g1-ma-inform, k-ma-inform and g1-si-argue, the three WIDA glosses, APPROACH, the lens, RUBRIC-ELD and UNIT-PLAN. Found: the day list, kinds (5/6/8/2/1), codes, retrieval days (300, 307), withdrawal days (5 and 6 after 303 for Inform and after 311 for the choice frame; 3 and 4 last framed on 314; 1 and 2 keep the bank), change of audience (306, 310), self-check (313), end tasks and respond day all match the layers above. Every exit and item key is right on its numbers. One FIRM: the day 304 exit used the same number set (7, 4, 2) as end-of-unit item 2, which breaks UNIT-PLAN rule 4. Fixed in one line. Verdict after the fix: PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s13.md:91 | FIRM | check item reuse (UNIT-PLAN rule 4) | The day 304 exit chart "jars 7, lids 4, trays 2" uses the same numbers as item 2 (kites 7, drums 4, hats 2) in the same unit. | Done: "jars 10, lids 7, trays 3", key "Lids have four more than trays." / "Lids have seven more than trays." No item uses this set. |
| s13.md:43 | SOFT | wording | The retrieval prompt asks for "one fact about its edges". The K row's words are side and corner. | "one fact about its sides". |
| s13.md:53 | SOFT | weaker item | Item 2's prompt names both groups and the direction ("how many more votes kites got than drums"), so the level 3 and 4 look-for "name both groups" is partly handed over. | Ask for "a label that compares the kites and drums rows" instead. |
| s13.md:110-113 | SOFT | sources | The error sources say "anticipated" and are not marked "from memory" (rule 16). | Add "from memory" to each source cell. |
| s13.md:92,95,103 | SOFT | goal map | The goal verbs "has", "answering" and "asks" are not the base verb of the day's goal. The gate passes them. | "tell", "answer", "ask". |
| s13.md:7 | SOFT | layout | The "For the lead" section-split note sits in the header field. | Move it to field 10 or drop it. |

Counts: 1 FIRM, 5 SOFT.

For the layer above: none
For the layers below: none (no u13-*.md section files exist yet; unitplan.py names none)

Checked:
- Day span 299 to 320, the 22 days and kinds against days.csv. The day list matches word for word, and the gate confirms it.
- Codes per day and the end days 318/319 (319 without Interpretive), as days.csv has them. Respond day 320.
- Retrieval only: k-ma-inform on 300 and g1-si-argue on 307, as in days.csv `retrieves`. No readiness check (frame).
- Withdrawal days match the scope ("MA Inform after band day 303"; first SI Argue application 311) and the day 314 note. The entry-point frames match g1-ma-inform.
- Every exit and item key recomputed: item 1 (big pentagon, pair 3, needs both clues, not passable by elimination); item 2 (7-4=3); item 3 (318: triangle 8 most, hexagon 2 least; 319: triangle 9 most, pentagon 3 least); the item 4 sample chart facts on both days. All goal-map exits are right.
- Teacher-judged items 2 to 4 have look-fors and Seen / Not yet samples at all three entry points. Accommodations line and entry-point move rule are present.
- Minutes: teaching days 5+10+10+5=30. Day 300: 10+5+10+5=30. Day 318: 5+3+18+4=30, with conferences of 15 x 1 + 3 = 18. Day 319: 3+18+7+2=30. Day 320: 3+4x5+5+2=30. Marking: 15 teacher minutes after class (30 x 30 s).
- Handoffs: unit 15 day 341 and unit 18 day 405 retrieve g1-ma-inform (days.csv). The year-end check ends on band 298, and the record passes on unscored (frame Weeks).
- Sensitive ground: fictional votes; no personal story or translation; home languages and accents welcome; the language-need versus disability line; notes for newcomers, long-term English learners and disabilities.
- APPROACH fields: host, ids in our words for both modes, forms and words, limits, carried with withdrawal days, builds on/leads to, host-teacher note, error register with reasons and remedies, response allocation, tools None with paper path and setting, family note EN/ES, sources and the C16 line. No links in the file. US spelling, no em dashes, no product names.
- unitplan.py check: PASS on s13.md before and after the fix.

Not checked: section plans, days, items.

Late leans: none of the brief's late or overlap leans falls in unit 13 (g1-ma-inform has no listed lean).

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. s13.md:91, goal map day 304 exit: the chart is now jars 10, lids 7, trays 3, with the key and the not-yet sample changed to match. The day's minutes are unchanged (5+10+10+5=30).
unitplan.py check: 0 failures on s13.md. Result after fixes: PASS.

As read, the unit failed on the FIRM(s) above; the fixes are filed as a fix-pass read with a final re-check.

<!-- read-hashes {"unit:english-language-development-grades-k-to-2:13": {"docs/courses/english-language-development-grades-k-to-2/s13.md": "a2457defb1df8f99"}} -->
