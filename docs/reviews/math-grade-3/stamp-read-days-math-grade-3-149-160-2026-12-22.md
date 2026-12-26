STATUS: PASS
Line: days math-grade-3 149-160

Read cold, in full: the twelve day pages d149 to d160 in courses/math-grade-3/u08-3/, their key (key-check-three.md), their days.csv, items.csv, wrongs.csv, handbacks.csv, materials.csv and errors.csv rows, u08-3.md in full, and the course-level lines of scope-and-sequence.md, s08.md and frame.md. As found: 2 FIRM, both an exit question that no line of its own lesson taught. Both are fixed in the day page. No item, key or data row changed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d158.md:39 | FIRM | ladder | The exit sC-X158 asks how doubling finds eight eights. The lesson taught only adding a row (5 sevens and 1) and removing a row (10 eights less 1). Doubling appears only in the private key, as one possible answer to sC-P158-9. | Fixed. Added to Together: "Then have all draw three rows of six and copy them below. Double 18 to name six rows as 36." Matching line in At home, Build. The numbers do not give the exit's 32 or 64. |
| d155.md:36 | FIRM | ladder | The Compare exit sC-P155-X2 asks for the sign between two fractions with the same denominator. The Compare repair (sC-P155-7) has the same numerator and no sign, and no line taught reading the sign, which is error U's need. | Fixed. Added: "For Compare also reopen letter o on the returned page. Mark both runs on equal lines. Open the sign toward the longer run." Uses the child's own returned day 153 work. |
| d149.md:19 | SOFT | other | "Use Check 2 to choose strips for uneven jumps or matched lengths for changed wholes" is hard to act on at 7 a.m. | "If no Check 2 notes are at hand, give everyone equal strips." |
| d151.md:8 | SOFT | other | The blank claim cards (line 19) are not in materials. | Add "One blank scrap card per child." |
| d152.md:19 | SOFT | one-adult | 45 squares x 30 children is 1,350 squares, and one-inch tiles 13 wide do not fit a letter-size grid. The key accepts a marked cover, so the check still runs. | "Use a grid at least 13 squares across and squares cut to match it. Marking each grid square also counts as tiling." |
| d153.md:27 | SOFT | timing | Extra time is allowed, but the day has no finish block (day 152 has ten minutes). | Say when: "Finish at another quiet time the same day." |
| d154.md:44 | SOFT | one-adult | "A drawing you reveal" means up to six route drawings, and Before class does not ask for them. | Before class: "Sketch one answer drawing per route in use." |
| d154.md:110 | SOFT | other | Item 10 is a Tiles job but prints under the Steps heading. The Tiles line does say "Use 7 and 10". | Print item 10 under Tiles. |
| d155.md:44 | SOFT | one-adult | Same missing reveal drawings, up to eight routes. | Same line in Before class. |
| d156.md:55 | SOFT | other | The exit needs a drawn floor, and grid paper is not mentioned for the exit. | "Give fresh grid paper." |
| d160.md:19 | SOFT | other | Three cards per child, but line 43 uses three for a fresh trail and line 45 needs one per stop with backs used for checks. | Prepare six cards, or make line 43's trail item 8. |
| d160.md:55 | SOFT | handoff | Children keep the exit slip, but the handoff must append changes through day 160. | "Jot the open need on the handoff record as you pass." |

Counts: 2 FIRM, 10 SOFT. Per day (FIRM/SOFT): 149 0/1, 150 0/0, 151 0/1, 152 0/1, 153 0/1, 154 0/2, 155 1/1, 156 0/1, 157 0/0, 158 1/0, 159 0/0, 160 0/2.

**Could a substitute teach it at 7 a.m. from the page alone?** Yes for all twelve. The least ready are 152 (squares to cut), 154 and 155 (a route per child, chosen from Check 3 papers already in the folders). None would stop the class.

**Where each exit was taught** (line in the day file)

