# Retrofit reads wave 5 (2026-12-15)

Covered: ELA 1-2 u2, ELA 3 u2-3, ELA K u4 and its check days, math K u5-7, science 1 u3-4, science 2 u3-4, science 3 u3, science 4-5 u3-4, SS 1 u5-7, SS 2-3 u3-4, SS 4 u4-5.
252 reports: 249 PASS, 3 FAIL, all on item data only a CSV change clears: ELA 1 days 72-75 (s02-A53 look-fors), ELA 3 days 108-113 (s03-X109b/X110b check=exit), science 4 days 48-50 (d050 copied-exit; s03-P50 stems). About 130 FIRM fixed; ELA 1 unit 2 alone had 62 (33 one-adult: exits naming no work for the waiting class).
Patterns: "rotating six" exits still in unit plans (I4); U6 minute tables and days.csv labels from before the engines; one-adult hearing loads.

Open items below are for the lead (data) and the layers above; nothing here was changed.

## days-english-language-arts-grade-1-02-10: Data fixes for the lead

items.csv s02-A53 steps "a comma between sun and moon | a comma between moon and stars" -> "a comma between bell and rope | a comma between rope and pail" (FIRM). s02-A46 steps "a exclamation" -> "an exclamation" (SOFT).

## days-english-language-arts-grade-2-02-3: For the layer above

see section report (s02.md row 44, six heard against all 30).

## days-english-language-arts-grade-3-02-2: For the layer above

see section report (day 46 parched against fouled).

## days-english-language-arts-grade-3-03-8: Data fixes for the lead

s03-X109b and s03-X110b `check` practice to exit.

## days-english-language-arts-grade-3-03-9: Data fixes for the lead

s03-X116 answer (see section report).

## days-english-language-arts-kindergarten-04-4: Data fixes for the lead

items.csv s04-F134c stem (see the 4.4 section report).

## days-english-language-arts-kindergarten-04-6: Data fixes for the lead

days.csv row 143 goal (see the 4.6 section report).

## days-english-language-arts-kindergarten-04-7: Data fixes for the lead

as in the 4.7 section report, plus days.csv check_min row 151.

## days-english-language-arts-kindergarten-04-8: Data fixes for the lead

as in the 4.8 section report.

## days-math-kindergarten-05-1: For the layer above

docs/courses/math-kindergarten/s05.md:179 (U6 Days table, Timed parts column): lists pre-retrofit parts (Counting; Return and repair; Teaching first; Connected work; Centers). Replace each day's Timed parts with the engine parts in the section plan's `## Day N` block (e.g. day 88: 5 Warm-up; 8 Teach; 10 Together; 20 On your own; 9 Partners; 8 Exit ticket). Evidence: every day file and section plan in 5.1-5.4 already runs those parts; lesson.py and dayshape.py pass them.
Checks after fixes: clean

## days-math-kindergarten-05-2: For the layer above

docs/courses/math-kindergarten/s05.md:179 (U6 Days table, Timed parts column): lists pre-retrofit parts (Counting; Return and repair; Teaching first; Connected work; Centers). Replace each day's Timed parts with the engine parts in the section plan's `## Day N` block (e.g. day 88: 5 Warm-up; 8 Teach; 10 Together; 20 On your own; 9 Partners; 8 Exit ticket). Evidence: every day file and section plan in 5.1-5.4 already runs those parts; lesson.py and dayshape.py pass them.
Checks after fixes: clean

## days-math-kindergarten-05-3: For the layer above

docs/courses/math-kindergarten/s05.md:179 (U6 Days table, Timed parts column): lists pre-retrofit parts (Counting; Return and repair; Teaching first; Connected work; Centers). Replace each day's Timed parts with the engine parts in the section plan's `## Day N` block (e.g. day 88: 5 Warm-up; 8 Teach; 10 Together; 20 On your own; 9 Partners; 8 Exit ticket). Evidence: every day file and section plan in 5.1-5.4 already runs those parts; lesson.py and dayshape.py pass them.
Checks after fixes: clean

## days-math-kindergarten-05-4: For the layer above

docs/courses/math-kindergarten/s05.md:179 (U6 Days table, Timed parts column): lists pre-retrofit parts (Counting; Return and repair; Teaching first; Connected work; Centers). Replace each day's Timed parts with the engine parts in the section plan's `## Day N` block (e.g. day 88: 5 Warm-up; 8 Teach; 10 Together; 20 On your own; 9 Partners; 8 Exit ticket). Evidence: every day file and section plan in 5.1-5.4 already runs those parts; lesson.py and dayshape.py pass them.
Checks after fixes: clean

## days-math-kindergarten-06-1: For the layer above

docs/courses/math-kindergarten/s06.md:182 (U6 Days table, Timed parts column): same pre-retrofit parts (e.g. day 104 lists Retrieval, Hook, Counting, Model, Connected work, Counting centers). Replace with the section plan's engine parts (day 104: 5 Warm-up; 8 Teach; 12 Together; 2 + 20 On your own; 5 Partners; 8 Exit ticket).
- docs/courses/math-kindergarten/s06.md:148 (U3 Exit questions): spoken asks and some keys differ from the items.csv stems the days print: X104, X106a (ask and key), X106b, X108, X110b, X111, X112, X113 (ask and key), X117a, X117b, X118 (e.g. U3 X104 'Show how many bells are here.' vs items.csv 'Mark your count of the bells.'). Align U3 to items.csv, which the days and exits use.
Checks after fixes: clean

## days-math-kindergarten-06-2: For the layer above

docs/courses/math-kindergarten/s06.md:182 (U6 Days table, Timed parts column): same pre-retrofit parts (e.g. day 104 lists Retrieval, Hook, Counting, Model, Connected work, Counting centers). Replace with the section plan's engine parts (day 104: 5 Warm-up; 8 Teach; 12 Together; 2 + 20 On your own; 5 Partners; 8 Exit ticket).
- docs/courses/math-kindergarten/s06.md:148 (U3 Exit questions): spoken asks and some keys differ from the items.csv stems the days print: X104, X106a (ask and key), X106b, X108, X110b, X111, X112, X113 (ask and key), X117a, X117b, X118 (e.g. U3 X104 'Show how many bells are here.' vs items.csv 'Mark your count of the bells.'). Align U3 to items.csv, which the days and exits use.
Checks after fixes: clean

## days-math-kindergarten-06-3: For the layer above

docs/courses/math-kindergarten/s06.md:182 (U6 Days table, Timed parts column): same pre-retrofit parts (e.g. day 104 lists Retrieval, Hook, Counting, Model, Connected work, Counting centers). Replace with the section plan's engine parts (day 104: 5 Warm-up; 8 Teach; 12 Together; 2 + 20 On your own; 5 Partners; 8 Exit ticket).
- docs/courses/math-kindergarten/s06.md:148 (U3 Exit questions): spoken asks and some keys differ from the items.csv stems the days print: X104, X106a (ask and key), X106b, X108, X110b, X111, X112, X113 (ask and key), X117a, X117b, X118 (e.g. U3 X104 'Show how many bells are here.' vs items.csv 'Mark your count of the bells.'). Align U3 to items.csv, which the days and exits use.
Checks after fixes: clean

