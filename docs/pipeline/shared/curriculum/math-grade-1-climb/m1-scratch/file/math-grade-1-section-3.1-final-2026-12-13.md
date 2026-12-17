STATUS: FAIL
Line: section math-grade-1 3.1

I read the section plan docs/courses/math-grade-1/u03-1.md in full and its 23 pieces in courses/math-grade-1/u03-1/. I judged them against s03.md, the days.csv rows for days 40 to 44, the items, wrongs, parts, materials and errors rows the section uses, DEFAULTS.md, UNIT-PLAN.md (the section-plan fields and the rules), LESSON-DAY.md and the math lens. The plan agrees with the unit plan's fields 2 to 9 and with days.csv on days, kinds, goals, codes, minutes, readiness R40 and R41, tools, supplies, safety and the family note. As found, it had 11 FIRM faults. Six were stale copies of the plan's numbers that the item data had since overruled (models on days 40 and 42, the near-ten rounds, the day 44 deck, the H retry) or a self-contradiction (the "totals within 10" limit against its own E43 key of 11). One was a 35-minute home path against the 15 to 30 minutes in DEFAULTS. Three were in the safety pieces: the printed counters, the frame and the Two-build record are too small for counters larger than a small-parts tube. The last was a false reserve claim in key-assessments.md, which is copied from items.csv. I fixed ten in the section's own files. The eleventh needs a change to items.csv, so the read stays FAIL until the lead makes that change and copies it into the key.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/math-grade-1/u03-1.md:12 | FIRM | content | "Totals within 10, with one counting-on case at 11 and 12" contradicts the plan's own E43 (key 11) and the day 43 rounds (9 + 2, 10 + 1, 2 + 9 = 11). | Fixed: "Totals within 10, with two exceptions: counting on to 11 and 12 (day 41), and one more than a partner of ten, 11 (day 43 and E43)." |
| u03-1.md:63 | FIRM | other (stale copy) | The plan models 7 + 3 = 10. The data row s03-K40-5 is 4 + 6, changed because 7 + 3 holds E40d's numbers. | Fixed: "4 + 6 = 10 (partners of ten)". |
| u03-1.md:92 | FIRM | other (stale copy) | The plan builds 6 + 4 beside 7 + 3. The data row s03-K42-1 is 6 + 4 beside 10 + 0. | Fixed: "Build 6 + 4 on one frame and 10 + 0 on the other: both full, so 6 + 4 = 10 + 0." |
| u03-1.md:109 | FIRM | other (stale copy) | The near-ten pairs 7 + 3/7 + 4 and 6 + 4/6 + 5 have no item rows. The data (s03-P43-1, -2, -4, -5, -6) runs 9 + 1/9 + 2, 10 + 0/10 + 1, 2 + 2/2 + 3, then 1 + 9/2 + 9 and 1 + 4/1 + 5. | Fixed: the line now lists those pairs. |
| u03-1.md:124 | FIRM | other (stale copy) | The day 44 deck includes 6 − 5, which has no item row; day 44 sets the card aside. | Fixed: "10 − 7, 10 − 4, 8 − 7, 9 − 8, 5 − 3 (the printed 6 − 5 card stays out today)". |
| u03-1.md:43 | FIRM | other (stale copy) | The H repair says "retry on 6 + 5". The data row s03-P44r-1, which day 43's Tomorrow names, is "6 + 4 = 10. So 7 + 4?". | Fixed: "retry on 6 + 4 = 10, so 7 + 4". |
| u03-1.md:154 | FIRM | other (layer above) | A 35-minute one-child path contradicts DEFAULTS.md ("At home. 15 to 30 minutes") and the days' 20-minute At home blocks. | Fixed: "Use each day's At home block, 20 minutes (DEFAULTS.md: 15 to 30): 15 for the cards, 5 for the exit." s03 U10 is listed below. |
| courses/math-grade-1/u03-1/paper-counters.md:7,11 | FIRM | safety | The sheet printed 30 shapes at 36 pt, about 0.5 in each, 15 to a row, so they could not be cut "each larger than a small-parts tube" (1.25 in). That breaks the piece's own note and the days.csv safety line: 15 × 1.25 in = 18.75 in, wider than the 8.5 in page. | Fixed: the sheet is now a 5 × 6 grid of 1.4 in dashed squares, one shape each. The note says to cut on the lines, keep blunt edges, use one sheet a pair, and swap halves between two paper colors so each tray holds 15 of each. Version draft 3. |
| personal-ten-frame.md:7,11 | FIRM | safety | The boxes were 1.3 em at 30 pt (about 0.54 in), so a safe counter (over 1.25 in) cannot sit in a box. Day 41's "each new counter lands in an empty box" could not run. The printed cover card (about 2.25 × 1 in) cannot hide six to nine held boxes. | Fixed: boxes are now 1.45 in (5 × 1.45 = 7.25 in, which fits the page). The cover card is a folded half sheet of scrap. The no-printer path draws boxes a little wider than a counter. Version draft 3. |
| build-record-42.md:7 | FIRM | safety | The note had pairs lay counters on frames of about 0.4 in boxes, which no safe counter fits. | Fixed: pairs build on their two personal frames. Each child draws each build as dots here and writes its expression under it, and no counters go on the sheet. Day 42 changed to match. |
| key-assessments.md:38 | FIRM | content (claim) | The T53b Shape line says "No practice or exit in the unit uses eleven." That is false: E43's key is 11, and s03-P41-5 (2 + 9), s03-P43-1 (9 + 2), s03-P43-2 (10 + 1) and s03-P43-5 (2 + 9) are all 11. The line is a word-for-word copy of the items.csv s03-T53b steps cell, so editing the piece alone would break the copy. | NOT fixed here. See the data fix below, then copy the new Shape line into key-assessments.md:38. |
| u03-1.md:64; deck-40.md:11 | SOFT | rule4 | The deck card 3 + 7 (s03-Facts40-9) uses all three numbers of E40d (10 − 3). The day changed the model 7 + 3 for exactly this reason but kept the card. The small-sets clause holds, since no pocket is wrong. | Optional data change: Facts40-9 to 2 + 8, with the deck piece following. |
| u03-1.md:32 | SOFT | other | E43 asks only for the number. The s03 goal map's exit shape for day 43 is "Says a nearby sum using a partner of ten, and why". The why is heard only from the rotating six. | None needed (a weaker exit); note it for the unit 3 goal map. |
| deck-43.md:11; deck-44.md:11 | SOFT | other | Day 43 sets aside four of the eight printed near-ten cards and has the teacher hand-write 10 + 0 and 10 + 1 for 15 pairs (30 scraps). Day 44 pulls the printed 6 − 5 card. Both decks serve day 46 too. | Leave for section 3.2's read; consider printing 10 + 0 and 10 + 1 on deck-43. |
| exit-40.md:7 (and exit-41 to exit-44 :7) | SOFT | other | Boilerplate "Read 'Invented for practice' aloud on a story, then the picture words" sits on slips with no story (40, 42, 43, 44). | Trim the boilerplate to what each slip holds. |
| key-assessments.md:304 (M3c) | SOFT | rule4 | M3c is 1 + 8, and day 42's retry s03-P42r-5 is "1 + 8 and 8 + 1". The M3 claim "no deck, retrieval or At home" is literally true, and the small-sets clause holds (an oral fact, a new case, 24 days later). | Optional data change: P42r-5 to 3 + 5 and 5 + 3. |

