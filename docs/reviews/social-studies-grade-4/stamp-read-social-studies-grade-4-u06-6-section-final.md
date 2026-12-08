STATUS: PASS
Line: section social-studies-grade-4 6.6 (trusted final read)

Read cold: the section plan docs/courses/social-studies-grade-4/u06-6.md in full and every piece in courses/social-studies-grade-4/u06-6/ that is not a day file (cards-126, cards-127, practice-126, practice-127, exit-126 and exit-127 with their stimulus pages, the two building SVGs, opener, key-teacher, teacher-key), against s06.md (including F6 and the D.C. teacher note), the days.csv rows for 126 and 127, and the items.csv and wrongs.csv rows for s06-X126a to s06-X127b, the day 126 and 127 practice rows and F6. Days, part names, minutes, codes and the F6 ownership agree with the unit plan. Facts are right: the three branches and their buildings; the Arts and Industries Building opened as the national museum in 1881; D.C. has local government and presidential votes but no senators, and its delegate has no vote on final House passage. Monuments are taught as remembrance without requiring praise. As found, the section had 1 FIRM: the held Washington Monument caption gave away E127a's key. It is fixed. The verdict after the fix is PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| courses/social-studies-grade-4/u06-6/exit-127-stimulus.md:10 | FIRM | caption gives the answer away | The caption "The Washington Monument honors George Washington" supplies X127a's key, "remembering George Washington ... a structure made to honor him". s06 asks for a caption "that names its subject only", and plan field 3 asks for one "without supplying a public-use answer". | Now reads: "The Washington Monument stands in the nation's capital. Its subject is George Washington." |
| courses/social-studies-grade-4/u06-6/practice-126.md:18 | SOFT | piece and item differ | The page prints "Match one role card to a branch job", but the P126-2 stem is "Match each national action to its branch job". No piece supplies role cards or the worker, branch, level and building labels that the plan's day 126 sort uses. | Print P126-2's stem and a label-type card set, or say plainly that the piece is an adult layout guide. |
| courses/social-studies-grade-4/u06-6/cards-127.md:17 | SOFT | key material only on the day page | P127-1's key needs the drill display and "spring". Only d127's student page prints them; cards-127's bridge record gives no season. | Add the display and the record text to cards-127 or practice-127. |

Counts: 1 FIRM, 2 SOFT.

Items whose printed task or key changed: s06-X127a (held caption; the stem and key are unchanged).
For the layer above: none.
For the layers below:
- d127 reveals the held caption. Make sure no other day 127 text says the monument "honors" Washington before the exit.

Checked:
- Plan fields against s06 (F6, the D.C. note, the error register I, P and W) and the days.csv rows.
- E126 and E127 stems, keys and wrongs: one ask per line, a new building order, no given answer after the fix, error letters filed correctly.
- Practice-to-exit shape separation.
- Civic facts, and statehood stated as a fact of law with no opinion asked.
- Minutes and turns for 30 children.
- The building SVGs, which hold identities only.
- printday.py and keypages.py checks.

Not checked: day files (d127 opened only to confirm the P127-1 materials).

The read found 1 FIRM. Fixed and re-checked:
1. exit-127-stimulus.md:10, caption reworded to name its subject only.

Checks:
- unitplan.py: PASS for u06-6.md.
- plan.py: no line names u06-6.md.
- printday.py: no FAIL. keypages.py: 0 lines.
- gate.py: 0 new failing findings and no "changed upstream" line.

Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-grade-4:6.6": {"courses/social-studies-grade-4/u06-6/cards-126.md": "719bcc9074507134", "courses/social-studies-grade-4/u06-6/cards-127.md": "1762b13f0f31e386", "courses/social-studies-grade-4/u06-6/exit-126-stimulus.md": "43218750f855c4fd", "courses/social-studies-grade-4/u06-6/exit-126.md": "b9f87381585edfca", "courses/social-studies-grade-4/u06-6/exit-127-stimulus.md": "70f8da303d096970", "courses/social-studies-grade-4/u06-6/exit-127.md": "039fd148d9e91983", "courses/social-studies-grade-4/u06-6/key-teacher.md": "8b1aefb6323a344c", "courses/social-studies-grade-4/u06-6/opener.md": "8dc504a4f1082f38", "courses/social-studies-grade-4/u06-6/practice-126.md": "516e217e7e3746b6", "courses/social-studies-grade-4/u06-6/practice-127.md": "8da254c67dbc182e", "courses/social-studies-grade-4/u06-6/teacher-key.md": "5149edf4c55adeb5", "docs/courses/social-studies-grade-4/u06-6.md": "326e0ac57bf38668"}} -->