## days-math-kindergarten-06-4: For the layer above

docs/courses/math-kindergarten/s06.md:182 (U6 Days table, Timed parts column): same pre-retrofit parts (e.g. day 104 lists Retrieval, Hook, Counting, Model, Connected work, Counting centers). Replace with the section plan's engine parts (day 104: 5 Warm-up; 8 Teach; 12 Together; 2 + 20 On your own; 5 Partners; 8 Exit ticket).
- docs/courses/math-kindergarten/s06.md:148 (U3 Exit questions): spoken asks and some keys differ from the items.csv stems the days print: X104, X106a (ask and key), X106b, X108, X110b, X111, X112, X113 (ask and key), X117a, X117b, X118 (e.g. U3 X104 'Show how many bells are here.' vs items.csv 'Mark your count of the bells.'). Align U3 to items.csv, which the days and exits use.
Checks after fixes: clean

## days-math-kindergarten-07-4: Data fixes for the lead

optional (SOFT): items.csv s07-X130b steps, as in the section report.

## days-science-grade-1-03-1: Data fixes for the lead

days.csv day 26 `opens` (rabbit -> pig photographs): see sec-science-grade-1-03-1.md.

## days-science-grade-1-03-1: For the layer above

see sec-science-grade-1-03-1.md (s03 U3 rotating six; s03 U6 minute split).

## days-science-grade-1-04-1: For the layer above

see sec-science-grade-1-04-1.md (s04 field 4 retrieval order; s04 field 5 rotating six).

## days-science-grade-1-04-2: For the layer above

see sec-science-grade-1-04-2.md (s04 field 5 turn split).

## days-science-grade-2-03-1: For the layer above

1. DEFAULTS.md "The day shape" line says Understanding and Application days have "On your own at least 8 min"; ENGINES.md (investigation, each day IW 10%) and `dayshape.py shape` say at least 4 of 40. Change DEFAULTS to "at least 4 min a day and 20% across the run", or change the engine row; d030 has 7.
2. s03 field 4 retrieval table, day 27 says "After the hook, take five minutes"; ENGINES I1 opens the block with the Warm-up, and d027 runs retrieval first with the damp hat in view. Change "After the hook" to "In the opening Warm-up, with the hat in view".

## days-science-grade-2-03-2: For the layer above

s03 field 5 day 36 last-group record time (see section report).

## days-science-grade-2-04-1: Data fixes for the lead

days.csv day 39 `exit`: "s04-X39: two cards, five toy train cars in a row then a curving line, and a bread slice then toast; say which change can go back and how you know (invented for practice)" disagrees with items.csv s04-X39 (train only, "Say what tells you the curving line is made of the same pieces"), which the day prints. Change the days.csv exit to "s04-X39: a card of five toy train cars in a straight row, then the same cars in a curving line; say what tells you the curving line is made of the same pieces (invented for practice)". Keep toast out of X39: it is the day 47 retry case (s04-X47c, s04-X47d).

## days-science-grade-2-04-1: For the layer above

1. s04 field 6 error register lists A to E; errors.csv stretch 4 has F ("A piece's shape does not decide its use", source "unit plan field 6"), and wrongs.csv s04-X40b and u04-1 days 40 and 41 use it. Add the row F to field 6: "A piece's shape does not decide its use. | Shape and job are disconnected. Repair by trying a flat and a round piece as a floor. | Anticipated, from memory."
2. s04 field 5, "Section 4.1 closes on day 42 with a three-minute exit, using unseen, unlabelled, out-of-order puddle photographs ... Order the pictures", disagrees with days.csv and items.csv s04-X42 (rain bucket, three cards in order, touch the two). Either rewrite the field 5 paragraph to the days.csv exit, or move the data to the ordering task (the better transfer).
3. s04 field 5 goal map, day 39 row "Compares a train rearranged into a curve with a slice of toast" disagrees with items.csv s04-X39; change it to "Says what shows the curving train is made of the same cars".
4. s04 field 4, day 39: "After the hook, use five minutes"; ENGINES I1 puts the Warm-up first and d039 does. Change to "In the opening Warm-up".

## days-science-grade-2-04-2: For the layer above

s04 field 5 day 46 record time (see section report).

## days-science-grade-3-03-4: Data fixes for the lead

days.csv day 54 exit text, as in sec-science-grade-3-03-4.md.

## days-science-grade-3-03-4: For the layer above

s03.md day 53 minutes, as in sec-science-grade-3-03-4.md.

## days-science-grade-4-03-3: Data fixes for the lead

s03-P50-encode stem: "Use 1 black and 0 white, top first. Encode vertical black-black-white." becomes "Black is 1 and white is 0. Read top first. Encode vertical black-black-white." Answer stays 110.
- s03-P50-decode stem: "Use 1 black and 0 white, top first. Decode vertical 001." becomes "Black is 1 and white is 0. Read top first. Decode vertical 001." Answer stays white-white-black.

## days-science-grade-5-03-1: For the layer above

days.csv `note` cells for days 45 to 81 and the s03/s04 field 5 minute rows still carry the pre-engine part lists (for example day 45 "Parts: 7 min Opening; 6 min Teaching first ..."); ENGINES.md puts how a day runs in the section plan, so the data job should drop or re-time those `Parts:` phrases so they stop contradicting the engine plans. Not a fault of these pages.

## days-science-grade-5-03-2: For the layer above

days.csv `note` cells for days 45 to 81 and the s03/s04 field 5 minute rows still carry the pre-engine part lists (for example day 45 "Parts: 7 min Opening; 6 min Teaching first ..."); ENGINES.md puts how a day runs in the section plan, so the data job should drop or re-time those `Parts:` phrases so they stop contradicting the engine plans. Not a fault of these pages.

## days-science-grade-5-03-3: For the layer above

days.csv `note` cells for days 45 to 81 and the s03/s04 field 5 minute rows still carry the pre-engine part lists (for example day 45 "Parts: 7 min Opening; 6 min Teaching first ..."); ENGINES.md puts how a day runs in the section plan, so the data job should drop or re-time those `Parts:` phrases so they stop contradicting the engine plans. Not a fault of these pages.

## days-science-grade-5-03-4: For the layer above

days.csv `note` cells for days 45 to 81 and the s03/s04 field 5 minute rows still carry the pre-engine part lists (for example day 45 "Parts: 7 min Opening; 6 min Teaching first ..."); ENGINES.md puts how a day runs in the section plan, so the data job should drop or re-time those `Parts:` phrases so they stop contradicting the engine plans. Not a fault of these pages.

