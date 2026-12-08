STATUS: PASS
RIPPLE: none

Small-change re-check of section 5.2. Item s05-P94b in items.csv now has the answer "...along the coast from Florida to Newfoundland, arrowhead at Newfoundland" and the steps "tail at France | across the Atlantic | arrowhead at Newfoundland". These match the u05-2.md plan (line 71), cards-day94-routes.md (lines 21, 23, 29), the Newfoundland dot on blank-day94-map.md (line 18), opener.md (line 17), the U5L note in sources.csv and d094.md. The stem and samples are unchanged and still consistent. The one wrongs row (B, "The arrowhead is at France.") still fits. P94b is not on key-exits-93-96.md, which holds only the exit items. "New Brunswick" no longer appears anywhere in the section, s05.md or the plan CSVs. The layer-above diff changes s05.md on days 118 and 120, dossier A and the Mourt's/U5Y lines, and changes sources rows U5L (a note is added), U5Y and U6R. None of these touches days 93 to 96, the s05.md rows for days 93 to 96, or items M2, M3, E93 to E96. No 5.2 file cites Mourt's Relation, U5Y or U6R. `python -X utf8 scripts/unitplan.py check social-studies-grade-3` passed every file, u05-2.md and s05.md included, and exited 0.

| file:line | FIRM or SOFT | what | fix |
|---|---|---|---|
| docs/courses/social-studies-grade-3/u05-2.md:11, 71, 127 | SOFT | The plan spells the name "Verrazano"; the cards, item, sources and day page spell it "Verrazzano". opener.md:36 already notes the difference, so it is known and nothing is contradicted. | Optional: change the plan's spelling to Verrazzano to match. Not done here. |

No FIRM findings, so nothing was edited.

## The full read this re-check completes (its one FIRM, s05-P94b, is now fixed)

Line: section social-studies-grade-3 5.2 (trusted final read)

Read cold, in full: docs/courses/social-studies-grade-3/u05-2.md and its pieces in courses/social-studies-grade-3/u05-2/ (opener.md, cards-day93-reasons.md, cards-day94-routes.md, blank-day94-map.md, cards-day95-accounts.md, cards-day96-maps.md, cards-exits-93-96.md, key-exits-93-96.md), against s05.md, days.csv days 93 to 96, items.csv s05-E93 to s05-P96e and M2 to M4b, sources.csv U5H, U5L, U5N, U5R1, U5T, U5AK. Found 3 FIRM. Two were fixed in the section. The third, a route fact the source does not support, is fixed in the plan and pieces, but item s05-P94b still keys it, so the read stays FAIL until that row changes.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u05-2.md:94; cards-day96-maps.md:10-23; opener.md:19,35 | FIRM | contradicts layer above | Day 96's worked pair was an invented map pair ("no early map was read"). s05.md:58 and :112 now require a crop of Smith's map (U5AK) beside a current map as the worked pair, and M4b is judged from that record. Day 96 taught no real early 1600s map (days.csv goal). | Done: the worked pair is now the U5AK crop of Smith's map beside a current map. Shared: the Charles River. Changed: English names (Cambridge near today's Portland, Maine), drawn villages, few signs of the nations (Z). The rights line is a browser check. Ferry Bay stays as the made-up pairs crop. u05-2.md:12, :32 and field 11 match. |
| u05-2.md:30 | FIRM | self-contradiction | E94 says "The class traced Verrazano and Smith"; day 94 traces Verrazano and Hudson. | Done: "Verrazano and Hudson". |
| u05-2.md:71; cards-day94-routes.md:21,23,29; blank-day94-map.md:18; opener.md:17 | FIRM | claim the source does not support | Verrazzano's 1524 coast is given as "Florida to New Brunswick (DCB, U5L)". The DCB biography (opened 2026-12-08) says "from Florida to Newfoundland" and "coasted north as far as Nova Scotia", Cape Breton. It never names New Brunswick. | Plan and pieces now say Newfoundland. Still open above: s05-P94b's answer and steps say "arrowhead at New Brunswick" (see For the layer above). |
| u05-2.md:11 | SOFT | stale mark | "the dates and routes are source to check", but U5L and U5T source them. | Drop the clause. |
| blank-day94-map.md:20,23 | SOFT | clarity | Two dots at New York Bay. New Netherland is drawn "south of Plymouth", while P94f keys southwest (south is credited). | Use one dot; say "southwest of Plymouth". |
| cards-exits-93-96.md:14-17 | SOFT | one ask | E93 and E93b are two asks on one card (as s05.md:109 sets them). | None in the section. |
| cards-exits-93-96.md:27 | SOFT | locate-only | E95's plain summary lists the details the key credits. This is acceptable for a source-reading exit, but it can be passed by locating. | Optional: shorten the summary to the old words read aloud. |

