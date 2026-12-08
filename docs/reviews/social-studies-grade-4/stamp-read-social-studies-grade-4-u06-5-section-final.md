STATUS: PASS
Line: section social-studies-grade-4 6.5 (trusted final read)

Read cold: the section plan docs/courses/social-studies-grade-4/u06-5.md in full and every piece in courses/social-studies-grade-4/u06-5/ that is not a day file (cards-121 to cards-125, practice-121 to practice-125, exit-121 to exit-125 with their stimulus pages and diagrams, opener, key-teacher, teacher-key), against s06.md, the unit's days.csv rows, and the items.csv and wrongs.csv rows for s06-X121 to s06-X125, s06-P121-1 to s06-P125-3 and F4/F5. Days, kinds, goals, codes, minutes, exits and keys align with the unit plan. Facts on the teaching cards (Paterson channels on the Passaic, Salem wharves, Savannah cotton shipping and slavery, St. Anthony Falls milling, Arizona delivered water, the Fort Vancouver sawmill sending lumber to Hawaii) are accurate and credited; invented actors and places are marked made up; slavery is named plainly without graphic detail; there is no family or money disclosure. As found, the section had 5 FIRM: a stale claim that letter Z is not in the register, day 124 and 125 practice pieces that rehearse the exits the plan and unit plan reserve, a day 125 card that names the forgone item, and one part name that differs from days.csv. All five are fixed. The verdict after fixes is PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/social-studies-grade-4/u06-5.md:53 | FIRM | contradicts layer above | Says Z is only "proposed" and "no existing letter describes it". But s06 field 6 registers Z, and the built key already files X125b's predicted wrong under Z. | Replaced it with: "Z is in unit 6's register: opportunity cost is every unchosen alternative. Its one repair is rank the supplied alternatives, then identify the next-best forgone one. X125b's separate saving misconception stays under x." Line 141 "Z proposed for the missing cost diagnosis" became "Z names the cost diagnosis." |
| courses/social-studies-grade-4/u06-5/practice-124.md:30 | FIRM | piece contradicts plan and unit goal map | Prints a complete Inez and mill Reason/Sells/Buys table. That is the E124 exit shape, which field 3 and day 124 ("Never build both actors' reason/sale/purchase record") and the s06 goal map practice shape forbid. | Deleted the table. The three item prompts (P124-1 to P124-3) are unchanged. |
| courses/social-studies-grade-4/u06-5/practice-125.md:24 | FIRM | piece contradicts plan, unit plan and items | Third prompt "Identify a next-best choice given up in this new allocation" rehearses E125b. s06 line 141 and the plan's day 125 say practice never names a forgone item. The prompt is also not P125-3's stem. The page also prints the complete two-actor table. | Replaced the prompt with P125-3's own stem, "Revise the counter groups and label what changes now and later.", and deleted the table. |
| courses/social-studies-grade-4/u06-5/cards-125.md:15 | FIRM | contradicts layer above | "The next-best current option is a game." names a forgone item on day 125, against s06 ("compare two supplied pay diagrams without naming a forgone item; E125 asks for that"). | Now reads: "New choice: move two wants counters to saving, so the game waits." |
| docs/courses/social-studies-grade-4/u06-5.md:94 | FIRM | copy of data differs | The day 123 part is named "Read separate accounts". days.csv and the day file name it "Teach contrasts" (8 minutes). | Renamed it "Teach contrasts." and kept "Read separate accounts." as the first words of its text. |
| courses/social-studies-grade-4/u06-5/practice-122.md:12 | SOFT | cannot run from pieces | Day 122's 16-minute part has children "annotate which supplied question each single-record detail can address", but no piece prints the supplied questions. P122-1 asks children to write their own question instead. | Print the supplied questions on the day 122 student page, or align P122-1 with the matching shape. |
| courses/social-studies-grade-4/u06-5/cards-121.md:21 | SOFT | plan and piece differ | The plan's day 121 asks for separate before and after drawings of the orchard crossing. practice-121-orchard.svg is a single drawing. | Add a before view without the crossing. |
| courses/social-studies-grade-4/u06-5/cards-123.md:19 | SOFT | plan and piece differ | The plan's day 123 says "Dates visible". The Arizona account carries no date. | Add the account's date or period. |
| courses/social-studies-grade-4/u06-5/exit-124.md:12 | SOFT | record place unclear | E124's rows sit on the held stimulus, which has no Name line. Unlike exit-125, the exit page does not say "Write in the source sheet's table." | Add a Name line to exit-124-stimulus and the same direction to exit-124. |
| docs/courses/social-studies-grade-4/s06.md:164 (E125b) | SOFT | weak item, layer above | "The mechanic chooses saving over a notebook" names only one alternative. Error Z cannot show, and the answer is the only other noun on the page. | For the layer above (below). |