## days-science-grade-5-03-5: For the layer above

days.csv `note` cells for days 45 to 81 and the s03/s04 field 5 minute rows still carry the pre-engine part lists (for example day 45 "Parts: 7 min Opening; 6 min Teaching first ..."); ENGINES.md puts how a day runs in the section plan, so the data job should drop or re-time those `Parts:` phrases so they stop contradicting the engine plans. Not a fault of these pages.

## days-science-grade-5-04-1: For the layer above

days.csv `note` cells for days 45 to 81 and the s03/s04 field 5 minute rows still carry the pre-engine part lists (for example day 45 "Parts: 7 min Opening; 6 min Teaching first ..."); ENGINES.md puts how a day runs in the section plan, so the data job should drop or re-time those `Parts:` phrases so they stop contradicting the engine plans. Not a fault of these pages. Also: s04 field 7 gives day 81 "fresh retry 20", but days.csv day 81 gives "15 min Fresh retry; 5 min Earlier Earth review". Field 7 should read "fresh retry 15, earlier Earth review 5" to match days.csv.

## days-science-grade-5-04-2: Data fixes for the lead

s04-X69 stem: change "A shadow is 16 cm eastward, then 30 cm northeastward." to "A shadow is 16 cm northeastward, then 30 cm eastward." (s04 field 5, day 69). The unit's sites are northern, and there an afternoon shadow turns clockwise (north, northeast, east) as it lengthens, so the data's east-then-northeast order can't happen. Then copy the stem into u04-2.md E69.

## days-science-grade-5-04-2: For the layer above

days.csv `note` cells for days 45 to 81 and the s03/s04 field 5 minute rows still carry the pre-engine part lists (for example day 45 "Parts: 7 min Opening; 6 min Teaching first ..."); ENGINES.md puts how a day runs in the section plan, so the data job should drop or re-time those `Parts:` phrases so they stop contradicting the engine plans. Not a fault of these pages. Also: s04 field 7 gives day 81 "fresh retry 20", but days.csv day 81 gives "15 min Fresh retry; 5 min Earlier Earth review". Field 7 should read "fresh retry 15, earlier Earth review 5" to match days.csv.

## days-science-grade-5-04-3: For the layer above

days.csv `note` cells for days 45 to 81 and the s03/s04 field 5 minute rows still carry the pre-engine part lists (for example day 45 "Parts: 7 min Opening; 6 min Teaching first ..."); ENGINES.md puts how a day runs in the section plan, so the data job should drop or re-time those `Parts:` phrases so they stop contradicting the engine plans. Not a fault of these pages. Also: s04 field 7 gives day 81 "fresh retry 20", but days.csv day 81 gives "15 min Fresh retry; 5 min Earlier Earth review". Field 7 should read "fresh retry 15, earlier Earth review 5" to match days.csv.

## days-science-grade-5-04-4: For the layer above

days.csv `note` cells for days 45 to 81 and the s03/s04 field 5 minute rows still carry the pre-engine part lists (for example day 45 "Parts: 7 min Opening; 6 min Teaching first ..."); ENGINES.md puts how a day runs in the section plan, so the data job should drop or re-time those `Parts:` phrases so they stop contradicting the engine plans. Not a fault of these pages. Also: s04 field 7 gives day 81 "fresh retry 20", but days.csv day 81 gives "15 min Fresh retry; 5 min Earlier Earth review". Field 7 should read "fresh retry 15, earlier Earth review 5" to match days.csv.

## days-science-grade-5-04-5: Data fixes for the lead

s04-Q2 stem: append "Argue for one meaning of down at P and Q. Explain why each record you reject cannot show it." (s04 field 5 asks "Which records independently support ..., and how does a revised model explain them?"). After that, delete the matching added line on the d080 student page.

## days-science-grade-5-04-5: For the layer above

days.csv `note` cells for days 45 to 81 and the s03/s04 field 5 minute rows still carry the pre-engine part lists (for example day 45 "Parts: 7 min Opening; 6 min Teaching first ..."); ENGINES.md puts how a day runs in the section plan, so the data job should drop or re-time those `Parts:` phrases so they stop contradicting the engine plans. Not a fault of these pages. Also: s04 field 7 gives day 81 "fresh retry 20", but days.csv day 81 gives "15 min Fresh retry; 5 min Earlier Earth review". Field 7 should read "fresh retry 15, earlier Earth review 5" to match days.csv.

## days-social-studies-grade-1-05-3: For the layer above

see sec-social-studies-grade-1-05-3.md (marking minutes, parallel responses).

## days-social-studies-grade-1-06-4: For the layer above

see sec-social-studies-grade-1-06-4.md (marking minutes).

## days-social-studies-grade-1-07-2: For the layer above

s07.md field 4: the day 72 two-sides sort "during the day's first teaching minutes" should be "during On your own", as the section plan and day 72 run it (ENGINES.md, flexible small group).

## days-social-studies-grade-1-07-4: Data fixes for the lead

days.csv day 78 `note`: "with five further writing minutes for revision before scoring" to "with five further writing minutes for revision; the local claim is practice and not scored (item 6 is scored on the day 79 packet)" (s07.md field 5 says day 78 local writing is never scored).

## days-social-studies-grade-1-07-4: For the layer above

the day 78 note above.

## days-social-studies-grade-3-03-5: Data fixes for the lead

items.csv s03-P66e: check practice to exit; days.csv day 66 shows: "Close the savings plan: final tally against the goal = s03-P66e s03-Q9 s03-Q9b s03-Q9c".
- items.csv s03-F68a to s03-F68k: check practice to exit; days.csv day 68 shows: "Respond to the end-of-unit assessment = s03-F68a s03-F68b s03-F68c s03-F68d s03-F68e s03-F68f s03-F68g s03-F68h s03-F68i s03-F68j s03-F68k" (or blank, as day 89 is, if Q1 to Q8 must stay named).

## days-social-studies-grade-4-04-5: For the layer above

s04 section 7 and days.csv 78: Q1 and Q2 hold seven written components in 10 minutes (about 86 s each); evidence only, untested, no change required now.

## days-social-studies-grade-4-05-6: For the layer above

s05 section 7 and days.csv 102: Q4 and Q5 hold two written parts in 2 minutes each; evidence only, untested, no change required now.

## sec-english-language-arts-grade-1-02-10: Data fixes for the lead

items.csv s02-A53 steps "a comma between sun and moon | a comma between moon and stars" -> "a comma between bell and rope | a comma between rope and pail"; s02-A46 steps "has the parts a exclamation needs" -> "has the parts an exclamation needs".

## sec-english-language-arts-grade-1-02-10: For the layer above

