STATUS: PASS
Line: section social-studies-grade-2 4.2 (trusted final read)

Read in full: the section plan docs/courses/social-studies-grade-2/u04-2.md and all 19 pieces in courses/social-studies-grade-2/u04-2/: the opener, the trade story cards, the loaf and haircut cards, the model labels, the world map blank, the arrow and chain strip, the choice chart cards, the shipping story, the claim cards, Trade Stories A, the trade claim strip, the repair cards, the exit cards and their built key, the day 56 packet and its built key, the fresh task cards, the written moves and the self-check strip. I judged them against s04.md and the days.csv rows for days 52 to 57. I also checked them against the items.csv and wrongs.csv rows for s04-X52 to X57, s04-E1 to E21 and s04-P52 to P57, and against the ss2-trade-world and ss2-claim-sources progression rows, DEFAULTS.md, the frame's unit 4 row and the AGENTS.md read rules. I opened d056 and d057 only to confirm findings.

The teaching days are sound. The trade reasons, the import and export direction, opportunity cost and agreements are right, and the minutes add to 34 to 36. The faults were in two places: the day 56 packet, and the places where the plan or a piece disagreed with the item data. Nine hard faults were found and all nine were fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| courses/social-studies-grade-2/u04-2/packet-assessment.md:31-106 | FIRM | contradicts the data; cannot run in its minutes | Every ask from E3 to E21 was printed as "Say ...". The items.csv stems say "Write or draw" or "Write", and there was no answer sheet for each child. If 30 children each say their answers, item 2 alone is 5 asks × 30 children × about 15 s ≈ 37 min, against the 6 minutes set. Also, children saying E15 aloud ("the cap") gives away E16. | Fixed. The packet asks now match the item stems word for word for E3 to E8, E10 to E12 and E17 to E21. E1 and E2 add "then circle that map's letter on the response page". E15 and E16 now read "which good comes in/goes out? Circle it on your page". A lead line says every child answers alone on their own page. Each map prints "Map A" or "Map B". A new piece, courses/social-studies-grade-2/u04-2/blank-response-page.md (98 words, with item marks for E1 to E8, E10 to E12, E15 to E18 and E21), gives each child an answer sheet. It is named on the d056 materials, print and leans_on lines. |
| packet-assessment.md:10,28 | FIRM | contradicts the layer above (source rule) | Source Card D was the only card not printed "invented for practice". s04.md:70 says it is "marked 'invented for practice'", and the plan header says every invented card is printed that way. It was also called a "photograph" on a page made of line drawings. | Fixed. Every card prints "invented for practice", and only Source Card D leaves out "Made by Curio Class". Its "Made by" and "Date" lines stay blank. "Photograph" is now "drawing". |
| packet-assessment.md:20 | FIRM | contradicts the plan; wrong picture | u04-2.md:126 and s04.md:67 say Country Cards C shows Japan's "laws ... and leaders". The packet had no Japan laws or leaders card, yet E4 asks what makes Japan a country. Japan's land was drawn as "an island outline", but Japan is many islands. | Fixed. Added "Japan, land and borders: Japan's islands with the sea around them" and "Japan, laws and leaders: a book of laws and a meeting hall where elected leaders meet". |
| cards-exits-52-57.md:30-34 | FIRM | contradicts the plan and the items | The X55b distractor card read "Everyone knows workshops are busy", but the plan (field 3) and the X55b stem ("The workshop needs advice...") use "need advice". The two small cards sat under the spoken part, yet X55 (on paper, every child) has the child name the Repair Card. X55c was labeled "the six one at a time" where the item says the other three. | Fixed. The two small cards now print on every child's card above Mark 1, the distractor reads "Everyone knows workshops need advice.", the X55b spoken text matches the stem, and X55c is for "the other three". |
| docs/courses/social-studies-grade-2/u04-2.md:77,90 | FIRM | contradicts the data | The day 52 and day 53 exit lines put s04-X52b and s04-X53b "on paper". Both are spoken asks heard from the six (items.csv path spoken; field 3). The day 52 note also said "(circle the reason)". | Fixed. "s04-X52 on paper; s04-X52b, s04-X52c and s04-X52d said by the six" (and the same for day 53). The note now says "(say the reason)". |
| u04-2.md:98-104 | FIRM | cannot run in its minutes | Day 54 put the teacher's model, the six (about 4.5 min) and the small group for I and R (3 + 2 = 5 min) into one 6-minute part: 4.5 + 5 is more than 6 before any modeling. | Fixed. I meets the small group in the claim part's pair turn (3 min). R waits a day under the field 4 rule. The six are heard one at a time across "Revise day 51" and the exit (4 + 3 min). Each of the six leaves their chart for about 45 s. The cards-claim-modelled.md key now says the same. |
| u04-2.md:106 (day 54) | FIRM | plan check FAIL (rule 4 shared-shape note) | Day 54 had an exit but no shared-shape note (plan.py FAIL shape-note). | Fixed. Added a note: the crayons and ruler and the nails and cloth choices against s04-X54; the Kelda and Tarn shipping form against s04-X54b; the exit uses the Purchase Case and the Truck Case. |
| u04-2.md:147 (day 57) | FIRM | contradicts itself | The day 57 shared-shape note said the exit uses "storm warnings". But s04-X57c (field 3, items.csv, the exit card) is street trash pickup. | Fixed: "a Kenya label and street trash pickup". |
| cards-fresh-tasks-day-57.md:20,33 | FIRM | the key marks a possible right answer wrong | The Country Wen card did not say how anyone in Wen is chosen, yet the s04-P57-4 key puts Wen under "not voting". A child who placed Wen under voting, or said the card does not tell, was marked wrong. | Fixed. Wen now reads "The king's job passes in his family. The king opens the harvest fair, and a council the king picks plans the roads." The key gives this as the reason. The ceremonial-king contrast (M) still holds. |
| key-exits-52-57.md:63 (built) | SOFT | key wrong-answer does not fit the task | The s04-X55 wrong answer reads "The screws are circled." But X55 is a fill-in claim. | For the layer above (see below). |
| key-assessment.md:83-85 (built, s04-E21) | SOFT | key fairness | Curio Class made every packet card, and d056 tells the class so aloud. A child who writes "Curio Class" for Source Card D is factually right but is scored P. | For the layer above: change the stem to "Write who the card says made Source Card D." |
| u04-2.md:54 | SOFT | plan and pieces disagree | Pip's N line in field 4 is "A bridge is a bridge." The opener and cards-repairs-52-57.md use the ferry card. | Change the field 4 N row to the ferry: "Pip: 'The government has a ferry.' Beside: 'The government keeps the ferry so people can cross the river.'" |
| items.csv s04-X52b (key-exits-52-57.md:23) | SOFT | key may miss a right answer | "Nobody near it draws patterns, so it pays the designer" names the same missing skill. The rubric "names the designer's skill" may not credit it. | For the layer above: add "or says nobody nearby can draw patterns". |
| packet-assessment.md:24 | SOFT | the piece is thinner than the layer above | s04.md:68 asks Trade Stories B to show "maker, carrier, seller and user" and a United States shop selling the cap. The packet shows a buyer only, so E18's wrong answer names a shop the card does not show. | Add a United States shop (seller) and a carrier to the cap scene, with captions that give no reason and no direction. |
| cards-exits-52-57.md:33 | SOFT | answer printed on the card | The Repair Card prints the X55 "because" word for word. The plan intends this, since the item tests which card is the source. The "need advice" card also prints the word that answers X55c. | Leave it, or reword the Repair Card as "the staff do not know how to do this repair" so the child restates the reason in their own words. |

