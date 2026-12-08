STATUS: FAIL
Line: section social-studies-grade-3 5.2 (trusted final read)

Read cold: the section plan docs/courses/social-studies-grade-3/u05-2.md in full and every piece of the node (opener, cards-day93-reasons, cards-day94-routes, blank-day94-map, cards-day95-accounts, cards-day96-maps, cards-exits-93-96, key-exits-93-96), against s05.md, the days 93 to 96 rows of days.csv, items s05-E93 to s05-E96b, s05-P93a to s05-P96e and s05-M2 to s05-M4b, sources.csv U5H, U5L, U5N, U5R1 and U5T, and the course pages. As found the section had three FIRMs. Two were fixed in the plan. First, fields 1 and 11 said the pairs trace John Smith on day 94, but the day 94 row, the pieces and the items use Henry Hudson. Second, the plan's E93 card said the ship sailed west "because its owners hope to trade", which gives away E93b, and it did not match the printed card. The third cannot be fixed here. MA.3.T3.3 asks children to compare "an early 1600s map of New England" with a current one, and s05.md field 5 judges it from Smith's map. But sources.csv U5N cuts the 1616 map, so day 96 and E96 use only invented map pairs and that part of the standard is never taught. The section stays FAIL until the source is added or the owner rules on it. All keys were checked against their cards and are fair. Minutes add up (40 each).

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/social-studies-grade-3/u05-2.md:11 and :127 | FIRM (fixed) | self-contradiction | Field 1 and field 11 said the pairs trace John Smith. The day 94 row (line 72), cards-day94-routes.md and s05-P94c have Henry Hudson, and Smith's 1614 voyage is unsourced (U5L). | Changed "John Smith (pairs)" to "Henry Hudson (pairs)", "Smith in pairs" to "Hudson in pairs", and "Verrazano's and Smith's routes" to "Verrazano's and Hudson's routes". |
| docs/courses/social-studies-grade-3/u05-2.md:29 | FIRM (fixed) | plan vs piece; answer given away | The plan's E93 card said "sails west because its owners hope to trade", which hands E93b ("Why did the ship sail west?") its answer. It also differed from the printed card. | Replaced the plan's card text with the printed card: "Before a ship sailed west, its owners loaded it with tools. They wanted to bring other goods home. At a coast where people already lived, the sailors traded some tools for corn." |
| docs/courses/social-studies-grade-3/u05-2.md:12, :32, :94 | FIRM (not fixable here) | standard part untaught; contradicts unit plan | MA.3.T3.3 asks for "an early 1600s map of New England" beside a current one. s05.md field 5 (E96 row; the MA.3.T3.3 row and M4b) uses Smith's map. Day 96 and E96 use invented maps only, because sources.csv U5N cuts the 1616 map. | Needs a change above (see below). After that, day 96's worked pair and the E96 Coast Exit Pair use real crops of the map. |
| courses/social-studies-grade-3/u05-2/blank-day94-map.md:23 | SOFT | geography | Places New Netherland (New Amsterdam) "south of Plymouth". It lies west-southwest, so a child who says "west" is right. | "southwest of Plymouth". Item row P94f (practice) is listed above. |
| docs/courses/social-studies-grade-3/u05-2.md:40 with courses/social-studies-grade-3/u05-2/cards-day96-maps.md:14 | SOFT | repair not fresh | Field 4 says the C repair uses "a fresh pair", but day 96 reuses day 95's Lantern Beach flyer and town page. | Give day 96 a new invented pair (another beach or park). |
| docs/courses/social-studies-grade-3/u05-2.md:31 | SOFT | copy of data | E95 stem "What do both show about people using the land? Give one detail from each." differs from s05-E95 "What does each show about the land?". | Copy the item stem. |
| docs/courses/social-studies-grade-3/u05-2.md:69 | SOFT | plan vs piece | The Z repair's second account is "from the nation who lives there (invented)". The piece uses an unnamed townsperson, and the opener says no Native nation is made up. | "one from a townsperson who lives there (made up)". |
| courses/social-studies-grade-3/u05-2/cards-day93-reasons.md:10 (and the other card pieces) | SOFT | label wording | Pieces print "made up, for practice"; the plan line 5 and s05.md say "invented for practice". | Align the wording. |

Counts: 3 FIRM, 5 SOFT.

Items whose printed task or key changed: none
For the layer above:
- sources.csv: read and add a public-domain scan of John Smith's 1616 map of New England (for example from the Library of Congress map collection) as a checked row. Then day 96 and E96 can use crops of it, as s05.md field 5 and MA.3.T3.3 require. Otherwise the owner should record in s05.md field 5 that MA.3.T3.3's map part is taught and judged on invented maps.
- items s05-P94f: answer "South" for New Netherland from Plymouth. Change it to "Southwest" and credit "west" or "south".
- s05.md field 5 Owner column (every row says section 5.1): M2, M3, M4 and M4b are 5.2's.
For the layers below: none

Checked:
- Days 93 to 96 against days.csv and the goal map; minutes 40 each.
- Exit cards against keys: E93/E93b (trade inferred, not stated), E94 Cabot, E95 (the U5R1 lines held back from teaching), E96/E96b (labels on each map).
- Rule 4: Salt Cove and Fern Point avoid tools and corn; worked map pairs differ from the exit pair.
- Facts: Verrazzano 1524 (U5L), Hudson 1609 and New Amsterdam 1625 (U5T), Quebec 1608, Smith 1616 lines (U5N), Massachusett page (U5H). Smith's harsh word is withheld.
- Sensitivity: "discovered" not used; Native nations in the present tense; no role play.
Not checked: day files.

The read found 3 FIRM. Fixed and re-checked:
1. u05-2.md:11 and :127, Smith changed to Hudson as the pairs' explorer.
2. u05-2.md:29, the E93 card text replaced with the printed card (no longer gives E93b away).
3. Not fixed: the MA.3.T3.3 early 1600s map (needs a source above).
Checks: unitplan.py PASS u05-2.md. plan.py: only the baseline "shape-note" FAIL lines for days 93 to 96, unchanged. printday.py and keypages.py: no FAIL. gate.py: 0 failing findings, no new "changed upstream" line. Result after fixes: FAIL (one FIRM needs the layer above).

<!-- read-hashes {"section:social-studies-grade-3:5.2": {"courses/social-studies-grade-3/u05-2/blank-day94-map.md": "71b01f4c788164c4", "courses/social-studies-grade-3/u05-2/cards-day93-reasons.md": "72f328884b228e09", "courses/social-studies-grade-3/u05-2/cards-day94-routes.md": "38db50c915f1c25e", "courses/social-studies-grade-3/u05-2/cards-day95-accounts.md": "ebdeb115033565b1", "courses/social-studies-grade-3/u05-2/cards-day96-maps.md": "0076ff7b6152c670", "courses/social-studies-grade-3/u05-2/cards-exits-93-96.md": "da6eab0fab3951d2", "courses/social-studies-grade-3/u05-2/key-exits-93-96.md": "43430440b342b361", "courses/social-studies-grade-3/u05-2/opener.md": "1a02a4edde762130", "docs/courses/social-studies-grade-3/u05-2.md": "637165ff0eeb8cf2"}} -->