Counts: 5 FIRM, 5 SOFT.

Items whose printed task or key changed: s06-P125-3 (practice-125 now prints its own stem; the key is unchanged).
For the layer above:
- s06 E125b (and items.csv s06-X125b stem): add a third choice so the next-best one must be picked. For example: "The mechanic ranks saving first, a notebook second and a snack third, and chooses saving. Name the opportunity cost." The key stays "the notebook".
- wrongs.csv s06-X125b (x) note reads "without inventing a unit error letter". Z now exists, so change the note to "separate saving misconception; Z covers every-unchosen-option".
- days.csv day 122 `shows` names s06-P122-1 for "coast" and "soil", and day 123 names s06-P123-1. plan.py fails both ("neither an exit of day N nor an end-of-unit item"). Map those pieces to s06-X122a/b or s06-F4g, and day 123 to s06-X123 only.
For the layers below:
- d124 and d125 must not use a two-actor practice table. d125 already omits it; check that d124's student page does too.
- d121's orchard practice should use separate before and after views once they exist.

Checked:
- Plan fields against s06 field 2 to 9, the days.csv rows (kinds, goals, codes, part names and minutes) and the goal map.
- Every exit E121 to E125 and practice item P121-1 to P125-3: stem, key, wrongs and error letters; each exit has one ask per line, a new case, no giveaway (E125b noted) and is assessed after teaching.
- Teaching-card facts and sourcing, invented-case labels, slavery and family-finance sensitivity.
- Minutes per part and 45-second asks for 30 children.
- The SVG stimuli exist and carry no answers.
- printday.py and keypages.py checks.

Not checked: day files (d124 and d125 opened only to confirm findings).

The read found 5 FIRM. Fixed and re-checked:
1. u06-5.md:53 and :141, the Z register statement.
2. practice-124.md, table removed.
3. practice-125.md, prompt set to the P125-3 stem and table removed.
4. cards-125.md:15, the forgone item no longer named.
5. u06-5.md:94, part renamed "Teach contrasts".

Checks:
- unitplan.py: PASS for u06-5.md.
- plan.py: no line names u06-5.md. Two FAIL lines for days 122 and 123 are days.csv rows; they are listed above.
- printday.py: no FAIL. keypages.py: 0 lines.
- gate.py: 0 new failing findings and no "changed upstream" line.

Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-grade-4:6.5": {"courses/social-studies-grade-4/u06-5/cards-121.md": "cfef7da05d26f441", "courses/social-studies-grade-4/u06-5/cards-122.md": "49416d9ad9b71e00", "courses/social-studies-grade-4/u06-5/cards-123.md": "411795ad34e3091f", "courses/social-studies-grade-4/u06-5/cards-124.md": "865510b625a6b6e9", "courses/social-studies-grade-4/u06-5/cards-125.md": "b63a1605af06114e", "courses/social-studies-grade-4/u06-5/exit-121-stimulus.md": "7ebf219689929fd3", "courses/social-studies-grade-4/u06-5/exit-121.md": "cb472a8aeeb97cb0", "courses/social-studies-grade-4/u06-5/exit-122-stimulus.md": "0e2d452c1228657b", "courses/social-studies-grade-4/u06-5/exit-122.md": "57c2d6c944e79be9", "courses/social-studies-grade-4/u06-5/exit-123-stimulus.md": "ccbf5545d4d54a05", "courses/social-studies-grade-4/u06-5/exit-123.md": "c95b42646edc9126", "courses/social-studies-grade-4/u06-5/exit-124-stimulus.md": "fedb108091f0ccde", "courses/social-studies-grade-4/u06-5/exit-124.md": "6ab969128926e163", "courses/social-studies-grade-4/u06-5/exit-125-stimulus.md": "9fbd405afafc6ee1", "courses/social-studies-grade-4/u06-5/exit-125.md": "b73b6f316de3ea11", "courses/social-studies-grade-4/u06-5/key-teacher.md": "6071275ae5af3526", "courses/social-studies-grade-4/u06-5/opener.md": "15cbe8428eb7ac66", "courses/social-studies-grade-4/u06-5/practice-121.md": "2486668baa237e4c", "courses/social-studies-grade-4/u06-5/practice-122.md": "156e889eaf460b40", "courses/social-studies-grade-4/u06-5/practice-123.md": "b5ee16a12d0fe7f3", "courses/social-studies-grade-4/u06-5/practice-124.md": "a08e2d24574cee45", "courses/social-studies-grade-4/u06-5/practice-125.md": "b7e675a068249cea", "courses/social-studies-grade-4/u06-5/teacher-key.md": "3328ec4685f81fb5", "docs/courses/social-studies-grade-4/u06-5.md": "68b2e7ddd6950005"}} -->
