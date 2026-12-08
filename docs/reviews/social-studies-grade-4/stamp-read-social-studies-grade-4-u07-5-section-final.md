STATUS: PASS
Line: section social-studies-grade-4 7.5 (trusted final read)

Read cold: the section plan docs/courses/social-studies-grade-4/u07-5.md in full and all eleven pieces in courses/social-studies-grade-4/u07-5/ (cards-155 to cards-157, evidence-sheet, exit-155-record, exit-masters, opener, proposal-sheet, repair-cards, revision-sheet, teacher-key), judged against s07.md, the days.csv rows 155 to 157, and the items.csv and wrongs.csv rows for X155, X155b, X156, X157, RET155, P155 to P157, P2-product and the K/F repair items. Days, kinds, codes and minutes all agree with the unit plan: 155 is 10/4/22/4, 156 is 10/5/21/4, and 157 is 5/20/13/2, as days.csv and s07 give it. So do the invented School Window and Courtyard fallback, the student-chosen action, optional sending, feedback before 157 and scoring after revision. Safety and sensitivity controls hold: no disclosure, purchases, rescue or required contact. Two FIRMs were found. The ownership line overrode s07's Owner cells, and line 13 sent E157 to F/O when E157's only error is H, which contradicted line 82. Both are fixed. The verdict as found was FAIL. After the fixes it is PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/social-studies-grade-4/u07-5.md:17 | FIRM | contradicts layer above | Claimed P1 and said "The skeleton's last-teaching allocation governs the older Owner cells". s07 gives P1 to 7.4 and P2 to 7.4 and 7.5. | Now reads: "P2, shared with 7.4: policy/challenge/opportunity preparation and the revised proposal. P1 is 7.4's; 155 and 157 apply its policy stages." (done) |
| docs/courses/social-studies-grade-4/u07-5.md:13 | FIRM | self-contradiction | "E157 F/O and unresolved Q land in 158". E157's error is H, and line 82, the H row and s07 send H and unresolved Q to 158. | Now reads: "E157 H, unresolved Q and any still-flagged F/O land in 158's ten minutes." (done) |
| courses/social-studies-grade-4/u07-5/teacher-key.md:19 | SOFT | key error letter (built) | X155's wrong answer "No author or date can be found" is tagged R. s07 and the plan give H for E155, and the plan says a missing date gets a sourcing cue, not a forced letter. No score changes. | wrongs.csv s07-X155: change to the s07 wrong, "The class's liking proves the advice" (H), or drop the letter (For the layer above). |
| courses/social-studies-grade-4/u07-5/repair-cards.md:13 | SOFT | piece incomplete | The generic feature table does not carry the plan's repair records (hallway grit, loose mat, room sign, doorway label, full board, ten minutes). Those print only from items K155-R to F157. | List those item ids in the piece, or say that the days print them. |
| courses/social-studies-grade-4/u07-5/exit-masters.md:38 | SOFT | layout | X155b comes after day 157, away from X155, which shares its record. | Move the X155b block under X155. |
| docs/courses/social-studies-grade-4/u07-5.md:25 | SOFT | weak exit (aligned up) | E155 asks for the author and date that the card prints, so a child can pass it by pointing. The wording is s07's. | None in the section. |
| courses/social-studies-grade-4/u07-5/cards-156.md:13 | SOFT | piece thin | cards-156 and cards-157 hold only directions. The Florida and Japan reference records the plan asks to reprint (field 11) live only in 7.4's cards. | Name cards-153 and cards-154 as the reprint in the 156 and 157 Before-class lines. |

Counts: 2 FIRM, 5 SOFT.

Items whose printed task or key changed: none
For the layer above: wrongs.csv s07-X155: error R does not fit, and s07 gives H with the shown wrong "the class liking the advice proves it". Align the row with s07.
For the layers below: none

Checked:
- Days 155 to 157 against days.csv and s07: kinds, goals, codes, minutes, the read 5 / revise 20 / share 13 / exit 2 split, retrieval RET155 and its miss route.
- Exits E155, C155, E156 and E157 against items.csv: one ask each, key credits, nothing rehearsed in practice.
- P2-product scoring after revision, on its own 0 to 2 record.
- Proposal and revision sheets have a place for each component.
- Safety and sensitivity: student-chosen cause, no disclosure, optional sending, school rules.
- Share round arithmetic: 2 + 4.5 + 6.5 = 13 minutes.
- unitplan.py, plan.py, printday.py, keypages.py and gate.py.

Not checked: day files.

The read found 2 FIRM. Fixed and re-checked:
1. u07-5.md line 17: the ownership line now aligns with s07 (P2 shared with 7.4; P1 is 7.4's).
2. u07-5.md line 13: E157's routing now says H, unresolved Q and any still-flagged F/O.

Checks: unitplan.py PASS for u07-5.md. plan.py's only lines for these days are the existing day 155 and 156 "shows names s07-P155/P156" lines, which are day-file baseline items and not section files. printday.py and keypages.py show no FAIL. gate.py has 0 new failing lines and no "changed upstream" line. Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-grade-4:7.5": {"courses/social-studies-grade-4/u07-5/cards-155.md": "fc49020844a2ddd5", "courses/social-studies-grade-4/u07-5/cards-156.md": "b49205b365e4d15d", "courses/social-studies-grade-4/u07-5/cards-157.md": "acee9d34744cd674", "courses/social-studies-grade-4/u07-5/evidence-sheet.md": "a7a3ce270d4e53a9", "courses/social-studies-grade-4/u07-5/exit-155-record.md": "6e6870a85fa030cb", "courses/social-studies-grade-4/u07-5/exit-masters.md": "98d6e6ea7741dc83", "courses/social-studies-grade-4/u07-5/opener.md": "494681ca4068ca3f", "courses/social-studies-grade-4/u07-5/proposal-sheet.md": "b1c95732618d0bf2", "courses/social-studies-grade-4/u07-5/repair-cards.md": "08b3b18c615ee8d8", "courses/social-studies-grade-4/u07-5/revision-sheet.md": "5105806ba3c5ccdb", "courses/social-studies-grade-4/u07-5/teacher-key.md": "9ed84c1434859495", "docs/courses/social-studies-grade-4/u07-5.md": "ef2530b8e3bf50ed"}} -->
