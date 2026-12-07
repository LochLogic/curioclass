STATUS: PASS
Line: unit english-language-arts-kindergarten 03 (trusted final read)

Read docs/courses/english-language-arts-kindergarten/s03.md in full against the frame's unit 3 row, seams, checks, safety and cross-subject lines, the scope and sequence unit 3 section, course-level checks and text record, the days.csv rows for days 80 to 118, the ela-texts.csv rows and the written unit 3 manuscripts, and the CCSS kindergarten codes named. The plan's teaching arc, research cycle, collage end task, foundations sequence (cycles 12 to 18, mapped words, cycle cards, F1 passage) and safety controls (indoor photograph route, allergy check, nongraphic predation, no spelling penalty) hold up, and the facts in the texts and keys are right. As found it failed on eight FIRMs: a Day list table stale against days.csv, the frame's day 108 comparison preview missing, an L.K.2 closure that left out parts a and b, four exits that called unheard pages "read aloud again", two goal-map rows that contradicted the exit table, a missing day 117 exit that the goal map and days.csv both name, text-status lines saying the written manuscripts did not exist, and a text-read list that left out the digraph poem the frame names. All eight are fixed in s03.md only.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s03.md:358-400 | FIRM | mechanical field against data | The Day list table was stale against days.csv: codes differed on days 83, 85, 86, 89, 91, 94, 95, 111, 116 (for example SL.K.1 missing on 86, W.K.2 on 116, RL.K.1 and RL.K.10 on 85) and notes on 80, 82 to 88, 108, 118 (old "Reserved text not yet on file", no day 108 compare preview). | Rows rebuilt from days.csv with scripts/unit_skeleton.py swap_day_list/build, called for unit 3 only. No other file was touched. |
| s03.md:488 | FIRM | contradicts frame, scope, days.csv | Day 108 left out the frame's modeled likeness and difference between two familiar tree texts with prompted practice, which the scope and the day 108 note both place on day 108. | Added: "Inside the rereading, about ten minutes: model one likeness and one difference between 03 and 05b, then children practice with prompting (practice only, no record; unit 4 teaches and checks ek-compare-two)." |
| s03.md:198-201 | FIRM | contradicts scope and days.csv | The day 117 L.K.2 parent row said "asked through the part rows below" but listed only c and d. The scope and the day 117 note close L.K.2 by combining a to d, with a and b from day 75. | Added L.K.2a and L.K.2b rows that keep unit 2's day 75 E1 capitals and end-mark records, with zero new minutes. |
| s03.md:414, 415, 416, 420 | FIRM | plan contradicts itself | Exits 88, 89, 90 and 94 said "read aloud again (a part not yet worked)" for pages of The Oak, We Depend on Trees and The Sugar Maple. U6 and the text record first read those texts on days 92, 95 and 103. | Each now says "read aloud twice before the class's first whole reading on day 92 / 95 / 103 (not an invented card)." |
| s03.md:279; 436 | FIRM | plan contradicts itself | Goal map day 115 asked for "the words that link tree and koalas", but E115 is The Sugar Maple page 6 (people and syrup). Goal map day 116 named the persimmon and opossum, but the exit table had a woodpecker card. | Goal map 115 now reads "fits a page of The Sugar Maple and says the words that link the tree and the people". The E116 row now uses the persimmon and opossum card, answer "Opossums eat the fruit", errors J and A. |
| s03.md:437, 440, 497, 518 | FIRM | contradicts days.csv shows and own goal map | days.csv day 117 shows exits s03-X117av2 and bv2, and the goal map gives day 117 an exit. U3 and U6 said day 117 has no exit. | Added an E117 row (The Sugar Maple page 6 last part: which drawing joins need and user; who depends on the maple). Lines 440 and 497 now name E117 as an unscored picture exit. The audit now reads "Day 117 adds its exit", with totals 334 of 414 and 335 of 415 (80.7 percent). |
| s03.md:350, 356, 456 | FIRM | contradicts the scope text record and ela-texts.csv | The plan said 01, 05, 07, Tree Words and the readers were "planned originals" with manuscripts still to assign, "Still to make: originals, adaptations", and "not claims that originals exist". All of them are written and catalogued. | Rewrote these lines to say the texts are written (courses/english-language-arts-kindergarten/texts; lengths in ela-texts.csv), and that art, the folio and text reads remain. |
| s03.md:355 | FIRM | missing frame content control | The text-read list left out the original digraph poem Two Letters, One Sound, which the frame requires the text agent to read. It also left out the child-read cycle sentence cards. | Added both to the text-read list, with the frame's check of every child-read word against the cycle's correspondences and mapped words. |
| s03.md:212 | SOFT | exit is not a new case | C1 (trunk carries water up) repeats a fact taught in 01b pages 2 and 3 on days 82 and 83, so it partly samples retrieval. | Use a connection not stated in 01b, or accept it as retrieval. |
| s03.md:228 | SOFT | exit is not a new case | The same F1 passage, dictation words and pen/pin pair serve all 30 children over six days, so later children may have overheard them. | Hear F1 away from the group, or add a parallel pair. |
| s03.md:242 | SOFT | wording | The P4 header names RF.K.2e on day 111, but the manipulation window is days 105, 106, 108, 114 and 118. | Name the window, or add day 111. |
| s03.md:27 | SOFT | word list | "shelter" is listed for text 06, which says "home" and not "shelter". | Move "shelter" to 05a, or reword 06. |
| s03.md:201 | SOFT | evidence choice | L.K.2c closes from unit 3 P3 samples. The scope names the day 77/78 record. | Name day 77/78 as the base and P3 as later evidence. |
| s03.md:230 | SOFT | time | S1 asks for SL.K.4/5/6, an RI.K.3 cell and four collage rows inside one minute per child. | Score the collage rows after class. |
| s03.md:63-65 | SOFT | wording | The Owner column says "unit 3" for codes owned in unit 1 (RI.K.7, SL.K.1a/b). | Say "retrieved, owned unit 1". |
| s03.md:352 | SOFT | source | The Lexile figures for the EL source texts (500L and others) name no source. | Mark them "source to check". |