1) s02.md U3 day 74 SL.1.4 gives 36 s a child to read the poem and describe scene, idea and feeling (18 of 24 minutes); a grade 1 reading of a four-line poem alone takes about that, so consider 24 minutes for SL.1.4 plus SL.1.6 with two rotations. (2) s02.md fresh response card (line 170) says "hear a rotating group of six reasons"; ENGINES.md K1 exits ask a move every child shows, not the rotating six; day 75 hears all 30, so the unit plan line should say so.

## sec-english-language-arts-grade-1-02-3: For the layer above

s02.md U3 exit table, row 45, names a Fox card; items.csv s02-X45 is the Ben card ("Ben hums. Ben naps. Ben digs."). Change the U3 row to the Ben card.

## sec-english-language-arts-grade-1-02-7: Data fixes for the lead

items.csv s02-X62b answer: drop ' or "The moon is bright."' so it reads 'A finished sentence such as "The moon reflects sunlight."' (SOFT; the cards piece line 54 would then follow on the next build).

## sec-english-language-arts-grade-2-02-1: For the layer above

s02.md "Daily exit tickets" rows 35 and 37 describe older cards (a picture choice with "Her knowledge helped other people study fossils"; trace/record/recorder) while days.csv `shows` and items.csv carry s02-X35 (write a question the card answers) and s02-X37 (sorter). Change those two rows to quote items.csv s02-X35 and s02-X37 word for word (the goal map rows 35 and 37 already agree with the items).

## sec-english-language-arts-grade-2-02-3: For the layer above

s02.md "Daily exit tickets" row 44 says only "the rotating six then read the passage twice"; the section hears all 30 (s02-X44 is RF.2.4b, spoken), now in 28 min. If the owner wants the six, the row stands and the day can shrink; as written the plan tests more than the row asks, which fits the minutes after the re-time.

## sec-english-language-arts-grade-2-02-9: Data fixes for the lead

items.csv row s02-A38, stem column: from "Write a sentence about Jo acting alone, using herself, in a sentence that is not about drawing." to "Write a sentence about Jo acting alone, using a word ending in self that points back to Jo, in a sentence that is not about drawing." (lesson.py FAILs d069 until this is made.)

## sec-english-language-arts-grade-3-02-1: Data fixes for the lead

skills-sequence.csv days 40 to 42 against items.csv s02-P40-82, P40-83, P41-82, P42-82: make them agree (either restore the sequence words in items.csv or record the swaps in skills-sequence.csv with a note that they keep the day 45/46 check words cold).

## sec-english-language-arts-grade-3-02-2: For the layer above

s02.md day 46 L.3.4a row tests parched with "Latona was parched and pleaded for a drink", but parched is a taught word on day 41 (field 2 word list), so the item would not be a cold context-clue test; items.csv s02-A11 and the section use fouled instead. Change the s02.md row to fouled ("The workers fouled the pool. They stirred up the mud, and the water was no longer clean.") to match the data.

## sec-english-language-arts-grade-3-02-3: Data fixes for the lead

skills-sequence.csv day 48 exit_spell permission against items.csv s02-P48-83 admission (same kind as the section 2.1 data fix).

## sec-english-language-arts-grade-3-02-5: Data fixes for the lead

skills-sequence.csv days 54 to 56 Together, dictation and exit words (payment, shipment, pavement, curious, enormous) against items.csv s02-P54-82, P55-82/83, P56-82, which hold these words back for the day 60 spelling portfolio; make the CSVs agree.

## sec-english-language-arts-grade-3-02-6: Data fixes for the lead

skills-sequence.csv days 56 to 59 dictation and exit words (curious, enormous, payment) against items.csv s02-P56-82 to P59-83, as in section 2.5.

## sec-english-language-arts-grade-3-02-6: For the layer above

the frog book (g3-u2-06) page 12 says the leaf tip "keeps a steady flow of water running over" the grainy Cochran frog's eggs; this read did not find it in the cited sources and it feeds A46v2 and E59. Worth a fact check against the grainy Cochran account before the text is final.

## sec-english-language-arts-grade-3-02-7: Data fixes for the lead

skills-sequence.csv days 62 to 64 (sitting, hoping) against items.csv s02-P62-82 (patting), P63-82 (wiping), P64-83 (nodding), which keep the portfolio words cold; make the CSVs agree.

## sec-english-language-arts-grade-3-02-8: Data fixes for the lead

skills-sequence.csv day 69 (berries; "I tried the berries.") against items.csv s02-P69-82 (stories; "We tried to sing."); make the CSVs agree.

## sec-english-language-arts-grade-3-02-8: For the layer above

s02.md Panel D reads "sheds layers of skin in its burrow" and "breeds in temporary pools"; the printed sheet and this plan read "in its burrow, a hole in the ground" and "temporary water". Align s02.md with the sheet, or tell the section to follow s02.md. Field 11's own plan points for the lead (practice-clip windows, four notes a child on day 72) are still open.

## sec-english-language-arts-grade-3-02-9: Data fixes for the lead

skills-sequence.csv day 73 dictation (slowly) against items.csv s02-P73-82 (safely); make them agree.

## sec-english-language-arts-grade-3-02-9: For the layer above

s02.md's day 75 L.3.2e row keys "The frog was hopping beside the sparkling pond", while s02.md field 5 says hop and hopping belong to the scored portfolio only and never appear on these cards, and items.csv s02-A102 uses "The beetle was running beside the sparkling pond." Change the s02.md row and the field 5 dictation sentence to the beetle sentence.

## sec-english-language-arts-grade-3-03-7: For the layer above

1) s03.md, day 106 timing line and the RF.3.3d row: move the four-word reading from "silent verification 10" to the Skills block's own-reading minutes; evidence: 30 x 20 s = 600 s, the whole 10-minute slot, with no time to call and seat each child. (2) s03.md 106 rows RF.3.3d and L.3.2e say the four words (said, does, were, their) were "met in the 105 word check" and that the 105 word work held said, because, sitting, smiled, cries, happiness; items.csv s03-P105-1 dictates since, running, hoped, tries, sadness, many and s03-P105-5 reads once, other, many, any. Either the unit rows or s03-P105-1 and P105-5 change (owner call), so the 106 audit scores words the class practiced on 105.

## sec-english-language-arts-grade-3-03-8: Data fixes for the lead

items.csv s03-X109b and s03-X110b: `check` practice to exit (as s03-X117b and s03-X118b are), or give each Exit box its own strip. lesson.py's copied-exit gate fails d109 and d110 because each exit shares its invented strip with a "practice" row; the days and plan are right.

## sec-english-language-arts-grade-3-03-9: Data fixes for the lead

items.csv s03-X116 answer to two sentences: "First Wren opens the drawer. Then Orin counts the pencils at the window, and at last Wren moves the last pencil."

## sec-english-language-arts-grade-3-03-9: For the layer above

s03.md field 5, G112 paragraph ("On 112, title a comparison note 'a place for everyone' ... 'The thoughtful partners choose seats. They speak quietly.'") no longer matches items.csv s03-P112-6 to P112-9 (Partners at the Round Table; the partner sentences) or its own 115 rows (fresh lines); align the paragraph to the rows.