Counts: 9 FIRM, 6 SOFT.

Items whose printed task or key changed:
- Packet asks and pictures: s04-E1, s04-E2, s04-E3, s04-E4 (task and picture), s04-E5, s04-E6, s04-E7, s04-E8, s04-E10, s04-E11, s04-E12, s04-E15, s04-E16, s04-E17, s04-E18, s04-E19, s04-E20, s04-E21 (task, and Source Card D's picture). All except E19 and E20 now also print on the new response page.
- Exit card: s04-X55, s04-X55b, s04-X55c (card layout and small card text).
- Practice: s04-P57-4 (the Wen card).
- No key changed.

For the layer above:
- wrongs.csv s04-X55: "The workshop pays a technician in another country because it needs screws." (G).
- items.csv s04-E21 stem: "Write who the card says made Source Card D."
- items.csv s04-E1 to E21: path is "spoken", but the stems say write or draw and day 56 is answered on paper. Set path to paper for the written items, as DEFAULTS.md allows when the plan names a written word or drawing.
- items.csv s04-X52b: also credit "nobody nearby draws patterns".
- s04.md item 2 (line 53) and Country Cards C (line 67) say Japan and Saudi Arabia for the voting contrast, but items.csv s04-E6 and E7 use invented Country Ovo and Country Sund. Align one to the other.
- s04.md daily evidence table, lines 90-94: its exits for days 52 to 57 (bakery, the Shipping Case, the bridge) are not the items.csv exits. Align the table to items.csv.

For the layers below:
- d056 asks s04-E21 at Collect (line 51), but the packet and the plan put it in item 6. Move it to item 6.
- d056 item 4 says "point to the good that comes in". It should now be "circle it on the response page".
- d056 groups item 6 and 2b as "errors K and P", but s04.md field 7 and the record sheet say K only.
- d056 "Before class" tells the class that Curio Class made every card, which bears on E21.
- d054: hear the six during Revise and the exit, not in the claim part; "modelled" is UK spelling (lint).
- d052 and d053: if they print X52b or X53b as paper marks, make them spoken.
- d057 writes the fresh tasks on the board, where the plan says "a new card".

Checked:
- Every day's parts, minutes, six and small-group fit.
- All 16 exit items and 21 end items against their built keys, items.csv and wrongs.csv.
- The packet against s04.md's held-back sources.
- Every piece named for days 52 to 57 exists.
- Invented and model labels on real-country cards.
- No brands and no home or family disclosure.
- Direction keys (in and out) and the opportunity-cost key.
- Reading load.

Not checked: day files, apart from opening d056 and d057 to confirm findings and the allowed line edits on d056.

The read found 9 FIRM. Fixed and re-checked:
1. packet-assessment.md asks now match the stems; added blank-response-page.md; d056 materials, print and leans_on name it.
2. Source Card D is printed "invented for practice".
3. Country Cards C has Japan's islands and its laws and leaders card.
4. The day 55 exit card's small cards and spoken text now match the plan and items.
5. The day 52 and 53 exit lines in u04-2.md are fixed, and so is the day 52 note.
6. The day 54 six and small group are refitted to the minutes, and cards-claim-modelled.md agrees.
7. Day 54 has a shared-shape note.
8. The day 57 shared-shape note names trash pickup.
9. The Wen card states how its king and council are chosen.
Also added: the response page to field 11's still-to-make list and to day 56's by-hand line.

Checks: unitplan.py PASS for u04-2.md. plan.py: the day 54 shape-note FAIL is gone, and no line names u04-2.md (plan failing lines fell from 28 to 27). printday.py: every item prints on its own day. keypages.py: 0 lines. gate.py: 0 failing findings against the baseline and no "changed upstream" line. The only u04 lint line is the baseline "modelled" in d054 and the cards-claim-modelled piece name; ids are never renamed. The new orphan lines name other units' pieces. Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-grade-2:4.2": {"courses/social-studies-grade-2/u04-2/blank-arrow-chain-strip.md": "580f53e440bcc4ea", "courses/social-studies-grade-2/u04-2/blank-frame-strip-trade-claim.md": "ef2ebedc576e3bae", "courses/social-studies-grade-2/u04-2/blank-response-page.md": "fe92ac1e97ce5f45", "courses/social-studies-grade-2/u04-2/blank-self-check-strip.md": "d20ecfac2d9f45ab", "courses/social-studies-grade-2/u04-2/blank-world-map-53.md": "42cf96bd6d4dfb2a", "courses/social-studies-grade-2/u04-2/blank-written-moves.md": "c6722d7305dfe96d", "courses/social-studies-grade-2/u04-2/cards-choice-chart.md": "2da5c3a9fec8e2b5", "courses/social-studies-grade-2/u04-2/cards-claim-modelled.md": "b547684d7c5940e1", "courses/social-studies-grade-2/u04-2/cards-exits-52-57.md": "da57e68fe23c0458", "courses/social-studies-grade-2/u04-2/cards-fresh-tasks-day-57.md": "e8e9d0303042fce4", "courses/social-studies-grade-2/u04-2/cards-loaf-haircut.md": "7c7d2faa64fb61c5", "courses/social-studies-grade-2/u04-2/cards-model-labels-53.md": "e7af78041fc73031", "courses/social-studies-grade-2/u04-2/cards-repairs-52-57.md": "048f4e7ba5175fdd", "courses/social-studies-grade-2/u04-2/cards-shipping-story.md": "80f480e8da1d2dc3", "courses/social-studies-grade-2/u04-2/cards-trade-reasons.md": "b4b84422a0c51158", "courses/social-studies-grade-2/u04-2/cards-trade-stories-a.md": "c9e02af18f306dc2", "courses/social-studies-grade-2/u04-2/key-assessment.md": "29d0adcc596ce5ef", "courses/social-studies-grade-2/u04-2/key-exits-52-57.md": "607425c3d66a83f7", "courses/social-studies-grade-2/u04-2/opener.md": "e389c5af3711b279", "courses/social-studies-grade-2/u04-2/packet-assessment.md": "8bde86c502d17c91", "docs/courses/social-studies-grade-2/u04-2.md": "5562715bdcccf19c"}} -->