Counts: 8 FIRM, 8 SOFT.

For the layer above: none.
For the layers below: items.csv exits for days 112 (beech and turkeys), 113 (aspen and beaver), 114 (ash and grosbeaks) and 118 (mangrove) differ from the s03 exit table's cases. The plan's E112 to E114 and E118 rows and the items need aligning at the items read: change one or the other, and note that items carry the goal-map cases. Section plans u03-*.md were not opened.

Checked:
- The day span, sections, kinds, goals, codes and notes against days.csv; the Day list was regenerated from it.
- Frame unit 3 row: texts, research cycle, collage, the comparison preview, foundations cycles 12 to 18 and safety and sensitivity controls.
- Scope unit 3: assessment windows (86/87, 97 to 99, 107/109/110, F1 on 110 to 113, 115 and 116, day 117 closure, responses 88, 101 and 118) and the course-check handoffs.
- Every unit 3 manuscript (01a, 01b, 02, 03, 04, 05a, 05b, 06, 07) against the exit, check and key wording. The ela-texts.csv status and lengths; the cycle sentence cards.
- F1 passage and cycle-card decodability against the taught sequence; mapped-word check dates.
- Minutes: C1, R1, F1, S1 and P1 to P5 rosters for 30 children.
- CCSS text for the L.K.2 parts.
- unitplan.py check.

Not checked: section plans, days, items.

The read found 8 FIRM. Fixed in the unit plan and re-checked:
1. Day list rebuilt from days.csv (unit 3 rows only).
2. Day 108 compare-two preview added to U6.
3. L.K.2a and L.K.2b rows added to day 117.
4. Exits 88, 89, 90 and 94 relabeled as first hearings.
5. Goal map 115 and the E116 row aligned.
6. E117 added; lines 440 and 497 and the question audit updated.
7. Text-status lines in field 10 and U6 now record the written manuscripts.
8. Digraph poem and cycle sentence cards added to the text read.
unitplan.py check: 0 failures on s03.md. Result after fixes: PASS.

<!-- read-hashes {"unit:english-language-arts-kindergarten:3": {"docs/courses/english-language-arts-kindergarten/s03.md": "d506f21d9a1faaca"}} -->
