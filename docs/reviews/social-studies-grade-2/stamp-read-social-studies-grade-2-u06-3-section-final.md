STATUS: PASS
Line: section social-studies-grade-2 6.3 (trusted final read)

Read cold: the section plan docs/courses/social-studies-grade-2/u06-3.md in full and all 8 pieces in courses/social-studies-grade-2/u06-3/ (opener, Odel cards, repair cards day 79, exit cards 79 and 81 and its built key, day 80 packet, fresh cards day 81, written moves day 81). I judged them against s06.md, the days.csv rows for days 79 to 81 (day 80 check minutes: 8 + 17 + 5 = 30, matching the plan), items.csv s06-X79 to X81b, s06-E1 to E20 and P79 to P81, and key-pages.csv. I opened d080.md only to confirm the self-check strip and the student page. As found, the section had 4 FIRM: s06-E1 to E20 had no key page; the plan's day 80 and 81 print lines name a "self-check strip (unit 6)" that did not exist (d080 leans on unit 5's, whose rows are unit 5 content); the plan's X79 copy did not match items.csv (it added a pictures sentence and a different answer and wrongs), and section 11 still described a token rule and a "what changed for the neighbors" ask that no longer exist; and the day 80 packet carried the full day 80 key in a "detach before copying" block on the child packet master.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| courses/social-studies-grade-2/u06-3/key-assessment.md (new) | FIRM | no key page | s06-E1 to E20 were not mapped to any key page. | Done: new key page with the two marker lines, a key-pages.csv row (u06-3/key-assessment.md, E1 to E20 in order), and keypages.py build. Card notes give the item groups and say Memory M and the Oneida card are source to check. |
| courses/social-studies-grade-2/u06-3/blank-self-check-strip.md (new) | FIRM | named piece missing | Days 80 and 81 print "self-check strip (unit 6)", which did not exist. | Done: made the strip in unit 5's shape (three choices and "point to one piece of my work"), with rows for asking a teller, what a source can and cannot tell, parts of culture, what people bring and how people and places change, and a claim naming its source. |
| docs/courses/social-studies-grade-2/u06-3.md:33, 129 | FIRM | copy does not match data; section contradicts itself | X79 printed "Three pictures: ..." inside the stem, with answer "the Orsas, the street or both..." and wrongs H and F. The items.csv stem has no pictures sentence, and its answer and two F wrongs differ. Section 11 said the exit has "a token rule", and that day 81 asks "what changed for the neighbors". | Done: X79 copied word for word from items.csv, with a note that the card's three pictures only help find the lines. Section 11 now says X79 is a finished claim (the items.csv row) and that day 81's second ask is a question about life after the move. |
| courses/social-studies-grade-2/u06-3/packet-assessment.md:26-36 | FIRM | answers printed on the child packet master | A teacher-only block with every day 80 answer sat on the child packet, kept safe only by "cut this off before copying". | Done: removed the block and replaced it with one line pointing to the teacher key, day 80 (key-assessment.md). The keyed content is unchanged and now builds from items.csv. |
| docs/courses/social-studies-grade-2/u06-3.md:28 | SOFT | stale reference | "in the unit assessment rows above; item 2's are in unit plan field 5". | Done with the key page: now points to the teacher key, day 80 (unit 6). |
| items.csv s06-E1 to E7 | SOFT | known prep item: stem voice | The stems are written to the child ("On your interview record, point to ..."), but the items are scored after class from records, with no day 80 minutes. | See For the layer above. |
| courses/social-studies-grade-2/u06-3/packet-assessment.md:15 | SOFT | source not yet matched | Memory M as printed ("my mother worked in the family store", "Father subscribed to Yiddish newspapers"; the Polotzk line is dropped) differs from s06.md's held-back text ("ran a store", "read Yiddish newspapers at home"). items.csv E9 and E13 follow the packet. I could not match the lines to Antin's chapters from here. | Before layout, match each line to its chapter, as s06.md requires. Then make s06.md's Memory M quote the verified packet text. |
| items.csv s06-E7 | SOFT | per-child evidence | "On your dated strip" assumes each child has a strip. Day 76 prints one strip per table; the day 79 revision is per child only by implication. | Say in a day 79 line that each child revises their own dated event on their own strip copy. |
| index-reports (gate) | SOFT | orphans | The two new pieces are orphans until a day leans on them. | For the layers below. |

