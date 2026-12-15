STATUS: PASS
Line: section social-studies-kindergarten 1.1

Read cold: the section plan docs/courses/social-studies-kindergarten/u01-1.md in full; every piece in courses/social-studies-kindergarten/u01-1/ (opener, readiness, record, family, cards-room, cards-exits-1-2, key-exits-1-2, both read-alouds); against s01.md in full, days.csv rows 1 and 2, items.csv rows s01-R1 to R3, X1, X1b, X2, handbacks.csv and materials.csv rows, DEFAULTS.md, ENGINES.md, dayshape shape, LESSON-DAY.md. As found, the plan runs the `sources` engine in the right order on both days with real Show: lines and teacher moves, minutes that match s01 field 5 (day 1: 12 hook, 12 check, 6 exit; day 2: 3, 8, 14, 5) and protected solo drawing. One FIRM: the day 2 Warm-up line had no retrieval a child does (the teacher reads the wall). Fixed. The pieces are sound: keys right, cards non-disclosing, "invented for practice" labels present.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/social-studies-kindergarten/u01-1.md:63 | FIRM | engine (I1) | Day 2 Warm-up "Read the wall." is the teacher reading; no child retrieves anything unless error A is widespread | Done: "Say the big question together; each child points to a wonder on the wall." (stays inside s01 field 4's "wall reading and the two-minute error A repair") |
| docs/courses/social-studies-kindergarten/u01-1.md:50 | SOFT | engine | Day 1 Together `Show: mark the page` is a finger point on page 10; a teacher cannot scan 30 small-page points reliably | Have each child lay a crayon or counter on the panel ("Ro waits", then "Ro draws") so the mark stays to be scanned |
| docs/courses/social-studies-kindergarten/u01-1.md:5 | SOFT | other | "The short bridge spans the nine practice minutes" is unclear (9 = 6 + 3 on the 20-minute route only) | "On the 20-minute route the bridge takes the 6 solo and 3 partner minutes, with 3 minutes alone kept" |
| courses/social-studies-kindergarten/u01-1/cards-room.md:8 | SOFT | other | Titled "(day 2 supported work)" but day 1 also uses its sink card (d001 Before class, print line) | "(day 1 sink card; day 2 supported work)" |

Counts: 1 FIRM, 3 SOFT.
Items whose printed task or key changed: none
Data fixes for the lead: none
For the layer above: none
For the layers below: d002 had three FIRMs (no child retrieval in the Warm-up; the On your own small group not named from day 1's exit; the goal's "one set of rules" lost from Partners), all fixed; see days-social-studies-kindergarten-01-1.md.
Checked / not checked:
- Checked: plan fields against s01 fields 2 to 10 and days.csv 1 to 2; Day 1 and Day 2 blocks against d001 and d002 (parts, minutes, Show:, role words, 20-minute routes); readiness items R1 to R3 placement and bridges (R3 on day 2, R2 day 3, R1 day 4, one a day); exits E1, E2 against items.csv and the exit cards and key; read-aloud pages cited by the days; disclosure, home and family wording; dayshape report and lesson.py check.
- Not checked: art (none exists), the Spanish family note beyond a skim, section 1.3 pieces.
The read found 1 FIRM. Fixed and re-checked:
1. u01-1.md:63, Day 2 Warm-up now has the class say the big question and each child point to a wonder on the wall. Also line 68 now says "Both follow the same turn rule: one room, one set of rules." to match the day fix.
Checks after fixes: clean (dayshape report --verbose and --plans --verbose name no day 1 or 2 and no u01-1 line; lesson.py check: 0 failures on every u01-1 file).

<!-- read-hashes {"section:social-studies-kindergarten:1.1": {"courses/social-studies-kindergarten/u01-1/cards-exits-1-2.md": "036f44793b518097", "courses/social-studies-kindergarten/u01-1/cards-room.md": "5f834489cb080dc5", "courses/social-studies-kindergarten/u01-1/family.md": "e4e103d2ceb2bb08", "courses/social-studies-kindergarten/u01-1/key-exits-1-2.md": "0484d6399d40c77d", "courses/social-studies-kindergarten/u01-1/opener.md": "f39bbcb208f4006f", "courses/social-studies-kindergarten/u01-1/readaloud-everyone-has-a-place.md": "86dc9dfdf3de2368", "courses/social-studies-kindergarten/u01-1/readaloud-two-drawing-tables.md": "8459877ccf22651e", "courses/social-studies-kindergarten/u01-1/readiness.md": "f29ddbf441c62513", "courses/social-studies-kindergarten/u01-1/record.md": "0cd2a4fec60ebbc0", "docs/courses/social-studies-kindergarten/u01-1.md": "47bc2248a23b9434"}} -->