Counts: 11 FIRM, 5 SOFT.
Items whose printed task or key changed: none
Data fixes for the lead:
- items.csv s03-T53b, `steps` cell: replace "No practice or exit in the unit uses eleven." with "No practice draws eleven as a ten-stick and ones; section 3.1 reaches 11 only as sums counted or predicted (2 + 9, 9 + 2, 10 + 1, 8 + 3)." Then copy that sentence word for word into courses/math-grade-1/u03-1/key-assessments.md:38. The item's printed task and key do not change.
- Optional (SOFT): s03-Facts40-9 from 3 + 7 to 2 + 8 (compute 2+8, value 10), and deck-40.md to match. s03-P42r-5 from 1 + 8 and 8 + 1 to 3 + 5 and 5 + 3 (value 8).

For the layer above:
- s03.md:297 (U10): "At home, use a thirty-five-minute path" contradicts DEFAULTS.md ("At home. 15 to 30 minutes"). Change it to "At home, use a twenty-minute path (DEFAULTS.md: 15 to 30): fifteen for cards or paper work with the adult as partner, five for the exit."
- s03.md:203 to 238 (U3) and 247 to 282 (U6): the daily exits for days 40 to 44 (2 + 4 and 9 − 1; 3 + 5; 1 + 7, 3 + 4, 7 + 1; 6 + 4 to 6 + 3; 2 + 5 to 7 − 5) and the part minutes (day 41 partners 25; day 42 sort 25; days 43 and 44 practice 30) disagree with items.csv s03-X40a to s03-X44 and with the days.csv check_min. Mark U3 and U6 as superseded by the section plans and data, or replace these rows with the current ones.
- s03.md:173 to 177 ("Day list (from days.csv, do not edit)"): the notes for days 40 to 44 are older than the current days.csv notes. Regenerate the table.