Counts: 4 FIRM, 5 SOFT.

Items whose printed task or key changed: s06-E1 to s06-E20. Their key now prints on the new key-assessment.md, and the hand-written key block was removed from the packet. No stem changed.
For the layer above: (1) items.csv s06-E1 to E7 stems in the teacher's voice, for example s06-E1: "From the child's day 75 record and day 79 revision, find the line where the teller said where the move began, or the word passed or unknown." Do the same for E2 to E4 (how, why, when), E5 ("find the question the child asked for their own topic"), E6 ("find the follow-up question the child wrote") and E7 ("on the child's revised dated strip, check that the child's event sits by its date and that the earlier date comes first"). (2) s06.md held-back packet: change Memory M to the verified packet wording once each line is matched to its chapter. (3) s06.md day 79 exit row: change it to the items.csv X79 (finished claim), not the token on a picture.
For the layers below: d080.md and d081.md should print and lean on u06-3/blank-self-check-strip.md in place of u05-4's. d080.md should lean on u06-3/key-assessment.md. The gate lists both new pieces as orphans until then. The packet no longer carries a key block.

Checked:
- days.csv rows 79 to 81; check_min against the plan's sitting (30 minutes)
- exits X79 to X81b and E1 to E20 against items.csv
- days 79 and 81 minutes (35, 30)
- pieces against the plan (Odel, repairs, fresh cards against P81, written moves, packet against the E keys)
- E items: one ask each, new cases, keys credit every right answer the packet gives, no item given away
- the Oneida facts (1936 constitution, daily language and culture learning)
- the photograph limits (no identification, no speech or feelings)
- unitplan.py, plan.py, printday.py, keypages.py build and check; gate.py

Not checked: day files (d080.md opened only to confirm the self-check strip and the student page).

The read found 4 FIRM. Fixed and re-checked:
1. New key-assessment.md, its key-pages.csv row, and the keys built.
2. New blank-self-check-strip.md.
3. u06-3.md: X79 copied from data; stale section 11 points and the section 3 key reference fixed.
4. packet-assessment.md: teacher key block removed, pointer to the key page added.

Checks: unitplan.py PASS (u06-3.md); plan.py has no section-specific line; printday.py: every check item prints on its own day; keypages.py: 62 pages mapped, 0 lines; gate.py: 0 failing findings against the baseline and no "day changed upstream" line. Two new orphans are not blocking. Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-grade-2:6.3": {"courses/social-studies-grade-2/u06-3/blank-self-check-strip.md": "4de8a7047a8511e9", "courses/social-studies-grade-2/u06-3/blank-written-moves-day-81.md": "18d049ef2d1d514b", "courses/social-studies-grade-2/u06-3/cards-exits-79-81.md": "32ce06674d030a20", "courses/social-studies-grade-2/u06-3/cards-fresh-day-81.md": "9e83f73c9e4a437e", "courses/social-studies-grade-2/u06-3/cards-odel-day-79.md": "d48abfc18de52204", "courses/social-studies-grade-2/u06-3/cards-repairs-79.md": "daaf0ac0548fd7d0", "courses/social-studies-grade-2/u06-3/key-assessment.md": "2475a135b513fec8", "courses/social-studies-grade-2/u06-3/key-exits-79-81.md": "08df54dbd0bb6f53", "courses/social-studies-grade-2/u06-3/opener.md": "dfd13b6b078d1e14", "courses/social-studies-grade-2/u06-3/packet-assessment.md": "ae36319cc111bb58", "docs/courses/social-studies-grade-2/u06-3.md": "7349aa433e2a1be6"}} -->