## sec-english-language-arts-kindergarten-04-2: Data fixes for the lead

wrongs.csv s04-C1a "says Both are by a tree": error A to blank, note "a true likeness of place, not of what happens" (optional, SOFT).

## sec-english-language-arts-kindergarten-04-4: Data fixes for the lead

items.csv s04-F134c stem: 'Say: "it." Then say: "Put /s/ in front of it."' so the printed stem carries the fix the day now gives aloud.

## sec-english-language-arts-kindergarten-04-4: For the layer above

docs/courses/english-language-arts-kindergarten/s04.md:178 (field 5, F3) says "Add /s/ before it", the same ambiguity; say the word "it" first.
- docs/courses/english-language-arts-kindergarten/s04.md:358 (U3 row 134) names a neighbor-planting card; the section's X134 uses the Wen card. Align the row.

## sec-english-language-arts-kindergarten-04-5: For the layer above

docs/courses/english-language-arts-kindergarten/s04.md:362 (U3 row 139) names page 3; X139v2 uses page 7, which docs/courses/english-language-arts-kindergarten/s04.md:368 (row 147) also uses. Pick one page for each day.

## sec-english-language-arts-kindergarten-04-6: Data fixes for the lead

days.csv row 143 goal "Discuss the card through several exchanges" to "Discuss the two first pages through several exchanges" (D1 uses 01b page 1 and 03 page 1, no card).

## sec-english-language-arts-kindergarten-04-6: For the layer above

docs/courses/english-language-arts-kindergarten/s04.md:365 (U3 row 144) names the bench card; X144 uses wind chimes. Align.
- texts/gk-u4-tcw.md numbers its verses 1 to 4, 23, 24, 25; renumber 5 to 7 and update cites in u04-6 and u04-7.

## sec-english-language-arts-kindergarten-04-7: Data fixes for the lead

items.csv s04-X149F option one "Tess was absent from the shed" to "Tess was not in the shed" (SOFT; key unchanged).
- days.csv check_min rows 148 and 150 to match the day parts (see above).

## sec-english-language-arts-kindergarten-04-7: For the layer above

docs/courses/english-language-arts-kindergarten/s04.md:362 and docs/courses/english-language-arts-kindergarten/s04.md:368: U3 rows 139 and 147 both use Planting Together page 7.
- s04.md register: no letter for painted-over words; if one is wanted, it needs a letter unit 2 does not use.
- texts/gk-u4-tcw.md verse numbering (as in the 4.6 report).

## sec-english-language-arts-kindergarten-04-8: Data fixes for the lead

wrongs.csv s04-T152dv2 "points to the woman planting alone": Y to U (optional).
- days.csv check_min rows 155 and 157 to match the day parts.

## sec-english-language-arts-kindergarten-04-8: For the layer above

docs/courses/english-language-arts-kindergarten/s04.md:371 (U3 row 157) reuses Planting Together page 8, already X135v2's reserved page.

## sec-math-kindergarten-05-1: For the layer above

docs/courses/math-kindergarten/s05.md:179 (U6 Days table, Timed parts column): lists pre-retrofit parts (Counting; Return and repair; Teaching first; Connected work; Centers). Replace each day's Timed parts with the engine parts in the section plan's `## Day N` block (e.g. day 88: 5 Warm-up; 8 Teach; 10 Together; 20 On your own; 9 Partners; 8 Exit ticket). Evidence: every day file and section plan in 5.1-5.4 already runs those parts; lesson.py and dayshape.py pass them.

## sec-math-kindergarten-05-2: For the layer above

docs/courses/math-kindergarten/s05.md:179 (U6 Days table, Timed parts column): lists pre-retrofit parts (Counting; Return and repair; Teaching first; Connected work; Centers). Replace each day's Timed parts with the engine parts in the section plan's `## Day N` block (e.g. day 88: 5 Warm-up; 8 Teach; 10 Together; 20 On your own; 9 Partners; 8 Exit ticket). Evidence: every day file and section plan in 5.1-5.4 already runs those parts; lesson.py and dayshape.py pass them.

## sec-math-kindergarten-05-3: For the layer above

docs/courses/math-kindergarten/s05.md:179 (U6 Days table, Timed parts column): lists pre-retrofit parts (Counting; Return and repair; Teaching first; Connected work; Centers). Replace each day's Timed parts with the engine parts in the section plan's `## Day N` block (e.g. day 88: 5 Warm-up; 8 Teach; 10 Together; 20 On your own; 9 Partners; 8 Exit ticket). Evidence: every day file and section plan in 5.1-5.4 already runs those parts; lesson.py and dayshape.py pass them.

## sec-math-kindergarten-05-4: For the layer above

docs/courses/math-kindergarten/s05.md:179 (U6 Days table, Timed parts column): lists pre-retrofit parts (Counting; Return and repair; Teaching first; Connected work; Centers). Replace each day's Timed parts with the engine parts in the section plan's `## Day N` block (e.g. day 88: 5 Warm-up; 8 Teach; 10 Together; 20 On your own; 9 Partners; 8 Exit ticket). Evidence: every day file and section plan in 5.1-5.4 already runs those parts; lesson.py and dayshape.py pass them.

## sec-math-kindergarten-06-1: For the layer above

docs/courses/math-kindergarten/s06.md:182 (U6 Days table, Timed parts column): same pre-retrofit parts (e.g. day 104 lists Retrieval, Hook, Counting, Model, Connected work, Counting centers). Replace with the section plan's engine parts (day 104: 5 Warm-up; 8 Teach; 12 Together; 2 + 20 On your own; 5 Partners; 8 Exit ticket).
- docs/courses/math-kindergarten/s06.md:148 (U3 Exit questions): spoken asks and some keys differ from the items.csv stems the days print: X104, X106a (ask and key), X106b, X108, X110b, X111, X112, X113 (ask and key), X117a, X117b, X118 (e.g. U3 X104 'Show how many bells are here.' vs items.csv 'Mark your count of the bells.'). Align U3 to items.csv, which the days and exits use.

## sec-math-kindergarten-06-2: For the layer above

docs/courses/math-kindergarten/s06.md:182 (U6 Days table, Timed parts column): same pre-retrofit parts (e.g. day 104 lists Retrieval, Hook, Counting, Model, Connected work, Counting centers). Replace with the section plan's engine parts (day 104: 5 Warm-up; 8 Teach; 12 Together; 2 + 20 On your own; 5 Partners; 8 Exit ticket).
- docs/courses/math-kindergarten/s06.md:148 (U3 Exit questions): spoken asks and some keys differ from the items.csv stems the days print: X104, X106a (ask and key), X106b, X108, X110b, X111, X112, X113 (ask and key), X117a, X117b, X118 (e.g. U3 X104 'Show how many bells are here.' vs items.csv 'Mark your count of the bells.'). Align U3 to items.csv, which the days and exits use.