| Exit | Taught by |
|---|---|
| sC-X149 | line 31, half crease; line 39, one fourth fold on D moved to a number line |
| sC-X150 | line 45, 3/2 against 3/4 on one line (same numerator, new sizes) |
| sC-X151 | line 31, two new steps take up one third's exact length |
| sC-X154 (Rows), sC-P154-X1 (Facts) | line 36 |
| sC-P154-X2 (Tiles), sC-P154-X3 (Steps) | line 38; line 44, the subtracting second step |
| sC-P154-X4 (Trade), sC-P154-X5 (Join) | line 40 |
| sC-X155, sC-P155-X1 (Name), sC-P155-X2 (Compare) | line 36 (Compare only after the fix) |
| sC-P155-X3 (Clock), sC-P155-X4 (Plot), sC-P155-X5 (Mass) | line 38; line 44, the reversed jump and the subtraction |
| sC-P155-X6 (Shape), sC-P155-X7 (Edge) | line 40 |
| sC-X156 | line 39, a second cut through the bend and the outside walk |
| sC-X157 | line 39, packs first; line 45, balance and rounded check |
| sC-X158 | line 39 (only after the fix) |
| sC-X159 | line 39, story C: ring groups to find the bag count |
| sC-X160 | line 27, one total with two divisors; line 31, cover a factor |

Days 152 and 153 are checks and have no exit ticket.

**Answers in sight during the exit.** None found. No student page, story card or exit box prints an exit's answer. Practice is cleared or models put away before every exit. On day 152 products and division share facts, but the strips are separate and closed in turn.

Items whose printed task or key changed: none
Data fixes for the lead: none
For the layer above: none
Checked / not checked:
- Checked: every part's minutes against 60, turns and hand-backs for 30 children, the clock, line and shaded figures by coordinates, sums in the teacher lines, hand-offs, routes against error letters.
- Checked: every answer in the keys was looked over, not blind solved.
- Not checked: how the figures look, the built PDF, the course gate (the lead runs it).

The read found 2 FIRM. Fixed and re-checked: 1. d158.md:39 and :68, doubling taught before its exit. 2. d155.md:36, sign and same-size comparison added to the Compare route.
Mechanical checks after the fixes: lesson.py check on these twelve days, 0 failures (NOTE lines only: 152, 153, 160). printday.py clean. keyprep.py has no fault in u08-3 (its 6 course faults are in other sections). dayshape.py names none of these days. The unfiltered lesson.py check crashed on a grade 2 temp PDF (d074, PermissionError) before reaching grade 3, so the same checker was run on these days alone with its own temp folder.


<!-- read-hashes {"day:math-grade-3:149": {"courses/math-grade-3/u08-3/d149.md": "62ff4a10019dde06"}, "day:math-grade-3:150": {"courses/math-grade-3/u08-3/d150.md": "f1e5c925afb645fa"}, "day:math-grade-3:151": {"courses/math-grade-3/u08-3/d151.md": "110ec0903fc47ca7"}, "day:math-grade-3:152": {"courses/math-grade-3/u08-3/d152.md": "2db7c9cc065bd2e6"}, "day:math-grade-3:153": {"courses/math-grade-3/u08-3/d153.md": "7f8715bff977db90"}, "day:math-grade-3:154": {"courses/math-grade-3/u08-3/d154.md": "f2ce0fbf44330c70"}, "day:math-grade-3:155": {"courses/math-grade-3/u08-3/d155.md": "3cbf85653fb7a834"}, "day:math-grade-3:156": {"courses/math-grade-3/u08-3/d156.md": "74829c21078d2007"}, "day:math-grade-3:157": {"courses/math-grade-3/u08-3/d157.md": "e55d8488c09638b1"}, "day:math-grade-3:158": {"courses/math-grade-3/u08-3/d158.md": "7d245d06fe4be454"}, "day:math-grade-3:159": {"courses/math-grade-3/u08-3/d159.md": "f90ee22a830bd6c6"}, "day:math-grade-3:160": {"courses/math-grade-3/u08-3/d160.md": "64714d33297b64d3"}} -->
