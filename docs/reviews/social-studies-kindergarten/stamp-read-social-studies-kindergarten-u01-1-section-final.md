STATUS: PASS
Line: section social-studies-kindergarten 1.1 (trusted final read)

Read the section plan docs/courses/social-studies-kindergarten/u01-1.md in full and its nine pieces (opener, readiness, record, family note, Two Drawing Tables, Everyone Has a Place, room cards, exit cards days 1 and 2, exit key), against s01.md, the days.csv rows for days 1 and 2, items.csv, wrongs.csv and parts.csv rows s01-R1 to R3, s01-X1, X1b, X2 and s01-E1, DEFAULTS.md, UNIT-PLAN.md and the ssk-asking-questions and ssk-rules-why progression rows. As found the section matched the unit on days, goals, codes, readiness items, bridges, exits, errors A and K, owned item 1 and the family note. It failed on minutes: the plan said each day runs 20 minutes but its day rows add up to 30 and the 20-minute route was missing, and the opener gave a 2/6/10/2 day and a ten-minute check, both against the unit (12/12/6 and 3/8/14/5; 20-minute route 8/8/4 and 2/5/9/4). The read-alouds are invented, labeled as pretend, show communication-aid use respectfully, and ask no child to tell anything about home or family.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/social-studies-kindergarten/u01-1.md:5 | FIRM | minutes, self-contradiction | "Each day runs 20 minutes" while day 1 rows are 12+12+6 and day 2 rows 3+8+14+5 = 30; no 20-minute route given | Now "Each day runs 20 to 30 minutes. The minutes below are the 30-minute route; on the 20-minute route day 1 runs 8, 8 and 4 and day 2 runs 2, 5, 9 and 4 (s01 field 5)." |
| courses/social-studies-kindergarten/u01-1/opener.md:12,16 | FIRM | contradicts unit | Check "in ten minutes" and a 2/6/10/2 day; unit field 5 sets 12 (8) for the check and 3/8/14/5 (2/5/9/4) | Check now twelve minutes (eight on the 20-minute route); day 1 and day 2 minutes now copied from s01 field 5 |
| u01-1.md:54,66 (added) | SOFT | checker | plan.py shape-note FAIL for days 1 and 2 | Added a "Shared shape" note to each day from the s01 goal map |
| courses/social-studies-kindergarten/u01-1/cards-exits-1-2.md:16 | SOFT | piece vs plan | Day 1 card prints only "Why does our big question matter to you?"; plan E1 also asks "What do you wonder about our room?" (card agrees with s01-X1/X1b data) | Leave; note for the card's next edit |
| u01-1.md:61; cards-room.md | SOFT | piece vs plan | Day 2 supported work asks where "a book, a cup" are used, but the four room cards (rug, sink, shelves, door) show neither | Draw a book bin on the shelves card and a cup by the sink |
| courses/social-studies-kindergarten/u01-1/readaloud-two-drawing-tables.md:78 | SOFT | piece | Suggests page 8 for later days, but day 1 does not read page 8 (plan reads 1, 2, 3, 5, 6, 7, 10) | Use page 7 only |
| items.csv s01-X2, s01-E1, s01-R2 | SOFT | one ask | plan.py one-ask FAIL: two questions in one stem (data, above) | For the layer above |

Counts: 2 FIRM, 5 SOFT.

Items whose printed task or key changed: none
For the layer above: items.csv s01-X2 and s01-E1 have two questions in one stem and s01-R2 joins "and why" (plan.py one-ask); split them as s01-X1/X1b already is (s01-X2 mark / X2b spoken why-it-matters; s01-E1 keep only "Why does that matter to you?" after the read-out compelling question).
For the layers below: none found (day files not opened).

Checked:
- Days 1 and 2 goals, codes, kinds, school days and notes against days.csv and the s01 Day list; owned item 1 and its scoring on day 9.
- Readiness items 1 to 3, their bridges (item 3 day 2, item 1 day 4) and readiness.md links to s01-R1 to R3.
- E1 and E2 against s01 field 5, items.csv and wrongs.csv; exit cards and key (day 2 key: the clear table space; brush and clay each fit one child).
- Read-alouds: invented and labeled, grade-fit captions, no home disclosure, respectful portrayal of a child using a picture-card board.
- Record sheet columns and the group-day rotation against s01 fields 5 and 7; family note in English and Spanish against s01 field 9.
- Minutes on both routes for 30 children; US spelling, no em dashes, no product names.
Not checked: day files.

The read found 2 FIRM. Fixed and re-checked:
1. u01-1.md line 5: day length now 20 to 30 minutes, with both routes' minutes from s01 field 5.
2. opener.md lines 12 and 16: check minutes and day minutes now match s01 field 5 on both routes.
Checks: unitplan.py PASS u01-1.md; plan.py shape-note lines for u01-1.md cleared (only data one-ask lines remain, above); gate.py 0 failing, 0 new lines against baseline. Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-kindergarten:1.1": {"courses/social-studies-kindergarten/u01-1/cards-exits-1-2.md": "036f44793b518097", "courses/social-studies-kindergarten/u01-1/cards-room.md": "5f834489cb080dc5", "courses/social-studies-kindergarten/u01-1/family.md": "e4e103d2ceb2bb08", "courses/social-studies-kindergarten/u01-1/key-exits-1-2.md": "0484d6399d40c77d", "courses/social-studies-kindergarten/u01-1/opener.md": "f39bbcb208f4006f", "courses/social-studies-kindergarten/u01-1/readaloud-everyone-has-a-place.md": "86dc9dfdf3de2368", "courses/social-studies-kindergarten/u01-1/readaloud-two-drawing-tables.md": "8459877ccf22651e", "courses/social-studies-kindergarten/u01-1/readiness.md": "f29ddbf441c62513", "courses/social-studies-kindergarten/u01-1/record.md": "78a21907cad6f681", "docs/courses/social-studies-kindergarten/u01-1.md": "ad7e7bbe54f093be"}} -->
