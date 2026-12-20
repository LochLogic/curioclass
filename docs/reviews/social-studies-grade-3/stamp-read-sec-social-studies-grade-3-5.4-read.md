STATUS: PASS
Line: section social-studies-grade-3 5.4

I read the section plan (docs/courses/social-studies-grade-3/u05-4.md) in full. I also read all six pieces: opener, cards-days100-103, cards-exits-100-104, key-exits-100-104, packet-day105 and key-day105. I checked them against s05.md, the days.csv rows 100 to 105, items.csv, handbacks.csv, sources.csv (U5E, U5G, U5I, U5J, U5K, U5P, U5Y, U5AJ and others), DEFAULTS.md, ENGINES.md, LESSON-DAY.md, UNIT-PLAN.md and the social studies lens. The plan's days, kinds, minutes, codes, exits, items, errors and hand-backs agree with the data. The keys match the items and read correctly (E100 to E104, M1 to M8, the P items checked by hand). Four FIRMs were found and fixed in my own files: a source contradiction in the plan, an exit stem that did not match its data row, a plan self-contradiction, and printed sentences over 15 words. Every FIRM in the day files is in the days report. Verdict: PASS after fixes.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/social-studies-grade-3/u05-4.md:13 (1c) | FIRM | content | The plan says "Samoset was an Abenaki sachem". The source (sources.csv U5K, Pilgrim Hall), the cards, the opener and the days all say "sagamore". The plan contradicted its own days. | Plan now says Abenaki sagamore from Maine, notes that days.csv and the unit plan say sachem, and says sachem is taught for Ousamequin. |
| u05-4.md:38 (E102) | FIRM | other | The plan quotes the exit stem as "a family's work harder?". items.csv has "this family's work harder? Name one job in your answer." Copies must match the data. | Plan stem replaced with the data stem word for word. |
| u05-4.md section 8 (Warm-up, day 103) | FIRM | handoff | Section 8 said the day 103 Warm-up practices "leader cards from 98 and the strip". Section 6 and handbacks.csv make that Warm-up the day 102 V repair (care and shelter). | Section 8 now reads: "the day 102 jobs by role, on a fresh Lund record (the leader cards from 98 return in Teach)". |
| cards-exits-100-104.md; cards-days100-103.md | FIRM | rule4 (stem rule) | Printed cards ran past the plan's 15-word limit: Ann's sentence (17), the signers list (16), Nell (18), the Mayflower route (26), the Compact label (19) and summary (18), the Mills line (20), the Pokanoket card (16). The Compact summary also differed from the student page. | Each was split or shortened to 15 words or fewer. The Compact summary now matches the d101 page word for word. The Bradford card now says "colonist and leader", as the leader card and plan T5.1 role require. No item stem or key changed. |
| u05-4.md:4 | SOFT (fixed) | other | The plan says made-up cards are printed "invented for practice". The cards print "made up, for practice". | Plan wording changed to "made up, for practice". |
| u05-4.md section 4 | SOFT (fixed) | other | Error L (all Native nations one history) is wrong answer M5b and errors.csv names day 103. The plan had no row for it. | An L row was added: it is repaired in the day 104 revisions through the day 103 cue, ten minutes. |
| opener.md (The Mayflower) | SOFT (fixed) | content | "About 102 passengers and crew" read as 102 in all. Source U5J says 102 passengers plus a crew. | Now "About 102 passengers sailed, with a crew besides." |
| u05-4.md section 3 E104 and field 11 | SOFT | other | The plan says E104's dates (1630, 1650, 1660) are avoided in all teaching. The d104 Town cards (P104d) use 1650 and 1654. The stem is data. | Not fixable in my files; see Data fixes. |

Counts: 4 FIRM (all fixed), 4 SOFT (3 fixed, 1 needs a data row).
Items whose printed task or key changed: none
Data fixes for the lead: optional. s05-P104d stem "What does the 1650 agreement show about 1654?" could change to "What does the 1640 agreement show about 1644?", with the answer unchanged. The Town cards in d104.md would then need 1640 and 1644 in the same pass. Today the page and the stem agree, so I left both.
For the layer above: (1) days.csv row 103 goal and s05.md "Samoset (an Abenaki sachem)" should read "sagamore", per sources.csv U5K ("an Abenaki sagamore from the island of Monhegan"). (2) days.csv row 100 maps "how they crossed" to s05-M3, which is Champlain's route. Nothing asks the Mayflower crossing except the Record card (P100a, "How:"). Map "how they crossed" to s05-P100a. These are weak links, not blocks.
For the layers below: see the days report (10 FIRM in the days, all fixed).
Checked / not checked:
- Checked: plan against s05, days.csv, items, wrongs, handbacks and sources. Keys by hand where they looked risky. Piece wording and sentence length. Packet against key-day105. Minutes add to 40 on every day. The one-adult arithmetic for each part.
- Not checked: images, art, and the CSVs' own internal consistency beyond the rows named. U5U was refused in an earlier read and is not used.
The read found 4 FIRM. Fixed and re-checked:
1. Plan 1c: sagamore, with the sachem note.
2. Plan E102: stem matched to the data.
3. Plan section 8: day 103 Warm-up corrected.
4. Cards and exit cards: sentences cut to 15 words or fewer, Compact summary aligned, Bradford "leader".
Also fixed: plan day 100 to 104 blocks now match the day edits (sort on the back of the page, who did not sign, fewer hands, the limit sentence, the bounded-band model, revise the scored records). The plan now has the L row, the "made up, for practice" wording, and the opener's 102 passengers.
Checks after fixes: clean (daycheck u05-4: 0 FAIL line(s); dayshape triage: no line for 5.4)

<!-- read-hashes {"section:social-studies-grade-3:5.4": {"courses/social-studies-grade-3/u05-4/cards-days100-103.md": "90a4f0a071cd1975", "courses/social-studies-grade-3/u05-4/cards-exits-100-104.md": "ec721ca367e980b8", "courses/social-studies-grade-3/u05-4/key-day105.md": "8eed653af3acc334", "courses/social-studies-grade-3/u05-4/key-exits-100-104.md": "e9adf88e454e19c3", "courses/social-studies-grade-3/u05-4/opener.md": "206aca15dfa8104b", "courses/social-studies-grade-3/u05-4/packet-day105.md": "c1d92cbc4a0c36a7", "docs/courses/social-studies-grade-3/u05-4.md": "b8ad2aa3b82852cc"}} -->
