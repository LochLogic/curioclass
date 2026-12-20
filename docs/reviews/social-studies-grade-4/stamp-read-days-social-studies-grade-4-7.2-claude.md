STATUS: FAIL
Line: days social-studies-grade-4 142-145

Read in full: d142 to d145 (teacher pages, at-home, student pages), against the section plan, days.csv rows, items X/P/F/K rows, sources.csv, handbacks.csv, DEFAULTS.md, ENGINES.md. Every day has a real Warm-up retrieval, a `Show: mark the page` with a scan-and-reteach move, On your own of 18 minutes (floor 10) with a five-minute retry and a named six-child group, a paper exit every child answers alone, and a Tomorrow hand-off. Minutes add to 40 each (5+5+5+18+3+4; 144: 5+10+18+3+4). Exits share no case with the lesson. One page FIRM found (day 144 treated the Makah record as lacking an "arrival date") and fixed. STATUS is FAIL only because plan.py still reports 8 `shows` FAIL lines that name practice items; they are CSV-only (see below). With that data fixed, the days read PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| days.csv rows 142 (x5), 143 (x1), 144 (x2) `shows` | FIRM | mechanical | shows names s07-P142/P143/P144, not an exit of the day or an end-of-unit item | Data fix for the lead (below); not fixable in the day pages |
| d144.md Together, On your own, Partners, student page Side 1, At home | FIRM | content | "dates arrival from today", "Neither record dates arrivals", "Arrival date: ____", "neither gives an arrival date" frame the Makah as arrivals though the card says "in their homeland" | Replaced with start-date wording; "Makah people are in their homeland, so no arrival is claimed"; student line now "Start date in the record, or unknown" |
| d142.md Together | SOFT | timing | Three marks x 30 children x about 2 s = 3 min of scanning in a 5-minute part, plus 2 min reading and comparing; tight | None |
| d142.md Teach | SOFT | timing | Locate, review, three readings, a model and an explanation in 5 minutes | None |
| d143.md On your own | SOFT | one-adult | "Review grade 3 continuity and change" is teacher talk inside the solo block (about 1 min) | None; could move into Teach |
| d143.md Teach | SOFT | content | Goal says "from the people's own accounts" but cards are summaries | Added: name the makers (a Japanese American museum, the National Archives) |
| d144.md Together/On your own | SOFT | timing | 10 min Together and 13 solo minutes cover two one-sentence cards; thin | None |
| d145.md student page | SOFT | other | Table columns differ from evidence-sheet columns the teacher page says to use | None |
| d145.md / items P145 | SOFT | ladder | West 1820 and West 2020 fragments form a de facto pair, close to the exit's paired-date shape | Data: P145 could use two different regions |

Counts: 142: 1 FIRM (CSV), 2 SOFT. 143: 1 FIRM (CSV), 2 SOFT. 144: 2 FIRM (1 fixed, 1 CSV), 1 SOFT. 145: 0 FIRM, 2 SOFT. Total 4 FIRM (1 fixed, 3 CSV-only lines groups), 7 SOFT.
Items whose printed task or key changed: none
Data fixes for the lead: days.csv `shows` for 142: "the Gold Rush drawing people from around the world", "railroads", "farms", "towns", "the Chinese Exclusion Act of 1882" = s07-P142 -> use s07-C5-5 for railroads, farms, towns; Gold Rush and Exclusion Act have no exit or end item, so add an item or narrow the goal. 143: "from the people's own accounts = s07-P143" -> s07-X143 or drop. 144: "Our own region's peoples = s07-P144 s07-X144" -> s07-X144; "recent arrivals (local thread) = s07-P144" -> s07-C5-compare or drop. Refresh check_min on rows 142 to 145.
For the layer above: goal 143 "from the people's own accounts" is unmet by any piece; reword the goal or supply a first-person source.
Checked / not checked: exit vs lesson overlap (clean); timing arithmetic per part; small group and observation (24 of 30 met in groups, all 30 by paper cues after class: 30 x 30 s = 15 min for 142/143, 30 x 40 s = 20 min for 144/145); safety and dignity; facts. Not checked: images, every item key blind.
The read found 2 FIRM in the pages. Fixed and re-checked: (1) d144 arrival wording; (2) data lines handed to the lead.
Checks after fixes: 8 FAIL lines remain, all `shows` CSV lines (142 x5, 143 x1, 144 x2); per-file daycheck 0 failures; dayshape triage none.

<!-- read-hashes {"day:social-studies-grade-4:142": {"courses/social-studies-grade-4/u07-2/d142.md": "b5733c0abb5015d4"}, "day:social-studies-grade-4:143": {"courses/social-studies-grade-4/u07-2/d143.md": "aaae54175949bae7"}, "day:social-studies-grade-4:144": {"courses/social-studies-grade-4/u07-2/d144.md": "774aa5f1d33c1527"}, "day:social-studies-grade-4:145": {"courses/social-studies-grade-4/u07-2/d145.md": "77b7f758d3dbc634"}} -->