For the layers below:
- d040.md:50: "each child reads your note". Grade 1 children cannot read a written note (FIRM, fixed).
- d042.md:7: nothing printed the second frame each child needs (FIRM, fixed).
- d042.md:44: counters were laid on the Two-build record (FIRM, fixed with build-record-42).
- d043.md:38: the Check line listed 4 + 7 = 11, a card set aside that has no item (FIRM, fixed).
- Details are in days-3.1.md.

Checked / not checked:
- Checked: every line of the plan against s03 fields 2 to 9, the days.csv rows (all columns), the items, wrongs, errors (A, F, H, J), parts and materials rows for 3.1, and DEFAULTS, UNIT-PLAN and LESSON-DAY.
- Checked: every piece for its math. The addition table cells are right. So are the retrieval strip pictures, the exit pictures (E41 trays 2 + 7 against 7 + 2, E42 frame 4 + 3 = 7, E43 frame 8 + 2) and the deck cards.
- Checked: no key or right-answer line on any child piece; the family note's language and that it asks nothing about home, family or money; the opener.
- Checked: key-exits.md against items and wrongs, word for word; key-assessments.md keys, arithmetic and reserve claims against section 3.1's own cases only.
- Not checked: key-assessments.md items against sections 3.2 to 3.6 practice (left to those reads and the key read); the Spanish family note beyond a skim; a print build of the resized pieces (no browser).

The read found 11 FIRM. Fixed and re-checked:
1. u03-1.md:12: limits now name the 11 and 12 exceptions.
2. u03-1.md:63: model 4 + 6.
3. u03-1.md:92: 6 + 4 beside 10 + 0.
4. u03-1.md:109: near-ten pairs as in the data.
5. u03-1.md:124: day 44 deck without 6 − 5.
6. u03-1.md:43: H retry 6 + 4 = 10, so 7 + 4.
7. u03-1.md:154: one-child path 20 minutes.
8. paper-counters.md: 1.4 in cut squares.
9. personal-ten-frame.md: 1.45 in boxes and a scrap cover card.
10. build-record-42.md: drawn dots, no counters.
11. Not fixed: key-assessments.md:38 waits on the items.csv change for s03-T53b.

daycheck.py after fixes: clean

<!-- read-hashes {"section:math-grade-1:3.1": {"courses/math-grade-1/u03-1/addition-hook.md": "494a09d90dbc5637", "courses/math-grade-1/u03-1/build-record-42.md": "cc4e9b3f7120992f", "courses/math-grade-1/u03-1/deck-40.md": "20b5ec1b3fdb9154", "courses/math-grade-1/u03-1/deck-41.md": "4dabe7674a318db9", "courses/math-grade-1/u03-1/deck-43.md": "482a94b25c529308", "courses/math-grade-1/u03-1/deck-44.md": "6977ab02539e2788", "courses/math-grade-1/u03-1/exit-40.md": "79b0e3b870b770dc", "courses/math-grade-1/u03-1/exit-41.md": "3334e3d1e89b49fc", "courses/math-grade-1/u03-1/exit-42.md": "639f92676cd3d2e2", "courses/math-grade-1/u03-1/exit-43.md": "b4b12eb7cbb59f02", "courses/math-grade-1/u03-1/exit-44.md": "4ba6a09b77eb685c", "courses/math-grade-1/u03-1/exit-box-40.md": "c2eb5a962961a92c", "courses/math-grade-1/u03-1/family.md": "608049b17e5161e4", "courses/math-grade-1/u03-1/feedback-slip.md": "ea3ff59d26350583", "courses/math-grade-1/u03-1/held-start-retrieval.md": "f7a3376eaed2ce8f", "courses/math-grade-1/u03-1/key-assessments.md": "f40f60021e022bb4", "courses/math-grade-1/u03-1/key-exits.md": "3b7651627ed720b6", "courses/math-grade-1/u03-1/opener.md": "2528e78b2d8d8696", "courses/math-grade-1/u03-1/paper-counters.md": "ce2097181b1e1a3b", "courses/math-grade-1/u03-1/personal-ten-frame.md": "47bbbf3fc9e98d71", "courses/math-grade-1/u03-1/record.md": "23bf59a2a0a16bde", "courses/math-grade-1/u03-1/retrieval-strip.md": "092e1279548218bf", "courses/math-grade-1/u03-1/talk-mark.md": "da5da7e9a9506f01", "docs/courses/math-grade-1/u03-1.md": "af99013b6a575dbd"}} -->
