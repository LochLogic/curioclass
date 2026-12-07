STATUS: PASS
Line: unit english-language-arts-grade-9 01 (trusted final read)

Read docs/courses/english-language-arts-grade-9/s01.md in full, cold, against the frame's unit 1 row, seams, models, checks and cross-subject lines, the scope's unit 1 section, word list, assessment ledger, text record and load ledger, days.csv days 1 to 22, the six progression rows the unit places (e9-rl-evidence, e9-rl-structure-time, e9-rl-range-scaffolded, e9-w-analysis-routine, e9-sl-discussion, e9-l-word-strategies; ela-excluded.csv is empty), DEFAULTS.md, the ELA lens and rubric, and the library texts of the four anchors and the Christie offer. Day span, sections, kinds, discussion days (6/11), hardest-passage rereads (5, 8, 13, 17), end days 20 to 22, retrieval and the Connell/Poe/Saki content controls agree with the layers above, and every exit and key checked against the library texts is right. As found the read failed on five FIRMs: the copied day list was stale against days.csv on three rows; the Connell slur list missed line 293, a racial label for a hunted man in the very sentence that supplies a preview word; the plan omitted two period trade names from Connell, which the frame's "otherwise complete" edition rule does not allow; and days 7 and 15 asked for more first reading than the 120 words a minute in DEFAULTS allows in their minutes. All five are fixed in s01.md.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s01.md:251, 254, 258 | FIRM | data mismatch | Day list "from days.csv, do not edit" was stale: day 14 codes lacked RL.9-10.5, day 17 lacked L.9-10.4c, day 21 note lacked the reuse/new-paragraph sentences | Rows rewritten from days.csv (done) |
| s01.md:153 | FIRM | safety, content control | Frame: the plan names Zaroff's slur passage(s) before reading. Library line 293 ("a big, strong, black. He looks resourceful") is a racial label for a hunted man, not named; the word list previews resourceful, whose only text occurrence is that sentence | Add line 293 to the named omission list for the sensitivity ruling; preview resourceful in a different sentence (done) |
| s01.md:153, 209 | FIRM | contradicts frame | Plan omits the real trade names at library lines 13 and 409 and marks "commercial-name omissions"; the frame allows only slur omissions, "the edition is otherwise complete" | Keep the two period trade names as printed; packet otherwise complete (done) |
| s01.md:122 | FIRM | minutes | Day 7: 3,947 words in "about 28 minutes" is 141 words a minute, above DEFAULTS' 120 in class with no named read-aloud | 33 minutes: 3 + 33 + 7 leaves 7 for preview and partner talk (done) |
| s01.md:122 | FIRM | minutes | Day 15: about 4,500 words through the hunt's terms at 120 a minute is 37.5 minutes; 3 + 37.5 + 7 leaves 2.5 for the preview script, partner talk and the tracking task | Teacher reads the opening through the landing aloud (about 1,300 words, 9 minutes) while students follow; students read about 3,200 (27 minutes); 4 minutes left (done) |
| s01.md:172 | SOFT | goal map | Day 12 map says "picks which of two details" (recognize); the exit asks for an explained reattribution with a detail (produce) | Make the map row match the exit |
| s01.md:167 | SOFT | goal map | Day 7 map "points to what the road paragraph confirms" (recognize); the exit asks what changes and what stays unconfirmed (produce) | Align the kind to produce |
| s01.md:18, 35 | SOFT | wording | "Day 18's Connell paragraph supplies the prepared writing record" while field 5 scores and retains it on day 19 | Say "day 19's revised Connell paragraph" |
| s01.md:29 | SOFT | wording | "the visitor's account": compensation is in the firm's messenger's speech, not Morris's (the earlier visitor) | Name the messenger |
| s01.md:226 | SOFT | source | Sredni Vashtar's link could not be fetched from here (all wikisource links failed with this tool); the wording was confirmed on another transcription | Recheck the link at text-record time |

Counts: 5 FIRM, 5 SOFT.

For the layer above: none.
For the layers below: Section plans for 1.4 must carry the day 15 read-aloud split and the line 293 preview, and print Connell otherwise complete apart from disclosed slur omissions.

Checked:
- Days 1 to 22, sections, kinds count (11/3/5/2/1), codes and notes per day against days.csv; end days 20 and 21, respond day 22; whole-class discussions on days 6 and 11.
- Progression handoffs (seven grade 8 rows retrieved on days 1 to 6, plus day 9 roots), grade 9 limits (one structural choice, two or three quotations), word families.
- Texts: library copies and counts (Poe 2,306; Jacobs 3,947; Saki 1,208; Connell 7,959; Christie 70,170), dates, US public domain basis; Sredni Vashtar key details (stained jaws, heavy burden, doctor's five-year prediction, Anabaptist label) confirmed on a transcription.
- Every exit and key against the library text (attendants, coat of arms, wine paragraph, trowel and "You jest", resignation sentence, piano and paw, Herbert's bedtime joke, Vera's questions, imported game, tree gaze, Pol Roger dinner, bed ending, jaguar exchange, cartridge, "no greater bore than perfection", moccasins).
- Minutes: days 9, 17, 18, 20 (20 + 20 + 10), 21 (30 + 15 + 5), 22; day 1 (989 words) and day 16 (about 3,450).
- Content controls: killings, slurs, colonial representation, suicide in the Christie offer, invented worship, no enactment.
- unitplan.py check.

Not checked: section plans, days, items.

The read found 5 FIRM. Fixed in the unit plan and re-checked:
1. Day list rows 14, 17 and 21 rewritten from days.csv.
2. Content handling: line 293 added to the named slur omissions; resourceful previewed in another sentence.
3. Content handling and field 8: the trade-name omission removed; Connell printed otherwise complete.
4. Day 7 reading time set to 33 minutes with its arithmetic.
5. Day 15 split into a named teacher read-aloud and student reading, with its arithmetic.
unitplan.py check: 0 failures on s01.md. Result after fixes: PASS.

<!-- read-hashes {"unit:english-language-arts-grade-9:1": {"docs/courses/english-language-arts-grade-9/s01.md": "3150cc47cb5f28f3"}} -->
