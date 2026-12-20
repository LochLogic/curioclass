STATUS: PASS
Line: unit music-grades-9-to-12 03

I read docs/courses/music-grades-9-to-12/s03.md in full against frame.md, scope-and-sequence.md, data/plans/music-grades-9-to-12/days.csv (days 48 to 78), the arts progression rows mu-g9-read and mu-g9-document, UNIT-PLAN.md and the "What a read fails on" section of AGENTS.md. `python -X utf8 scripts/unitplan.py check music-grades-9-to-12` passes for s03. The day-kind counts in the header match days.csv. The assess days (64, 68, 76, 77) match days.csv. Readiness (day 48) and retrieval (day 50: mu-g9-invent and mu-g9-choose) match days.csv and the S&S row. The four works match the S&S unit 3 row. The Montgomery "named revisit" claim is true: music 3 to 5 unit 7 hears *Starburst*. No other band uses *Strum*, Handy, Pangkur or the Musette. I opened these source pages myself: the Yantra booklet page supports the ensemble, the gamelan, the place, the date, track 2, the 15:27 length and the Sumarsam commentary, and states no licence. IMSLP's Notebook page lists the Musette, BWV Anh. 126. Montgomery's own note (via cso.org) gives the 2006 origin and "layers of rhythmic or harmonic ostinati". The day 76 sitting names both exemplars and fits one adult in 45 minutes. I found no hard fault. The findings below are SOFT.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s03.md:74 | SOFT | source | The day 76 exemplar is credited plainly to "Johann Sebastian Bach, *Musette in D*, BWV Anh. 126". The Anh. numbering marks a doubtful work, and Wikipedia's Notebook article lists it among pieces with "a doubtful attribution to J. S. Bach". The plan also gives no page for its public domain line. | Write "*Musette in D major*, BWV Anh. 126 (1725 Notebook for Anna Magdalena Bach, attributed to J. S. Bach, attribution doubtful; public domain score, IMSLP `https://imslp.org/wiki/Musette_in_D_major,_BWV_Anh.126_(Bach,_Johann_Sebastian)`)". Add the same entry to field 10 Sources (line 148). |
| s03.md:21 | SOFT | source | Line 21 says the details are "as the publisher's booklet page states", but the booklet page gives no release year. AllMusic gives 2010, and Songlines lists the original label as Felmay FY 8166, July 2010. | Write "(Yantra Productions; released 2010, distributed by Felmay, FY 8166)". Keep the booklet link for the other details. |
| s03.md:20, s03.md:148 | SOFT | source | The *St. Louis Blues* rights links are site roots (NYPL Digital Collections, Duke repository), not the item's own page, so a reader cannot check the rights line on the item. The public domain fact is right: US publication in 1914. | Replace each root with the item page URL for the 1914 sheet music, and keep "public domain (US publication 1914)". |
| s03.md:122-123 | SOFT | other | Error register rows A and B each hold two different mistakes ("undated drafts" or "vague notes"; "no cadences" or "abandons the form"). This breaks "one mistake per letter". | Split each row: A undated drafts, A2 vague log notes (or a new letter G); B missing cadences, B2 abandoned form. Retag any items that cite them. |
| s03.md:133 | SOFT | timing | "Days 68, 76, 77 (~30 min)" covers about 90 products (30 maps, 30 sittings, 30 logs), which is about 20 seconds each. Field 7 asks for honest marking time. | State it per product, for example "days 68, 76 and 77: about 2 minutes a student each, about 3 hours a class in all". |
| s03.md:97 | SOFT | content | Day 54 groups *Strum* with "cyclical" form. The composer's note describes layered ostinati that form a bed under melodies, not a cyclical form like the gamelan ladrang, so the form label may confuse the binary/cyclical work on day 76. | Say "layered ostinati (repeating cells) under a melody" and keep "cyclical form" for *Ladrang Pangkur* and the blues. |

Counts: 0 FIRM, 6 SOFT.
Data fixes for the lead: none
For the layer above: none
Checked / not checked:
- Checked: the unitplan.py check (PASS); day counts, assess, readiness and retrieval days against days.csv; the S&S row's works; progression rows; cross-band uniqueness by grep; the 45-minute one-adult sitting.
- Checked by opening: the gamelan.to booklet page; IMSLP's Notebook page; Wikipedia's Notebook article; Montgomery's program note via search results (CSO, Bard); AllMusic and Songlines via search results for the 2010 year.
- Not checked: the NYPL and Duke item pages (only the roots are given); jessiemontgomery.com work page (the root loads; the /works/strum page returned 404); the Musette's form on the score itself (the plan calls it binary; I did not open the score).

The read found 0 FIRM. This is a no-edit final: nothing was changed.

<!-- read-hashes {"unit:music-grades-9-to-12:3": {"docs/courses/music-grades-9-to-12/s03.md": "61ec43344301fd82"}} -->