## sec-math-kindergarten-06-3: For the layer above

docs/courses/math-kindergarten/s06.md:182 (U6 Days table, Timed parts column): same pre-retrofit parts (e.g. day 104 lists Retrieval, Hook, Counting, Model, Connected work, Counting centers). Replace with the section plan's engine parts (day 104: 5 Warm-up; 8 Teach; 12 Together; 2 + 20 On your own; 5 Partners; 8 Exit ticket).
- docs/courses/math-kindergarten/s06.md:148 (U3 Exit questions): spoken asks and some keys differ from the items.csv stems the days print: X104, X106a (ask and key), X106b, X108, X110b, X111, X112, X113 (ask and key), X117a, X117b, X118 (e.g. U3 X104 'Show how many bells are here.' vs items.csv 'Mark your count of the bells.'). Align U3 to items.csv, which the days and exits use.

## sec-math-kindergarten-06-4: For the layer above

docs/courses/math-kindergarten/s06.md:182 (U6 Days table, Timed parts column): same pre-retrofit parts (e.g. day 104 lists Retrieval, Hook, Counting, Model, Connected work, Counting centers). Replace with the section plan's engine parts (day 104: 5 Warm-up; 8 Teach; 12 Together; 2 + 20 On your own; 5 Partners; 8 Exit ticket).
- docs/courses/math-kindergarten/s06.md:148 (U3 Exit questions): spoken asks and some keys differ from the items.csv stems the days print: X104, X106a (ask and key), X106b, X108, X110b, X111, X112, X113 (ask and key), X117a, X117b, X118 (e.g. U3 X104 'Show how many bells are here.' vs items.csv 'Mark your count of the bells.'). Align U3 to items.csv, which the days and exits use.

## sec-math-kindergarten-07-4: Data fixes for the lead

optional (SOFT): items.csv s07-X130b `steps` add "Next to or beside is also true of the picture; record it descriptively, not as E."

## sec-math-kindergarten-07-4: For the layer above

s07.md field 5 "Collect once": F3 (22 teacher minutes a day, days 122 to 126) and the final conferences (20 minutes, days 131 to 133) take every On your own minute on those days, so the engine's flexible small group from the last exit cannot run there. Suggested line: "On collection days the small group is the Warm-up repair; other needs wait for the next free On your own." Evidence: day arithmetic above and in the 7.1 to 7.3 reports. Advisory, not a fault.

## sec-science-grade-1-03-1: Data fixes for the lead

days.csv day 26, column `opens`: "Launch: the teacher tells the unfamiliar task aloud, an oak family and a rabbit family, invented for practice" -> "Launch: the teacher tells the unfamiliar task aloud: an oak family, invented for practice, and a pig family in real photographs". Evidence: s03 field 5 (P26, three real credited photographs), field 10 photograph source record, plan line 23, cards-day26, s03-E26g to s03-E26l stems; no rabbit appears anywhere in the unit.

## sec-science-grade-1-03-1: For the layer above

s03.md U3, "Every child marks a picture on paper; hear reasons from about six rotating children." contradicts ENGINES.md ("A heard six is not every child ... does not meet I4"). Change to "Every child marks a picture on paper with the pointers; the teacher scans every layout and checks all 30 after class." The days already do this.
- s03.md U6, "Days 23 to 25 use 30 minutes: 4 to open, 15 to investigate, 5 to revise, 3 for the exit and 3 to clean. Day 22 uses 35: 3 for the hook, 3 for retrieval, 16 for investigation ..." predates the engines (day 23 now has a 4-minute exit and a 4-minute Share; day 22 a 3-minute Warm-up before the hook). Change to "Minutes by part are in the section plan's Day blocks (ENGINES.md)."

## sec-science-grade-1-04-1: For the layer above

s04.md field 4, day 28 retrieval: "After the hook, allow three minutes" conflicts with I1 (the block opens with a Warm-up). The day runs the cart and tower retrieval as the opening Warm-up, then the hook. Change "After the hook, allow three minutes" to "In the opening Warm-up, before the hook, allow three minutes".
- s04.md field 5, "Daily evidence and exits": "All children mark pictures while the teacher reads; hear a rotating group of about six reasons." contradicts ENGINES.md ("A heard six is not every child"). Change to "All children show a choice and a gesture on cue; the teacher scans every row."

## sec-science-grade-1-04-2: For the layer above

s04.md field 5, "Collection, day 33": "During each turn, use about 30 seconds for planning, 45 for shared comparisons and five 15-second individual reasons" adds to 150 s and leaves out the requested-records step the same paragraph requires. Change to "30 seconds to agree the plans, 45 for live comparisons, 30 for requested records of the other case, five 12-second reasons and 15 to change: 180 seconds".

## sec-science-grade-2-03-1: For the layer above

see the days report (DEFAULTS floor; s03 field 4 "After the hook").

## sec-science-grade-2-03-2: For the layer above

s03 field 5, day 36: the last of six groups has about 4 minutes ("The last group completes its chart during the final five minutes alongside its hat drawing") for the record the first group finishes over about 20; give the last group the hat-again minutes and let early groups draw the hat while waiting, or let every child fill the water and sort boxes before the windows. SOFT.

## sec-science-grade-2-04-1: Data fixes for the lead

see the days report (days.csv day 39 exit).

## sec-science-grade-2-04-1: For the layer above

see the days report (s04 field 6 F; s04 field 5 section 4.1 exit; goal map day 39; retrieval "After the hook").

## sec-science-grade-2-04-2: For the layer above

s04 field 5 day 46: the bus children get 5 minutes plus sketching time to finish the build record, the rocket children 14 on day 45; consider moving 5 of day 46's argument minutes or noting the difference. SOFT.

## sec-science-grade-3-03-4: Data fixes for the lead

data/plans/science-grade-3/days.csv day 54, column exit: "s03-X54: cress, a crow and two pumpkin photographs" to "s03-X54: bean seedlings, a dog and two sunflower photographs" (items.csv s03-X54, s03.md goal map day 54 and u03-4.md field 3 all name bean, dog and sunflower; cress, crow and pumpkin is the practice card s03-P54-7).

## sec-science-grade-3-03-4: For the layer above

s03.md field 5, transfer portfolio: "after five minutes of consensus-model work, children independently make three ten-minute records. Five weather minutes, two care minutes and three cleanup minutes complete 45" leaves no minute for the exit ticket every engine day now ends with (I4); day 53 takes 3 minutes from record 3. Change to "records of ten, ten and seven minutes, then a three-minute exit (s03-X53) on one record", or move the exit's minutes from elsewhere.

## sec-science-grade-4-03-1: For the layer above

