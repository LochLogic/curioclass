STATUS: FAIL
Line: section social-studies-grade-3 6.4 (trusted final read)

Read in full: the section plan docs/courses/social-studies-grade-3/u06-4.md and its fifteen pieces (opener, cards-day133, cards-day134, cards-exits-133-136, key-exits-133-136, packet-day135, key-day135, cards-day136-fresh, written-moves-day136, and the course-check pieces stored here: packet-check3, key-check3, cards-day139, cards-day140, key-exits-139, key-exits-140). I judged them against s06.md, the days.csv rows for days 133 to 140, the s06 and sc3 rows of items.csv and wrongs.csv, and the ss3-claim-evidence and ss3-timeline progression rows. The packet A and B quotes are accurate (the dissolved Houses grievance, the "alter or to abolish" sentence, Art. I s8, Art. II s3, Art. III s2, the petition clause), as are the 1777 petition description and the Massachusetts Articles V and IX glosses. Days 133 to 136 add up to 40 minutes each. As found, there were 3 FIRM: the plan's E134 card did not match the item and piece, packet C was missing its required cases, and the built key for Q4b marks right answers down. The first two are fixed in the section. The third is an item-row fault that needs a change above, so the read stays FAIL.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/social-studies-grade-3/u06-4.md:33 | FIRM | plan contradicts item and piece | The E134 card and key read "mill 1785 to 1835, canal 1810; key 1810 to 1835". Items s06-E134 and the printed card use 1785 to 1840 and 1815, with the key 1815 to 1840. | Plan card and key set to 1840, 1815 and 1815 to 1840. (done) |
| courses/social-studies-grade-3/u06-4/packet-day135.md:37-39 | FIRM | piece contradicts plan and layer above | Packet C had no cases. s06.md field 5 C requires them (a free woman and a free Black man meeting the pre-1807 rules, an enslaved person, a Native nation governing itself), the days.csv day 135 note requires "the Native nation case", this plan's line 29 names "C's persons" and the packet's own header expects invented cases. | Added four cases: Lydia 1799, Samuel 1804 and an enslaved man 1800, all invented for practice and different from the teaching cases; and the Eastern Band of Cherokee Indians governing itself today (real, U6I), with no claim about any member's vote. The key-day135 teacher note was aligned. (done) |
| courses/social-studies-grade-3/u06-4/key-day135.md:53-55 (built block) | FIRM | key marks a right answer down | For s06-Q4b ("Name one way the two plans differ") the second look-for is "President and Governor, or state and country". Under "2 when every look-for appears", a right difference such as "Pinewood has one House of Delegates" or "B lists a right to petition" scores 1. | Item-row fault; not fixable here. See For the layer above. |
| courses/social-studies-grade-3/u06-4/key-day135.md:12 | SOFT | stale and leaking word notes | "Own-state card: good behavior means..." matches nothing on the Pinewood card. The packet C note read aloud ("a rule about voting does not settle... citizen") primes against error D just before Q2d. | Drop the good-behavior note; keep the citizenship note out of the read-aloud. |
| courses/social-studies-grade-3/u06-4/packet-day135.md:22-29 | SOFT | packet short of unit plan | Packet B lacks Article I's voter-qualification clause and the background card that s06.md field 5 B lists. No item needs them. | Add them, or trim the unit plan's list. |
| courses/social-studies-grade-3/u06-4/packet-day135.md:35-37 | SOFT | answer printed in source | Q2d and Q2e can be answered by copying the packet C rule sentences, which is why the unit plan wanted the answers to come from cases. The cases are now present. | See For the layer above (case-based stems). |
| docs/courses/social-studies-grade-3/u06-4.md:78-84 | SOFT | differs from days.csv note | Day 134 runs retrieval 3 and an exit 2; the days.csv note and s06.md give retrieval 5 and no exit (items do hold E134). | See For the layer above. |
| courses/social-studies-grade-3/u06-4/cards-day140.md:16 | SOFT | answer given | Confirm Card A says "The library is north of the school". If the card is printed rather than drawn, the direction answer is given. | Say "above the school"; the arrow points up. |
| courses/social-studies-grade-3/u06-4/cards-day136-fresh.md:15,22,26 and u06-4.md:139 | SOFT | small slips | "A 1810" and "A 1800" (should be "An"); a stray keyread line for s02-T41b; the plan says "bridge and ferry line" where the card has a bridge and a flood. | Correct the wording. |

