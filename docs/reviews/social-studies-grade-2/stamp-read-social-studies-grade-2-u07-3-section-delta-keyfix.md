STATUS: PASS
RIPPLE: yes (day pages 89 and 90 and their printed rotation sheet for the seven and nine split at about 2.5 minutes each; section 7.4's day 91 takes the other fourteen)

The own diff moves the digital rotation from fifteen a day at one minute to seven on 89 and nine on 90 at about 2.5 minutes each, with the other fourteen at their day 91 showing. It does this in the rotation sheet, the exit cards and the day 89 and 90 timings, and adds the water symbol to the report page key (it feeds 7.4's E5 check). The new timings fit: 17.5 of the 19 minutes on 89, and 22.5 of the 24 practice and finish minutes on 90. The parent (s07) and the scope and sequence state the same split. Four older lines in the section plan were left at the earlier model and contradicted the new days. They are fixed.

| file:line | FIRM or SOFT | what | fix |
|---|---|---|---|
| docs/courses/social-studies-grade-2/u07-3.md:13 | FIRM | D4.3 line still said "digital on 89 and 90 in a rotation, about 15 children a day", against days 89 and 90 (seven, nine, fourteen at 91). | Now seven on 89 and nine on 90 at about 2.5 minutes each, the other fourteen at their day 91 showing (7.4). |
| docs/courses/social-studies-grade-2/u07-3.md:35 | FIRM | Digital record said "each child's own one-minute turn" on 89 and 90. | Now each rotation child's turn of about 2.5 minutes, seven on 89 and nine on 90, the other fourteen at day 91 in 7.4. |
| docs/courses/social-studies-grade-2/u07-3.md:49 | FIRM | The display was "used on 89 and 90 only", but fourteen entries are now made on 91. | Used on 89 and 90 here and at the day 91 showings in 7.4. |
| docs/courses/social-studies-grade-2/u07-3.md:80 and :95 | FIRM | Tool lines on days 89 and 90 said "one minute a child". | About 2.5 minutes a child. |
| docs/courses/social-studies-grade-2/u07-3.md:92 | SOFT | Day 90 names the digital asks X90b to X90d (key ids) while the rest of the plan names them E90b to E90d. | Use one naming. |
| docs/courses/social-studies-grade-2/u07-3.md:44 | SOFT | The F response is "each child directs a correction on their own entry" on day 91, but fourteen children have no entry before their showing. | Say the fourteen make and check their first entry at the showing. |
| courses/social-studies-grade-2/u07-3/blank-note-card-day-90.md:14 | SOFT | "Your entry: checked on the screen" can only read "not yet" for the fourteen with no turn yet, and the card is "from the rotation". | Add a line for a child whose turn comes at the showing. |

For the lower layers
- Key page key-exits-88-90.md (from items.csv): the X88 wrong answers are "The token is on the first card", while the exit now asks the child to finish a claim. Worth checking at the next key read. This is listed for the lead and was not changed here.

Fixed and re-checked
- u07-3.md lines 13, 35, 49, 80 and 95 now match the rotation sheet, the exit cards, the day 89 and 90 timings, s07 and the scope and sequence. Re-read in place.
- `python -X utf8 scripts/unitplan.py check social-studies-grade-2`: PASS (u07-3.md PASS). `python -X utf8 scripts/printday.py check social-studies-grade-2`: every check item prints on a page of its own day.

<!-- read-kind delta -->

<!-- read-hashes {"section:social-studies-grade-2:7.3": {"courses/social-studies-grade-2/u07-3/blank-claim-frame.md": "8736fb64f86cd903", "courses/social-studies-grade-2/u07-3/blank-display-sheet.md": "f8c6a5abbb40ceed", "courses/social-studies-grade-2/u07-3/blank-note-card-day-90.md": "c1de09cceeb0fc14", "courses/social-studies-grade-2/u07-3/blank-report-page.md": "0f45f0ed57a3c0bd", "courses/social-studies-grade-2/u07-3/blank-rotation-sheet.md": "81166291327704b4", "courses/social-studies-grade-2/u07-3/cards-exits-88-90.md": "bde030abb2102698", "courses/social-studies-grade-2/u07-3/cards-japan-claim-day-88.md": "7fed56e366511496", "courses/social-studies-grade-2/u07-3/cards-listener-japan-day-90.md": "d0b16db0df9c780e", "courses/social-studies-grade-2/u07-3/cards-repairs-89-91.md": "46e7dc7bba079c32", "courses/social-studies-grade-2/u07-3/key-exits-88-90.md": "0f5a3d6de5e159ea", "courses/social-studies-grade-2/u07-3/opener.md": "cd2ef6d54848096b", "docs/courses/social-studies-grade-2/u07-3.md": "1903a74af99dd961"}} -->
