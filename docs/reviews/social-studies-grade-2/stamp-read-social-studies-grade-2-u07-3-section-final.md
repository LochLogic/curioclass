STATUS: PASS
Line: section social-studies-grade-2 7.3 (trusted final read)

Read in full: the plan docs/courses/social-studies-grade-2/u07-3.md and its 10 pieces in courses/social-studies-grade-2/u07-3/ (blank-claim-frame, blank-display-sheet, blank-note-card-day-90, blank-report-page, blank-rotation-sheet, cards-exits-88-90, cards-japan-claim-day-88, cards-listener-japan-day-90, cards-repairs-89-91, opener). They were judged against s07.md, days.csv for days 88 to 90, and the s07 rows of items.csv. As found, the section failed on five FIRMs. The plan claimed item 2 and placed item 4 in 7.4, the reverse of the unit plan's Owner column. On day 88 the six's spoken ask came before their exit mark on the same card. The day 89 repair card disagreed with s07-R89-1, and its model claim rested on a detail that has nothing to do with water. The Japan source contradicted 7.1's hook piece. There was no key page. All five are fixed. The minutes fit: each day is 35, and fifteen one-minute device turns fit inside the 19 minutes on day 89 and the 7 plus 17 minutes on day 90. The display stays offline and run by an adult, with no account, network or upload.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u07-3.md:28 | FIRM | contradicts layer above | The plan says it owns item 2 and puts item 4 in 7.4's table. The unit plan's Owner column and items.csv give item 4 (E14 to E19) to 7.3 and item 2 to 7.1. | Done: "Unit assessment item owned: item 4 (D4.3.K-2, on the unit plan; E14 to E19), built here and scored on 92 from retained evidence. Item 2 (D1.4.K-2) is owned by 7.1..." |
| u07-3.md:30; cards-exits-88-90.md:10 | FIRM | answer given away | The six are heard on E88b during the pairs, and they see the Alder Ford card at their turn. They talk through "boats carrying vegetables" before writing E88a's two facts. | Done: on 88 each of the six makes their own exit mark at the start of their turn, before the spoken ask. This is in the plan and on the exit piece. |
| cards-repairs-89-91.md:14 | FIRM | contradicts layer above; wrong content | The card reads "A well. A garden. A school." and models "water matters because a well and a garden are here". A garden is not water. s07-R89-1 (printed on d089) has a well, a pond and a school. | Done: the card is now "A well. A pond. A school." and the model says "...because a well and a pond are here." |
| u07-3.md:11 | FIRM | contradicts the section's sources | The plan credits the Japan facts to "the foreign ministry page read 14 November 2026". The hook piece (7.1) says that page refused an automated read and that the facts rest on row 82J1. | Done: "source row 82J1, the Statistical Handbook of Japan 2025, read November 2026". |
| (new) u07-3/key-exits-88-90.md | FIRM | no key page | No key page mapped s07-X88 to s07-X90d. | Done: the page was made, a key-pages.csv row was added, and keypages.py built it. |
| cards-japan-claim-day-88.md:14 | SOFT | source id | It cites "row 82A", but the hook card uses row 82J1. | Change it to "row 82J1". |
| u07-3.md:33 (s07-X89) | SOFT | two asks | The E89a stem asks for two things: write the fact, then write the page name. | Split it into two asks in a later item pass. |
| u07-3.md:91-92; cards-exits-88-90.md:29 | SOFT | wording | "The day's remaining 15 children" reads like a second fifteen. It is the same fifteen, spread across the practice and finishing parts. | Change it to "the rest of the day's fifteen". |
| u07-3.md:31 | SOFT | wording | E88a opens "two cards about the invented Alder Ford river barge" and then lists three fact cards. | Change it to "three fact cards from the invented Alder Ford page". |
| u07-3.md:128 | SOFT | stale | "Still to make" lists the Kestrel Bend cards, but those are 7.1's day 84 exit. | Drop them. |

Counts: 5 FIRM, 5 SOFT.

Items whose printed task or key changed: none of the item rows. One piece was changed to match a row that was not changed: s07-R89-1.
For the layer above: s07.md's field 5 daily-evidence row for 88 ("circle the supported claim ... rather than the bare restatement") differs from s07-X88 ("finish the claim with two of three fact cards"); copy the item case in. The s07.md field 10 Japan source should be row 82J1.
For the layers below: d088 should have each of the six mark the exit card before E88b.

Checked:
- Plan fields 1 to 11 against s07.md and days.csv 88 to 90.
- Items s07-X88 to X90d, R88, K88, P88, R89, K89, P89, R90, K90 and P90.
- Every piece. The Japan claim uses only the three taught facts, and its reason is marked as thinking.
- Exits: one ask, kind, key, and whether the answer is given away.
- The digital rotation: minutes, a child who only watched is recorded "not yet seen", and the device stays offline and run by an adult.
- unitplan.py, plan.py and gate.py.

Not checked: day files.

The read found 5 FIRM. Fixed and re-checked:
1. u07-3.md:28: ownership now matches the unit plan.
2. u07-3.md:30 and cards-exits-88-90.md:10: the six mark their exit card before the spoken ask.
3. cards-repairs-89-91.md:14: the card now matches R89-1.
4. u07-3.md:11: the Japan source is now row 82J1.
5. The key page u07-3/key-exits-88-90.md is made and mapped.

Checks: unitplan.py PASS for u07-3. plan.py shows only the unit-wide notes, none new. keypages.py check: 0 lines. printday.py: no FAIL. gate.py: 0 new failing lines and no "changed upstream" line. The new key page is a non-blocking orphan. Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-grade-2:7.3": {"courses/social-studies-grade-2/u07-3/blank-claim-frame.md": "8736fb64f86cd903", "courses/social-studies-grade-2/u07-3/blank-display-sheet.md": "f8c6a5abbb40ceed", "courses/social-studies-grade-2/u07-3/blank-note-card-day-90.md": "c1de09cceeb0fc14", "courses/social-studies-grade-2/u07-3/blank-report-page.md": "8b1cfb59c7d2efcb", "courses/social-studies-grade-2/u07-3/blank-rotation-sheet.md": "05936be0693b15eb", "courses/social-studies-grade-2/u07-3/cards-exits-88-90.md": "3b5912d57729c5ff", "courses/social-studies-grade-2/u07-3/cards-japan-claim-day-88.md": "7fed56e366511496", "courses/social-studies-grade-2/u07-3/cards-listener-japan-day-90.md": "d0b16db0df9c780e", "courses/social-studies-grade-2/u07-3/cards-repairs-89-91.md": "46e7dc7bba079c32", "courses/social-studies-grade-2/u07-3/key-exits-88-90.md": "0f5a3d6de5e159ea", "courses/social-studies-grade-2/u07-3/opener.md": "cd2ef6d54848096b", "docs/courses/social-studies-grade-2/u07-3.md": "6d975dda4174edc7"}} -->
