STATUS: PASS
Line: section social-studies-grade-2 5.4 (trusted final read)

I read the section plan docs/courses/social-studies-grade-2/u05-4.md and all 13 of its pieces: the opener, cards for days 68 and 69, the day 69 repair card, the day 71 fresh-task cards, the exit cards for days 68 to 71 and their key, the day 70 packet and its key, the answer strip, the both-say chart, the self-check strip and the written moves. I judged them against s05.md, the day 70 rows s05-E1 to E26 (just changed), days.csv and DEFAULTS. As found, the section failed on day 70. The packet's read-aloud script still had the old spoken asks: E8 said "say a second reason" and E14 to E16 said "point to", while the item rows now ask for a circle on the strip and letters written on the cards. The packet also read E17's teacher note aloud as part of the ask, and it put the six 30-second turns inside item 5's 4 minutes, which do not fit. The answer strip had no row for E7 and E8. No response page existed, although E1 names one, and E6, E11, E18 and E19 had no place on paper. A piece also used an error letter, O, that the unit does not have. Days 68, 69 and 71 agree with the plan and the unit plan.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u05-4/packet-assessment.md:74 (item 3) | FIRM | spoken ask with no paper mark | E8 was read as "Say a second possible reason." The item row asks for a circle on the same row of the answer strip. | Fixed: the packet now reads the E8 row's ask. |
| u05-4/packet-assessment.md:76 (item 5) | FIRM | spoken ask with no paper mark, so the key cannot score it | E14 to E16 were read as "Point to ...". The key scores the letters I, H and F written on the cards. | Fixed: the packet now reads the E14, E15 and E16 row asks. |
| u05-4/packet-assessment.md:76-77 (item 5) | FIRM | teacher note read aloud; part cannot run in its minutes | E17's note ("Heard from the day 70 six ...") was read to the class. Item 5 had to fit 4 asks plus 6 children at 30 s each: about 1.5 min + 3 min + about 1 min for the cards = 5.5 min, more than its 4. | Fixed: E17 moves to the 5-minute collection part. Only the ask is read, to each of the six, one at a time, after the papers are collected, while the others mark the self-check strip (3 min). Plan section 3 and Day 70 and d070 now say the same. |
| u05-4/blank-answer-strip.md:14-22 | FIRM | a paper mark with no per-child sheet | E7 and E8 say "on the answer strip, same row", but the strip had no reasons row. The E2 rows were turned round from what the ask says. | Fixed: added a row with the four reasons (circle two). E2 is now one row per card: had to leave / could stay. |
| u05-4 (no piece) / d070 student page | FIRM | a paper mark with no per-child sheet | E1 says "On your response page", but there was none. E6, E11, E18 and E19 had no place to circle. | Fixed: the day 70 student page is now the response page and prints every paper item with its circle choices. It is named in the d070 materials and print lines, the packet, the key's card notes and the plan. |
| u05-4/blank-written-moves.md:12 | FIRM | contradicts the layer above | Group 1 listed error O, which is not in the unit's error register (s05 field 6) or in the plan's group 1 (C, K, B, N). | Fixed: removed O. |
| u05-4/packet-assessment.md:10 | SOFT | wording | "Plain black line drawing on white." appears twice. | Cut the second one. |
| u05-4/packet-assessment.md:18 | SOFT | layer above not carried | s05 field 5 asks that Antin A be explained as a Jewish family's 1894 journey from the Russian Empire. The card and the key give only "About the 1890s". | Add the line to the Antin A teacher note at layout. |
| u05-4/packet-assessment.md:28 | SOFT | source | Antin C is not yet matched to The Promised Land (plan section 11), but it is not marked "source to check". | Mark it "source to check" until it is matched, or drop it. |
| docs/courses/social-studies-grade-2/u05-4.md:126 | SOFT | count | "about 250 words on day 70" read aloud. The cards are about 380 words and the asks about 520. | Say about 900 words. |
| u05-4/blank-both-say-chart.md:12 | SOFT | self-mismatch | The page says "five rows" but the table has three. | Add two rows, or say three. |
| u05-4/opener.md:12, 32 | SOFT | mismatch | The opener says days of 35 minutes; the plan says 30 to 35 and day 70 is 30. The held-back list leaves out the Gardener Card and the clock practice card. | Say "30 to 35 minutes" and add the two cards. |

Counts: 6 FIRM, 6 SOFT.

