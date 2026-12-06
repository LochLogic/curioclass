STATUS: PASS
Line: ss english-language-arts-grade-3 (trusted final read)

I read docs/courses/english-language-arts-grade-3/scope-and-sequence.md in full and all 160 rows of data/plans/english-language-arts-grade-3/days.csv (scope columns only). I checked them against the frame, the course's rows in frames.csv and course-list.csv, the 28 grade 3 rows of data/progressions/ela.csv (ela-excluded.csv excludes nothing at grade 3), the CCSS grade 3 text, RUBRIC-ELA.md, the ELA lens and DEFAULTS.md. The scope matches the frame on unit count, order, names, day spans, course checks, respond days, minutes and safety controls. It places every owned row, teaches each row before assessing it, and its arithmetic holds. The read found 2 FIRM faults where the scope and days.csv contradicted each other: the spring oral window on day 158, and assessment-table entries that did not match the assessed days' codes. Both are fixed in the scope's home. Verdict after fixes: PASS.

| file:line (or days.csv day N) | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| days.csv day 158 note | FIRM | scope/days.csv/frame contradiction | Note said "children 16 to 26 at 4 minutes (44), children 27 to 30 in day 159 group time". The frame collects the spring rotation once across two days. The scope gives 15 samples at 3 minutes (45) each day. Day 157 says "the other 15 supply them on the next day". Day 159 says respond time only. | Replaced with "Second oral samples: the other 15 children at 3 minutes (45)." |
| days.csv days 99, 106; scope-and-sequence.md assessment table (L.3.2c, W.3.4, W.3.10 rows) | FIRM | scope/days.csv contradiction (assessed codes) | The scope says each assessment row claims only its listed codes and the table gives every code's assessment days. Day 106 claimed RF.3.3d, L.3.2e, L.3.2f, W.3.4 and W.3.10, which the table does not list for 106. Day 113 claimed L.3.2c, which the table does not list for 113. Day 99 claimed RL.3.2 on the series books, but RL.3.2 is for fables, folktales and myths, and the table and the progression put theme comparison in a series on RL.3.9. | Removed RF.3.3d, L.3.2e and L.3.2f from day 106 codes (skills-block practice) and RL.3.2 from day 99 codes. Added 106 to the W.3.4 and W.3.10 rows and 113 to the L.3.2c row of the scope table. |
| days.csv day 118 goal | SOFT | wording | The goal says "assess each student's spoken and written conventions", but the codes are RF only. The scope assesses L.3.3b on day 119. | Not changed: the day-layer `shows` field quotes this goal and the gate fails when it changes (tested). Left for the day layer. |
| days.csv days 87, 128, 130, 134 | SOFT | codes | Products N03, N06, N07 and O03 are counted in the genre ledger, but their days carry no W.3.3 or W.3.1 code. | None. |
| scope-and-sequence.md prerequisites table | SOFT | precision | The "again" retrievals (e2-tell-and-record 35, e2-word-relationships 40) are not named in those day notes. The first retrievals all match. | None. |
| scope-and-sequence.md course text record and "Remaining production limits" | SOFT | stale status | Says "to write" and "most texts are unwritten", but data/plans/ela-texts.csv now records most texts as written. g3-u2-05 there is a Roman myth and an Aesop fable, not "short myths". g3-u4-03 there is a Curio Class original, not a federal excerpt. | None (the inventory is below the scope; see below). |
| days.csv day 30 | SOFT | codes | SL.3.5 and RF.3.4 are coded (assess observe) on the contract-model day, before the recording is modeled on day 34. | None. |

Counts: 2 FIRM, 5 SOFT.

For the layer above: none.
For the layers below:
- Day 118's goal and its `shows` field claim an assessment of spoken and written conventions. L.3.3b is assessed on day 119.
- ela-texts.csv: g3-u2-05 holds a fable credited to Aesop alongside one Roman myth, where the frame and scope call for myths from named cultures. g3-u4-03 is a Curio Class original, where the frame calls for federal water-agency pages. g3-u4-04's original USGS page is a 404.
- Day 95 codes RL.3.2 for a recurring theme in book 2. That is practice only; theme across a series is RL.3.9.
- Any items on days 99 and 106 that name RL.3.2, RF.3.3d, L.3.2e or L.3.2f should drop those codes. The gate shows no new failures from this change.