Counts: 3 FIRM, 6 SOFT.

Items whose printed task or key changed: none. E134's plan copy was aligned to items.csv; packet C gained cases but no item stem changed. Q2d and Q2e print beside new context, so a blind key reader may want to see them again.
For the layer above:
- items.csv s06-Q4b: set steps to "a named difference the two texts show" (one look-for). Set answer to "Any difference the two texts show: Pinewood has a Governor and B a President; one is a state plan and one the country's; Pinewood has one House of Delegates; B lists the right to petition." Then run keypages.py build. (FIRM; this keeps 6.4 at FAIL until it is done.)
- items.csv s06-Q2d and Q2e: consider case-based stems on the new packet C cases (for example "Which two of the four could vote in New Jersey then, and why?") so the answer is not copied from the rule sentence.
- days.csv day 134 note and s06.md field 5: add the 2-minute E134 exit (retrieval 3), or drop E134 from items.
- s06.md field 5 B: the "fresh own-state card... new official passage" conflicts with items Q4 and Q4b's invented Pinewood card. Make them agree.
- days.csv day 138 asks for sources "on an event or idea from units 4 and 5"; items sc3-E4 to E5f use a 1924 Kellan Cove fish market. Make them agree (owner: the course-check layer).
- s06.md field 7: day 135 is now directions 1, assessment 35, check and collect 4, matching days.csv check_min; the unit plan's "five for reflection" is gone.
For the layers below: re-check day 135's day file (packet C cases, Q2 read time 3 minutes) and day 134's E134 card (the gate showed no "changed upstream" line).

Checked:
- The plan against s06.md, days.csv 133 to 140, items and wrongs rows (E133 to P136a, Q1 to R4b, sc3 rows on the stored course-check pieces)
- Every exit stem, word for word
- Packet quotes against the archives.gov transcripts and the Massachusetts Declaration of Rights, from knowledge
- Minutes for days 133 to 136; day 135 timing against check_min
- The response groups' letters against s06.md field 7; safety and sensitivity
Not checked: day files; the petition manuscript page was not re-opened.

The read found 3 FIRM. Fixed and re-checked:
1. u06-4.md: the E134 card and key now match items.csv and the printed card.
2. packet-day135.md (and the key-day135.md note): packet C now carries the four cases the unit plan and days.csv require.
3. Not fixed: the s06-Q4b built-key fault needs an items.csv change above.
Checks: unitplan.py PASS for u06-4.md. plan.py: only the baseline course-wide FAIL shape-note lines for days 133, 134 and 136. printday.py and keypages.py report no FAIL. gate.py reports 0 new failing lines and no "changed upstream" line. Result after fixes: FAIL until the s06-Q4b item row changes, then PASS.

<!-- read-hashes {"section:social-studies-grade-3:6.4": {"courses/social-studies-grade-3/u06-4/cards-day133.md": "1da3279835acd9d4", "courses/social-studies-grade-3/u06-4/cards-day134.md": "c62379273f78a1bb", "courses/social-studies-grade-3/u06-4/cards-day136-fresh.md": "baecd86b79c05b66", "courses/social-studies-grade-3/u06-4/cards-day139.md": "61bf56df8a4d6f29", "courses/social-studies-grade-3/u06-4/cards-day140.md": "41cfb5c03c6c3b26", "courses/social-studies-grade-3/u06-4/cards-exits-133-136.md": "613cf8774a658d68", "courses/social-studies-grade-3/u06-4/key-check3.md": "6d82f008beae2914", "courses/social-studies-grade-3/u06-4/key-day135.md": "7a9fb6f6b58edb37", "courses/social-studies-grade-3/u06-4/key-exits-133-136.md": "e1341bae8eb09fa6", "courses/social-studies-grade-3/u06-4/key-exits-139.md": "f779d028c75dc01a", "courses/social-studies-grade-3/u06-4/key-exits-140.md": "3c9847f37e226619", "courses/social-studies-grade-3/u06-4/opener.md": "43557b5c23074c0d", "courses/social-studies-grade-3/u06-4/packet-check3.md": "b9eb7b0cdc028d81", "courses/social-studies-grade-3/u06-4/packet-day135.md": "c983ef54f086d1ae", "courses/social-studies-grade-3/u06-4/written-moves-day136.md": "b9504c3ebc11649d", "docs/courses/social-studies-grade-3/u06-4.md": "d8f958cebbfcdecc"}} -->
