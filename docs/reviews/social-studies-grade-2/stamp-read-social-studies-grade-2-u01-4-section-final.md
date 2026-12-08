STATUS: PASS
Line: section social-studies-grade-2 1.4 (trusted final read)

I read the section plan docs/courses/social-studies-grade-2/u01-4.md in full and all 14 of its pieces: the opener; the count-and-graph, familiar-place map, feedback slip, purpose card, response page and self-check strip blanks; the day 13, 14 and 16 exit cards and their key; the day 16 fresh tasks; the nested outlines; the room photograph; and the day 15 packet and its key. I judged them against s01.md fields 5 to 7, the days.csv rows for days 13 to 16 (including day 15's check_min), the s01 rows of items.csv and wrongs.csv, and UNIT-PLAN.md. The day minutes match days.csv: 35, 35, 33 and 30. Day 15's part split (3 + 22 + 5 + 3) matches check_min. Draft, feedback, revision and scoring run in the order UNIT-PLAN field 5 asks. I found six FIRM faults:
- Day 15 item s01-E22 (the turned rose) marks a right answer wrong. A turned card's rose still points to the card's own top, and children around a table see "left" differently.
- Day 15 items s01-E15 and s01-E17 send children to a "signed classroom map" that no piece supplied.
- The day 15 key note had six children put their counters on one shared card. The packet prints Card 2 for each child.
- Day 13's spoken ask was heard "during the draft", before the courtyard card it asks about was handed out.
- Day 14 promised that the 24 other children's claims would be heard on day 15. Day 15 hears six: 24 children at 40 seconds each is 16 minutes, and the part has 5.
- The opener said day 15 has 20 minutes of independent work. It has 22.

All six are fixed in the section's own files.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| courses/social-studies-grade-2/u01-4/blank-response-page.md:23; key-assessment.md:14 | FIRM | key marks a right answer wrong | E22: each table turned its Willow Garden card. After the turn the rose still points to the card's own top edge, so "top of the card" is a true answer, yet the key scores it as error B. "Left" also depends on where a child sits. | The response page (printed for each child) now holds a small copy of the Willow Garden Map, printed turned so its rose points to the page's left side, with a layout note that is not read aloud. The line reads "This small Willow Garden Map is turned. North is now toward the ______ of the small map." The key's card note says the table card is not turned. The built key (answer: where the rose now points; wrong: top, B) now fits. |
| packet-assessment.md:24; blank-response-page.md:49,53; key-assessment.md:16 | FIRM | part cannot run | E15 and E17 say "point to the maker / drawing place on the signed classroom map". The unit plan asks for this map, but no piece supplied it. | Added packet Card 4, the signed classroom map: an invented Room 9 map signed "Drawn by Curio Class, 2026, made in a school office", one copy for each table. Lines 14 and 16 of the response page now have a "Vermont map" blank and a "Card 4" blank. The key's card note says how they are scored. The plan's field 3 names Card 4. |
| courses/social-studies-grade-2/u01-4/key-assessment.md:15 | FIRM | paper mark with no per-child sheet | E7: the note said counters go on "the table's card", which is six children on one card, so each child's clue cannot be read. The packet says Card 2 is printed for each child. | The note now says "their own Card 2; the teacher reads each child's counter once". |
| docs/courses/social-studies-grade-2/u01-4.md:62 | FIRM | spoken ask before its card | E13: "group heard during the draft", but X13b asks about "this courtyard", which is on the exit card handed out later. | Now: "group heard 2 minutes after the mark, on the same card (six children, about 20 seconds each)". The 4 minutes are unchanged. |
| docs/courses/social-studies-grade-2/u01-4.md:71 | FIRM | cannot run in its minutes | Day 14 says "the other children's claims are heard on day 15". Day 15 hears six in 5 minutes; the other 24 at 40 seconds each would take 16 minutes. | Now: "six more children not yet heard say theirs on day 15, and every child's claim is read from the claim sheet". This matches s01-E21. |
| courses/social-studies-grade-2/u01-4/opener.md:16 | FIRM | files contradict each other | The opener says "twenty minutes of independent items"; the plan and days.csv say 22. | Changed to "twenty-two". |
| docs/courses/social-studies-grade-2/u01-4.md:81 | SOFT | load | Day 15 has 19 written answers in 22 minutes for grade 2 in week 5, with one scribe. It is tight, but each answer may be a single word or a point. | Watch at the first teaching; let a child pass any answer. |
| u01-4/blank-response-page.md; key-assessment.md (E12); record.md | SOFT | numbering | The page numbers lines 1 to 19, while the key and the record sheet use item numbers 1 to 22. E12's answer refers to "item 10", which is page line 11. | Print the item number beside each page line. |
| blank-purpose-cards.md:14 | SOFT | wording | The card says "Park map", but the plan says "the trail map". | Use one name. |
| packet-assessment.md:26; key-assessment.md:16 | SOFT | unverified | The Vermont imprint transcript is still provisional; the period imprint may read "J. H. Colton & Co.". | Read it off the full image before printing; the unit plan already requires this. |

Counts: 6 FIRM, 4 SOFT.

Items whose printed task or key changed: s01-E22 (printed task now on a turned copy printed on each child's page), s01-E15 and s01-E17 (page lines gain a Card 4 blank). The built keys are unchanged. s01-E7 changed only in its card note (counter on each child's own card).
For the layer above:
- wrongs.csv s01-X13: replace both graph-count rows (O) with:
  - "The same symbol is drawn for bench and tree in the key." (P, a key that cannot tell features apart)
  - "The bench symbol is drawn on trees or in a row along the top." (I, positions not seen)
- wrongs.csv s01-X14b: replace "The prettiest map helps with every job. (N)" with "It shows everything in the zoo.", and leave the error blank or add a register letter for "a map leaves nothing out". The section plan's E14 wrong uses the same text.
- days.csv day 13 shows: "a picture graph ... = s01-X13" no longer fits, because X13 is now a key-symbol task. Map the picture graph to s01-P13-1 and s01-E14.
- s01.md field 5 "Scoring and minutes" and field 7 "Marking": they give 20 minutes for independent tasks, items of 8/4/4/4, and 5 minutes to collect. days.csv check_min says 22 and 3, and the section uses 8/6/4/4. Align the unit text to days.csv.
- s01-X16 and s01-X16b: add a keeper tag to the stem (see the 1.2 report).
For the layers below: d015.md line 28 ("turn each table's card so the rose points left") should say that children answer on the turned copy printed on their own response page. d015.md materials should add packet Card 4, one copy for each table.

Checked:
- Agreement with s01.md items 3 and 4, the packet spec and field 7's fresh tasks, and with days.csv days 13 to 16 (minutes and check_min).
- Keys X13 to X16c and E1 to E22. On X13 the five trees and two benches are counted. X16 arithmetic: 2 × 7 = 14.
- Grade 1 blind-key patterns: each spoken ask is asked on its day, no answer is read aloud before the mark, each child has a sheet, and no page prints an answer.
- Safety: the classroom or a school part only, never home; the teacher paces, and no child must; paper only.
- Draft, feedback, revision and scoring order.

Not checked: day files (except d015.md, opened to confirm the turned-card and Card 4 findings).

The read found 6 FIRM. Fixed and re-checked:
1. blank-response-page.md and the key-assessment.md note: E22 now uses a turned copy printed on each child's page.
2. packet-assessment.md, blank-response-page.md, the key-assessment.md note and u01-4.md field 3: added Card 4, the signed classroom map.
3. key-assessment.md note: each E7 counter goes on the child's own Card 2.
4. u01-4.md day 13: E13 is heard after the mark.
5. u01-4.md day 14: the day 15 hearing now matches its minutes.
6. opener.md: 22 minutes.

Checks: unitplan.py passes for u01-4.md. plan.py: only the baselined "shape-note" FAIL lines name u01-4.md (days 13, 14 and 16). printday.py: every check item prints on a page of its own day. keypages.py: 0 lines. gate.py against its baseline: 0 failing findings and no "changed upstream" line. The new note and orphan lines are word-count notes and other units' pieces. Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-grade-2:1.4": {"courses/social-studies-grade-2/u01-4/blank-count-and-graph-sheet.md": "f9551f6aa3e98cde", "courses/social-studies-grade-2/u01-4/blank-familiar-place-map.md": "676d04c3e4921683", "courses/social-studies-grade-2/u01-4/blank-feedback-slip.md": "5953e5f3e9bd3b92", "courses/social-studies-grade-2/u01-4/blank-purpose-cards.md": "c2de6df259074c18", "courses/social-studies-grade-2/u01-4/blank-response-page.md": "04d8db1a1f444f0f", "courses/social-studies-grade-2/u01-4/blank-self-check-strip.md": "7dc3b739cf3b1088", "courses/social-studies-grade-2/u01-4/cards-exits-13-14-16.md": "79d0d4c6e84dc2ac", "courses/social-studies-grade-2/u01-4/cards-fresh-tasks-day-16.md": "eb0627e4c2e1926c", "courses/social-studies-grade-2/u01-4/cards-nested-outlines.md": "ef62c597c0056293", "courses/social-studies-grade-2/u01-4/cards-room-photograph.md": "669ba61ab9f7fac0", "courses/social-studies-grade-2/u01-4/key-assessment.md": "cc403c9242757248", "courses/social-studies-grade-2/u01-4/key-exits-13-14-16.md": "0d192e0f8369208d", "courses/social-studies-grade-2/u01-4/opener.md": "6bc590ffc230c6ea", "courses/social-studies-grade-2/u01-4/packet-assessment.md": "f2298044a6acb866", "docs/courses/social-studies-grade-2/u01-4.md": "e0d7c9ae03a12e7b"}} -->