Items whose printed task or key changed: no item row or key changed. The printed asks or print places changed for s05-E8, E14, E15, E16 and E17 (the packet's read-aloud wording now matches the rows) and for s05-E2, E7 and E8 (answer strip rows). The day 70 response page now prints s05-E1 to E16 and E18 to E26, with circle choices for E1, E6, E11, E18 and E19.

For the layer above:
1. scripts/lesson.py check_home needs every end item that is not "spoken" printed as [[id]] on the day's student page, and those stems count toward DEFAULTS' 150-word student cap. With every day 70 item on paper, d070's student page comes to 551 words. That is one new gate FAIL, and it probably runs past two sides at 18 point. Suggested change: for a Check day in a course whose DEFAULTS says "Stems are spoken", count the [[id]] stems of end items outside the student cap. Or let the At home view find an item by an `<!-- item: id -->` marker in a blank piece named in the day's print line, as u04-2/blank-response-page.md does. In either case, then put short circle rows back on the student page.
2. The s05-E17 stem opens with a teacher note ("Heard from the day 70 six, one at a time, about 30 seconds each, while the others mark:"), and the key page prints it as the ask. Change the stem to: "If a nation of immigrants means everyone freely arrived from abroad, say who the phrase leaves out." The hearing note is already in s05's Administration paragraph.

For the layers below:
- d070: the student page now prints every paper item (551 words; see above).
- d070 Tomorrow and the day 71 groups use error O, which is not in the register.
- d070 "Each item samples one code" leaves items 3 and 4 out of its own list.
- d068's baseline turn-time and exit-slot fails are unchanged.

Checked:
- Day 70: every item row against the packet asks, the answer strip, the response page, the cards and the built key. Every right answer is credited. E21 and E22 match Antin A ("wild with joy") and Antin B. E24 = none fits B, C and D. E25's clock card is in the packet (Card 9). E2's Gardener Card is in the packet (Card 6b).
- Minutes per item: about 30 children, 25 asks read once, marks of about 20 s each. Every item fits, and so does the collection part with the six.
- Exits X68 to X71b: one ask each, a new case, keys fair, paper marks on per-child quarter cards, and the spoken asks go to the six.
- Days 68, 69 and 71: the cards against the plan's day blocks, and the shared-shape notes.
- Safety and sensitivity: no child discloses family or migration; forced moves are named plainly; invented cards are labeled.
- Checks: unitplan.py and plan.py (no lines naming 5.4), gate.py, printday.py and keypages.py.

Not checked: day files (only d070's permitted lines were edited; the other day files were not opened). Facts in the Antin C wording were not checked against the 1912 text.

The read found 6 FIRM. Fixed and re-checked:
1. packet-assessment.md item 3: E8 read as its row (circle on the strip, same row).
2. packet-assessment.md item 5: E14, E15 and E16 read as their rows (write I, H, F).
3. E17 moved to the collection part: only the ask is read, to each of the six. Changed in the packet, u05-4.md section 3 and Day 70, and d070's item 5 and collection lines.
4. blank-answer-strip.md: added the reasons row for E7 and E8; E2 is now a row per card.
5. Response page: the d070 student page now prints every paper item with choices (materials and print lines name it). The packet has a teacher's where-to-mark note, and key-assessment.md's card notes map each item to its place.
6. blank-written-moves.md: removed error O.
Also in d070, as permitted: the "Before class" pointing line now says every ask is marked on paper. The At home Say line no longer expects "chosen" (that contradicted E1); it now asks whether Antin A says they were free to stay.

Checks: unitplan.py PASS (s05.md and u05-4.md). plan.py: no lines name 5.4; only notes for days 68, 69 and 71. printday.py: every check item prints on its own day. keypages.py: 0 lines. gate.py: the 22 d070 "end item not on the student page" FAILs are cleared, and one new line remains: "d070.md: student page is 551 words ...; the cap is 150". It is a day-file line from the conflict in For the layer above, item 1, and there is no "changed upstream" line. Result after fixes: PASS for the section plan and pieces; the gate keeps that 1 day-file line until the layer above decides.

Final message to the lead: 5.4 STATUS PASS. 6 FIRM found, 6 fixed: the packet's E8 and E14 to E16 asks, E17 timing and its note, the answer strip's E7/E8 row, a response page (the d070 student page), and error O. 6 SOFT. No item row or key changed; printed asks or places changed for E2, E7, E8, E14 to E17, and the response page now prints all paper items. The 22 d070 gate FAILs are cleared but one new FAIL takes their place: the student page is 551 words against a cap of 150, because lesson.py needs every non-spoken end item's stem on the student page. Layer above: let that cap leave out spoken stems on a Check day, or let pieces with item markers count; and cut the teacher note out of the s05-E17 stem.

<!-- read-hashes {"section:social-studies-grade-2:5.4": {"courses/social-studies-grade-2/u05-4/blank-answer-strip.md": "8285a42f87a157d2", "courses/social-studies-grade-2/u05-4/blank-both-say-chart.md": "d030afad04d5cb8b", "courses/social-studies-grade-2/u05-4/blank-response-page.md": "008dee42cb632ed8", "courses/social-studies-grade-2/u05-4/blank-self-check-strip.md": "cc00fa79472446a7", "courses/social-studies-grade-2/u05-4/blank-written-moves.md": "2e6effcc472f5fe9", "courses/social-studies-grade-2/u05-4/cards-day-68.md": "4af030bf0e0d9b06", "courses/social-studies-grade-2/u05-4/cards-day-69.md": "455049dd648b1fb7", "courses/social-studies-grade-2/u05-4/cards-exits-68-71.md": "be3cf3dd1b435672", "courses/social-studies-grade-2/u05-4/cards-fresh-tasks-day-71.md": "90b58c22f9fed8d9", "courses/social-studies-grade-2/u05-4/cards-repairs-day-69.md": "16adfd530e59b62b", "courses/social-studies-grade-2/u05-4/key-assessment.md": "62cf8b738d800982", "courses/social-studies-grade-2/u05-4/key-exits-68-71.md": "05de6731d9a9c925", "courses/social-studies-grade-2/u05-4/opener.md": "a025916ae288c510", "courses/social-studies-grade-2/u05-4/packet-assessment.md": "94a5f6a85a0134f9", "docs/courses/social-studies-grade-2/u05-4.md": "9410dbe86839b51d"}} -->