Checked:
- Days are numbered 1 to 160 with no gaps. The units have 39, 38, 39 and 37 days on days 1-39, 40-77, 81-119 and 120-156: 153 unit days plus 7 course days (78-80, 157-160) makes 160. frames.csv agrees: 4 units, 160 days, 90 minutes, 5 a week, 32 weeks. school_day and retrieves are blank as the scope states.
- Weeks: unit 1 covers weeks 1-8, unit 2 weeks 8-16, check 1 week 16, unit 3 weeks 17-24, unit 4 weeks 24-32, check 2 week 32. These match calendar.csv. The other grade 3 subjects' check weeks also match calendar.csv: math 12, 23 and 31; science 9, 20 and 30; social studies 14, 25 and 28. The science and social studies unit spans cited in the scope match those courses' days.csv (science unit 3 47-73 and unit 4 74-98; social studies unit 1 1-24 and unit 5 90-121).
- All 28 owned rows are placed and assessed, and no other grade's row is claimed. No code is assessed before it is taught (scripted check). Every assessment-table entry now matches the assessed days' codes exactly (scripted check). Every code exists in the CCSS grade 3 list. Lettered parts handed to later units (L.3.1a and f, b and c; L.3.2a, b and c; L.3.5b and c; RF.3.3b and c; W.3.6) are taught in the units the frame names.
- Mid, end and respond days for each unit match the scope prose. Formal discussions fall on days 9, 17, 25, 39, 40, 60, 70, 77, 89, 98, 105, 119, 130, 132, 141 and 156. Word checks fall on 15, 30, 45, 60, 90, 105, 120 and 135, with regrouping on 75 and 150. Grammar introductions are on 43, 45 and 48. The shorter-path fold-in days are marked and none is assessed; 10 x 90 = 900, so 14,400 - 900 = 13,500.
- Rotation arithmetic: day 35 is 30 x 3 = 90 minutes over five days (18 a day); days 36 and 119 are 42 + 18 (or 3 + 15) + 30; day 74 is 10 x 3 + 30 + 30; day 75 is 6 x 5 + 30 + 30; days 117 and 118 are 15 x 4 = 60; days 78, 157 and 158 (after the fix) are 45 + 25 + 20. All come to 90 minutes.
- The product ledger has 30 products (9 opinion, 11 informative, 10 narrative), 30/36.7/33.3 percent. The process subset is 2/6/2 and the one-sitting subset 7/5/8. Every product sits on the day the scope names. The anchor balance is 5 informational of 11, 45.5 percent.
- source-map.csv has 149 keep, 1 merge, 1 split, 2 cut and 2 ours rows, which is 153 base lessons plus 2.
- Facts: Up from Slavery (1901); the Pack Horse Library Project in 1930s Kentucky; the 1905 Washington County, Maryland book wagon (day 19 panel); The Wonderful Wizard of Oz (1900), L. Frank Baum; the base tale's 670L catalogue measure and book 1's length (about 10,060 words in 12 chapters) match the inventory. The care/careful/careless and help/helpful/helpless families fit L.3.4c. The affix inventory matches e3-long-words.
- Safety controls carried into the day notes: the slavery context with teacher preview (days 26-28); children's effort framing and no family disclosure (unit 1); teacher-chosen web pages with no student account (unit 2); the optional classic (unit 3); the water-crisis teacher note, no questions about family water or bills, and an in-class letter and recording (unit 4).
- `sequence.py check english-language-arts-grade-3`: 0 failures, with notes only on parent codes that are carried by their lettered parts. `frame.py check`: english-language-arts-grade-3 has 0 failures.

Not checked: unit plans, section plans, days, items.

The read found 2 FIRM. Fixed in the scope and re-checked:
1. days.csv day 158 note: the spring oral window now has the other 15 children at 3 minutes (45), within days 157 and 158, matching the frame, the scope and days 157 and 159.
2. days.csv day 106 codes: removed RF.3.3d, L.3.2e and L.3.2f. Day 99 codes: removed RL.3.2. Scope assessment table: added 106 to W.3.4 and W.3.10 and 113 to L.3.2c. The table and the assessed codes now agree for every code.
SOFT fixes applied: none (a goal edit on day 118 was tried and reverted because the day-layer `shows` field quotes it). Other SOFTs accepted. sequence.py check: 0 failures; gate: 0 new failing lines. Result after fixes: PASS.

Final message to the lead: STATUS: PASS. 2 FIRM (fixed), 5 SOFT. Files changed: /home/user/curioclass/data/plans/english-language-arts-grade-3/days.csv (day 158 note; codes on days 99 and 106) and /home/user/curioclass/docs/courses/english-language-arts-grade-3/scope-and-sequence.md (three assessment-table rows). sequence.py check 0 failures; gate 0 new failing lines.

<!-- read-hashes {"ss:english-language-arts-grade-3": {"docs/courses/english-language-arts-grade-3/scope-and-sequence.md": "dc284da081067eb1", "data/plans/english-language-arts-grade-3/days.csv": "e1577bdc79075836"}} -->
