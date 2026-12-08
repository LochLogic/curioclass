STATUS: PASS
Line: section social-studies-grade-3 5.2 (trusted final read)

Read in full: the section plan u05-2.md and its 8 pieces (opener, day 94 blank map, the cards for days 93 to 96, and the exit cards and key for days 93 to 96). Judged against s05.md, days.csv rows 93 to 96, items.csv, wrongs.csv, materials.csv, sources.csv (U5H, U5L, U5N, U5T, U5R1, U5AK), DEFAULTS.md and UNIT-PLAN.md. The facts checked out against the ledger: Verrazzano from Florida to Newfoundland in 1524, Hudson at New York Bay in 1609, New Amsterdam in 1625, Smith's lines, and Smith's map in its 1635 printing with Cambridge near Portland. Every day totals 40 minutes. As found, 2 FIRM: the section contradicted itself on the day 96 repair pair, and the pieces' printed label contradicted the plan and the unit plan. Both are fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u05-2.md:40 | FIRM | contradicts itself | Field 4 gives C's day 96 repair as "a fresh pair". Day 96 (line 93) and cards-day96-maps.md reuse the day 95 Lantern Beach pair. | Now reads "the day 95 pair again, the invented Lantern Beach flyer and the town's own page". |
| cards-exits-93-96.md:10; cards-day93-reasons.md:10; cards-day96-maps.md:10 | FIRM | contradicts layer above | These pieces print "made up, for practice". The plan (line 5) and s05.md field 5 require "invented for practice". | Changed to "invented for practice". |
| u05-2.md:31 | SOFT | data copy | The E95 stem quoted, "What do both show about people using the land? Give one detail from each.", differs from items.csv s05-E95 ("What does each show about the land?"). It follows s05.md. | See the layer above. |
| u05-2.md:71 | SOFT | spelling | The plan spells it "Verrazano". The pieces and items spell it "Verrazzano". | Use "Verrazzano". |
| u05-2.md:94, 127 | SOFT | stale | The plan still asks for a browser check of the scan's rights line. U5AK records that check as done on 2026-12-08 (credit the Leventhal Map and Education Center). | Drop the check and name the credit. |
| u05-2.md days 94, 96 | SOFT | repair size | The first-part repairs run 10 minutes. DEFAULTS caps a warm-up repair at 5 minutes. The unit plan allows ten for Z and C. | Leave as is, or name the part as the warm-up plus the first part. |
| u05-2.md days 93 to 96 | SOFT | mechanical | plan.py reports shape-note FAIL on each day (no "Shared shape" note). This was already in the baseline. | Add a shared-shape note per day. |

Counts: 2 FIRM, 5 SOFT.

Items whose printed task or key changed: none
For the layer above:
- s05.md day 95 exit row: align the stem with items.csv s05-E95, or the item with the unit plan. They differ: "What do both show about people's use of the homeland?" against "What does each show about the land?"
For the layers below: day files d093 to d096 were checked and carry neither old wording. Nothing else.

Checked:
- days, kinds, codes and minutes: 40 each day
- E93, E93b, E94, E95, E96 and E96b against items.csv and wrongs.csv
- that teaching cases avoid the exit content (tools and corn, Cabot, the U5R1 lines, Gull Point)
- source facts against the ledger
- sensitivity: nations in the present tense, a harsh word in Smith left out, no "discovered"
- materials
Not checked: day files.

The read found 2 FIRM. Fixed and re-checked:
1. u05-2.md field 4, row C: the repair pair wording.
2. The print label in three pieces, now "invented for practice".
Checks: unitplan.py PASS u05-2.md; plan.py shows only the baseline shape-note lines for u05-2.md; gate.py found 0 new failing lines and no "changed upstream" line. Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-grade-3:5.2": {"courses/social-studies-grade-3/u05-2/blank-day94-map.md": "a6876e18cf8b0aeb", "courses/social-studies-grade-3/u05-2/cards-day93-reasons.md": "e57926a251a4e01f", "courses/social-studies-grade-3/u05-2/cards-day94-routes.md": "06830d37ecedaa15", "courses/social-studies-grade-3/u05-2/cards-day95-accounts.md": "ebdeb115033565b1", "courses/social-studies-grade-3/u05-2/cards-day96-maps.md": "0cfef7a16f0a484d", "courses/social-studies-grade-3/u05-2/cards-exits-93-96.md": "6fdb29a76b43b342", "courses/social-studies-grade-3/u05-2/key-exits-93-96.md": "43430440b342b361", "courses/social-studies-grade-3/u05-2/opener.md": "59553e6ba2666106", "docs/courses/social-studies-grade-3/u05-2.md": "33909e6cb81de209"}} -->