s03.md U6 rows for days 42 to 44 still give the pre-engine splits (day 42 "Cork hook 10 minutes"; day 43 "Older-row response ... 15 minutes", "Water comparison, 20 minutes") and days.csv opens/opens_min carry the same names. The section plan's engine parts (day 42: Warm-up 5, Launch 4, Together 6, Together 12; day 43: ruler in Warm-up, drum and sketch responses as the small group inside On your own) keep the substance. Change: re-time the U6 rows to the engine parts, or add a U6 line saying the section plan holds part minutes.

## sec-science-grade-4-03-2: Data fixes for the lead

optional (SOFT): s03-P46-features answer reordered as above, with matching card letters.

## sec-science-grade-4-03-3: Data fixes for the lead

s03-P50-encode and s03-P50-decode stems (see days-science-grade-4-03-3.md)

## sec-science-grade-4-04-1: For the layer above

days.csv day 59 note "Budget: 15 minutes erosion response, 20 minutes comparison planning, 5 minutes adult freezer setup and 5 minutes cleanup" leaves no Warm-up, which I1 requires. The plan takes the Warm-up (E58 return and A repair, which the plan's field 4 places there) from the planning time. Change: "Budget: 5 minutes Warm-up return, 15 erosion response, 15 comparison planning (exit last), 5 freezer setup, 5 cleanup." s04 U6 already gives planning 15 + exit 5. The U6 re-timing note in sec-science-grade-4-03-1.md applies here too.

## sec-science-grade-5-03-1: For the layer above

days.csv `note` cells for days 45 to 81 and the s03/s04 field 5 minute rows still carry the pre-engine part lists (for example day 45 "Parts: 7 min Opening; 6 min Teaching first ..."); ENGINES.md puts how a day runs in the section plan, so the data job should drop or re-time those `Parts:` phrases so they stop contradicting the engine plans. Not a fault of these pages.

## sec-science-grade-5-03-2: For the layer above

days.csv `note` cells for days 45 to 81 and the s03/s04 field 5 minute rows still carry the pre-engine part lists (for example day 45 "Parts: 7 min Opening; 6 min Teaching first ..."); ENGINES.md puts how a day runs in the section plan, so the data job should drop or re-time those `Parts:` phrases so they stop contradicting the engine plans. Not a fault of these pages.

## sec-science-grade-5-03-3: For the layer above

days.csv `note` cells for days 45 to 81 and the s03/s04 field 5 minute rows still carry the pre-engine part lists (for example day 45 "Parts: 7 min Opening; 6 min Teaching first ..."); ENGINES.md puts how a day runs in the section plan, so the data job should drop or re-time those `Parts:` phrases so they stop contradicting the engine plans. Not a fault of these pages.

## sec-science-grade-5-03-4: For the layer above

days.csv `note` cells for days 45 to 81 and the s03/s04 field 5 minute rows still carry the pre-engine part lists (for example day 45 "Parts: 7 min Opening; 6 min Teaching first ..."); ENGINES.md puts how a day runs in the section plan, so the data job should drop or re-time those `Parts:` phrases so they stop contradicting the engine plans. Not a fault of these pages.

## sec-science-grade-5-03-5: For the layer above

days.csv `note` cells for days 45 to 81 and the s03/s04 field 5 minute rows still carry the pre-engine part lists (for example day 45 "Parts: 7 min Opening; 6 min Teaching first ..."); ENGINES.md puts how a day runs in the section plan, so the data job should drop or re-time those `Parts:` phrases so they stop contradicting the engine plans. Not a fault of these pages.

## sec-science-grade-5-04-1: For the layer above

days.csv `note` cells for days 45 to 81 and the s03/s04 field 5 minute rows still carry the pre-engine part lists (for example day 45 "Parts: 7 min Opening; 6 min Teaching first ..."); ENGINES.md puts how a day runs in the section plan, so the data job should drop or re-time those `Parts:` phrases so they stop contradicting the engine plans. Not a fault of these pages. Also: s04 field 7 gives day 81 "fresh retry 20", but days.csv day 81 gives "15 min Fresh retry; 5 min Earlier Earth review". Field 7 should read "fresh retry 15, earlier Earth review 5" to match days.csv.

## sec-science-grade-5-04-2: Data fixes for the lead

s04-X69 stem: change "A shadow is 16 cm eastward, then 30 cm northeastward." to "A shadow is 16 cm northeastward, then 30 cm eastward." (s04 field 5, day 69). The unit's sites are northern, and there an afternoon shadow turns clockwise (north, northeast, east) as it lengthens, so the data's east-then-northeast order can't happen. Then copy the stem into u04-2.md E69.

## sec-science-grade-5-04-2: For the layer above

days.csv `note` cells for days 45 to 81 and the s03/s04 field 5 minute rows still carry the pre-engine part lists (for example day 45 "Parts: 7 min Opening; 6 min Teaching first ..."); ENGINES.md puts how a day runs in the section plan, so the data job should drop or re-time those `Parts:` phrases so they stop contradicting the engine plans. Not a fault of these pages. Also: s04 field 7 gives day 81 "fresh retry 20", but days.csv day 81 gives "15 min Fresh retry; 5 min Earlier Earth review". Field 7 should read "fresh retry 15, earlier Earth review 5" to match days.csv.

## sec-science-grade-5-04-3: For the layer above

days.csv `note` cells for days 45 to 81 and the s03/s04 field 5 minute rows still carry the pre-engine part lists (for example day 45 "Parts: 7 min Opening; 6 min Teaching first ..."); ENGINES.md puts how a day runs in the section plan, so the data job should drop or re-time those `Parts:` phrases so they stop contradicting the engine plans. Not a fault of these pages. Also: s04 field 7 gives day 81 "fresh retry 20", but days.csv day 81 gives "15 min Fresh retry; 5 min Earlier Earth review". Field 7 should read "fresh retry 15, earlier Earth review 5" to match days.csv.

## sec-science-grade-5-04-4: For the layer above

days.csv `note` cells for days 45 to 81 and the s03/s04 field 5 minute rows still carry the pre-engine part lists (for example day 45 "Parts: 7 min Opening; 6 min Teaching first ..."); ENGINES.md puts how a day runs in the section plan, so the data job should drop or re-time those `Parts:` phrases so they stop contradicting the engine plans. Not a fault of these pages. Also: s04 field 7 gives day 81 "fresh retry 20", but days.csv day 81 gives "15 min Fresh retry; 5 min Earlier Earth review". Field 7 should read "fresh retry 15, earlier Earth review 5" to match days.csv.

## sec-science-grade-5-04-5: Data fixes for the lead

s04-Q2 stem: append "Argue for one meaning of down at P and Q. Explain why each record you reject cannot show it." (s04 field 5 asks "Which records independently support ..., and how does a revised model explain them?"). After that, delete the matching added line on the d080 student page.

## sec-science-grade-5-04-5: For the layer above

days.csv `note` cells for days 45 to 81 and the s03/s04 field 5 minute rows still carry the pre-engine part lists (for example day 45 "Parts: 7 min Opening; 6 min Teaching first ..."); ENGINES.md puts how a day runs in the section plan, so the data job should drop or re-time those `Parts:` phrases so they stop contradicting the engine plans. Not a fault of these pages. Also: s04 field 7 gives day 81 "fresh retry 20", but days.csv day 81 gives "15 min Fresh retry; 5 min Earlier Earth review". Field 7 should read "fresh retry 15, earlier Earth review 5" to match days.csv.

## sec-social-studies-grade-1-05-1: Data fixes for the lead

optional, the SOFT split above (s05-X45, s05-X46, s05-X47 into mark and spoken rows).

## sec-social-studies-grade-1-05-1: For the layer above

s05.md field 5, "Daily exit tickets": "the teacher hears the spoken why from a rotating group of about six children" and the day table's "(rotating six)" contradict ENGINES.md I4 and "A heard six is not every child"; the days already have every child show the why. Change to: "every child shows the why at once with a gesture, token or drawn link; the teacher scans all."

## sec-social-studies-grade-1-05-2: Data fixes for the lead

optional, the s05-X50 split above.

## sec-social-studies-grade-1-05-2: For the layer above

the unit plan's exit rotation (see sec-social-studies-grade-1-05-1.md); nothing else.

## sec-social-studies-grade-1-05-3: For the layer above

s05.md field 7, "Marking: ... allow fifteen teacher minutes afterward": six items with 21 look-fors for 30 children cannot be scored in 15 minutes (30 seconds a child). Change to "about 75 minutes after class (a 30-second sort, then two minutes a packet)", as u05-3.md and d054 plan.
- s05.md field 5: "The spoken parts are heard group by group, six children at a time, while the others draw": the day 54 packet takes every explanation in parallel on picture strips ("No serial oral round"), which ENGINES.md's one-adult rule prefers. Change field 5 to the parallel picture-strip response, with up to four one-minute dictations during item 6.

## sec-social-studies-grade-1-06-1: Data fixes for the lead

optional, s06-X58 `path` spoken to empty.

## sec-social-studies-grade-1-06-1: For the layer above

s06.md field 5, "Daily exit tickets": "the spoken why from a rotating group of about six children" and the table's "(rotating six)" contradict ENGINES.md I4; the days already have every child show the why. Change as in the unit 5 report.

## sec-social-studies-grade-1-06-2: For the layer above

the unit plan's exit rotation (see sec-social-studies-grade-1-06-1.md).

## sec-social-studies-grade-1-06-3: For the layer above

the unit plan's exit rotation (see sec-social-studies-grade-1-06-1.md).

## sec-social-studies-grade-1-06-4: For the layer above

s06.md field 7, "allow fifteen teacher minutes after day 67 to score and group errors": the plan and day 67 budget 30 packets x 80 seconds = 40 minutes for six items by component, which 15 minutes cannot hold (30 seconds a child). Change to "about 40 minutes".
- s06.md field 5, the daily-exit rotating six (see sec-social-studies-grade-1-06-1.md).

## sec-social-studies-grade-1-07-2: For the layer above

s07.md field 4, day 72 row: "joins a five-minute two-sides sort during the day's first teaching minutes" should read "during On your own (the small group)", to agree with ENGINES.md "Repairs fit the warm-up" and the flexible small group; the section plan and day 72 already do this.

## sec-social-studies-grade-1-07-4: Data fixes for the lead

data/plans/social-studies-grade-1/days.csv, day 78 `note`: "with five further writing minutes for revision before scoring" should read "with five further writing minutes for revision; the local claim is practice and not scored (item 6 is scored on the day 79 packet)", to agree with s07.md field 5 ("Day 78 local writing is practice, never scored").

## sec-social-studies-grade-1-07-4: For the layer above

the same day 78 note conflicts with s07.md field 5 on whether the day 78 claim is scored (see Data fixes).

## sec-social-studies-grade-2-03-1: For the layer above

s03.md:93 ("Daily evidence, all sections") still says to hear the spoken reason "from a rotating group of about six", and the exit table rows read "Rotating group". ENGINES.md ("A heard six is not every child") and DEFAULTS.md ("Turns are counted") rule that out for an exit. The section plans already ask every child each follow-up. Change it to: "Every child answers each follow-up by a signal, a mark or a few words; a rotating six is heard only in practice talk."

## sec-social-studies-grade-2-03-4: For the layer above

s03.md:70 (field 5, Administration) gives day 44 as 25 response minutes with items 5 and 7 at five and three and collection five. days.csv row 44 check_min reads "Item 5 6; Item 7 4; Collect 3" (27 response minutes). Change s03.md:70 to: "Day 44 runs 35 minutes: five to read the packet aloud, 27 of independent responses and three for collection ... items 3, 5, 6, 7 and 8 take three, six, five, four and four, totaling twenty-seven." Also s03.md:93 on the rotating six (see the 3.1 report).

## sec-social-studies-grade-2-04-1: For the layer above

s04.md:82 ("Daily evidence") still hears the spoken reason from "a rotating group of about six", and the exit table rows say "Rotating group". The section plans ask every child instead. Reword as for s03.md:93.

## sec-social-studies-grade-2-04-2: For the layer above

s04.md:82, the rotating six (see the 4.1 report).

## sec-social-studies-grade-3-03-1: Data fixes for the lead

optional: wrongs.csv, s03-E51 wrong "The water": error letter U to x (or a new letter for "natural taken for capital").

## sec-social-studies-grade-3-03-5: Data fixes for the lead

see the days report (days 66 and 68 exit rows).

## sec-social-studies-grade-3-04-1: For the layer above

s04.md field 4, "Minutes, days 72 to 86" table: rows 74 and 86 predate the engine retrofit; mark the table as superseded by the section plans' day blocks, or set row 74 to "5 | Teach 6 | Together 8 | On your own 15, Partners 4 | 2" and row 86 to "5 | Teach 5 | Together 5, Partners 5 | On your own 15 | 5" (evidence: u04-1.md day 74 and u04-5.md day 86 blocks, which dayshape passes).

## sec-social-studies-grade-3-04-4: Data fixes for the lead

optional: items.csv s04-P85c answer "numbers of deaths" to "how many died (about one in four)".

## sec-social-studies-grade-3-04-5: For the layer above

the s04.md field 4 minutes table (rows 74 and 86), as set out in the 4.1 section report.

## sec-social-studies-grade-4-04-5: For the layer above

s04 section 7 and days.csv 78: Q1 and Q2 hold seven written components in 10 minutes (about 86 s each); evidence only, untested, no change required now.

## sec-social-studies-grade-4-05-6: For the layer above

s05 section 7 and days.csv 102: Q4 and Q5 hold two written parts in 2 minutes each; evidence only, untested, no change required now.