Counts: 3 FIRM, 4 SOFT.

Items whose printed task or key changed: s05-P94b (its blank map's end dot is now Newfoundland; its key row still says New Brunswick).
For the layer above: items.csv s05-P94b: answer "An arrow from the France dot across the Atlantic to the coast, then along the coast from Florida to Newfoundland, arrowhead at Newfoundland."; steps "tail at France | across the Atlantic | arrowhead at Newfoundland". sources.csv U5L note: add "DCB Verrazzano: sailed the coast from Florida to Newfoundland, north as far as Nova Scotia and Cape Breton".
For the layers below: d094 (Verrazzano ends at Newfoundland, not New Brunswick); d096 (worked pair = U5AK Smith crop beside a current map; each child records one shared feature and one changed label on the relationship strip = the M4b record; the gate's day 96 note "names 1616, 1624"); d094 New Netherland southwest of Plymouth.

Checked:
- Agreement with s05.md fields 2, 5 (M2, M3, M4/M4b owners, rows 93 to 96, goal map), days.csv 93 to 96, and the items' stems and keys.
- Every piece the days use; the facts against sources.csv. The DCB Verrazzano page was re-read online.
- Exit items E93 to E96b: one ask, a new case, the key.
- Safety and sensitivity: no "discovered", nations named, Smith's slur kept out.
- Minutes: 40 each day (93: 5+5+8+10+10+2; 94: 10+5+8+10+5+2; 95: 5+5+10+10+8+2; 96: 10+12+10+6+2).
Not checked: day files.

The read found 3 FIRM. Fixed and re-checked: (1) day 96 worked pair = Smith map crop (u05-2.md, cards-day96-maps.md, opener.md); (2) E94 "Hudson" (u05-2.md); (3) Verrazzano to Newfoundland (u05-2.md, cards-day94-routes.md, blank-day94-map.md, opener.md). Fix 3 is incomplete until s05-P94b changes above.
Checks: unitplan.py PASS (u05-2.md). plan.py: only the pre-existing baseline shape-note lines for days 93 to 96. printday.py and keypages.py: no FAIL beyond the known s05-S1..S8 lines. gate.py: no new failing lines and no "changed upstream"; one new NOTE (d096 does not use 1616, 1624: for the day). Result after fixes: FAIL (s05-P94b above).

<!-- read-hashes {"section:social-studies-grade-3:5.2": {"courses/social-studies-grade-3/u05-2/blank-day94-map.md": "10a73f796090066a", "courses/social-studies-grade-3/u05-2/cards-day93-reasons.md": "72f328884b228e09", "courses/social-studies-grade-3/u05-2/cards-day94-routes.md": "06830d37ecedaa15", "courses/social-studies-grade-3/u05-2/cards-day95-accounts.md": "ebdeb115033565b1", "courses/social-studies-grade-3/u05-2/cards-day96-maps.md": "429983b986f39e57", "courses/social-studies-grade-3/u05-2/cards-exits-93-96.md": "da6eab0fab3951d2", "courses/social-studies-grade-3/u05-2/key-exits-93-96.md": "43430440b342b361", "courses/social-studies-grade-3/u05-2/opener.md": "300487d58da9fe21", "docs/courses/social-studies-grade-3/u05-2.md": "7319b59393c5f11a"}} -->
