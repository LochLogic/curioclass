STATUS: PASS
Line: unit media-arts-grades-9-to-12 04

Read `docs/courses/media-arts-grades-9-to-12/s04.md` cold with `plan_facts.py` against `frame.md`, `scope-and-sequence.md`, `days.csv`, `data/progressions/arts.csv`, `docs/courses/arts/APPROACH.md`, `docs/courses/arts/STANDARD.md`, `docs/agents/lenses/arts.md`, `docs/courses/UNIT-PLAN.md`, and `data/standards/ncas-performance-standards-words.txt`. As found, the unit plan agreed with the layers above on days 79 to 116, kinds, owned standards (`MA:Cr3.1.Ia`, `MA:Cr3.1.Ib`, `MA:Re8.1.I`, `MA:Re9.1.I`), day 80 and day 87 retrievals, kept public domain radio candidate (*Americans All, Immigrants All*, 1938 to 1939, U.S. Office of Education, day 82), four works with living-maker dates as of December 2026, day 112 four-circle screening arithmetic (40 of 45 min, paper strips with live sound scores equal devices), step-card withdrawal on day 92, and safety/sensitivity controls, but failed `unitplan.py check` on the 1,600-word prose cap (2,344 words). After trimming repetition cleanly (and replacing two imprecise source URLs in passing), `unitplan.py check` passes with 0 failures.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/media-arts-grades-9-to-12/s04.md:- | FIRM | word cap | 2,344 words outside fields 4, 5, 6 and the day list (cap 1,600), failing `unitplan.py check` | Trimmed repetitive phrasing across the section-break note and fields 2, 3, 7, 8, 9 and 10 while keeping plain sentences, all required facts, rights lines, consent/18+ rules and safety controls |
| docs/courses/media-arts-grades-9-to-12/s04.md:17,19,149 | SOFT | sources | Cited `gutenberg.org` for a 1938 radio audio series and `criterion.com` (commercial distributor) instead of a film archive page for *La Ciénaga* | Replaced with `archive.org` for the radio series and `moma.org`/`idfa.nl` for *La Ciénaga* while trimming fields 2 and 10 |
| docs/courses/media-arts-grades-9-to-12/s04.md:140 | SOFT | safe use | Listed charcoal damp-wipe rule with "(not used in Unit 4)" boilerplate | Removed inapplicable charcoal clause while trimming field 8 |

Counts: 1 FIRM, 2 SOFT.

For the layer above: none.
For the layers below: resolve exact item/episode URLs for Martel, Faye, *Americans All, Immigrants All* and the 1906 LOC San Francisco newsreel (browser check), preview excerpts first, and build work cards, reception sheets (1906 newsreel, *Kaddu Beykat*, day 115 unseen public domain piece), criteria card and emphasis-and-tone step card in sections 4.1 to 4.4.

Checked:
- Agreement with `frame.md`, `scope-and-sequence.md`, and `days.csv` (days 79 to 116, kinds 8/5/19/4/2, owned codes `MA:Cr3.1.Ia`, `MA:Cr3.1.Ib`, `MA:Re8.1.I`, `MA:Re9.1.I`, day 80 and day 87 retrievals, checks on days 96/112/113/115, respond days 97/116, verbatim Day list).
- Making arc and works: four works across regions/periods (Martel 2001 living as of December 2026, Faye 1943 to 2023 *Kaddu Beykat* 1975, kept candidate U.S. Office of Education *Americans All, Immigrants All* 1938 to 1939 PD, LOC 1906 newsreel PD); day 112 four small-group screening circles (40 of 45 min, teacher scores kept pieces/logs after class, paper strips with live sound scores equal devices); emphasis-and-tone step card withdrawn day 92 before checks.
- Every exit and check item: rough-cut and final written critiques (`MA:Re9.1.I`), kept piece and closed revision log (`MA:Cr3.1.Ia/b`), unseen public domain piece with reception sheet (`MA:Re8.1.I`), 4 look-fors and 2 samples, error register A to D, goal map covers all 32 teaching days.
- Safety and sensitivity controls (*La Ciénaga* drinking/injury opening scene only, described first and teacher-previewed; *Kaddu Beykat* rural hardship/migration context; low headphone volume, screen breaks, consent/18+ rule and unclaimed ids in English and Spanish family notes).
- Style and encoding: US spelling, no em dashes, "Curio Class" in full, LF line endings, never "grade 9" for the level.

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. Trimmed repetitive prose across the section-break note and fields 2, 3, 7, 8, 9 and 10 of `docs/courses/media-arts-grades-9-to-12/s04.md` (and cleaned up the two source URLs and inapplicable charcoal clause in passing) to bring word count under the 1,600-word cap while preserving all required facts, rules and bilingual family note content.
unitplan.py check: 0 failures on s04.md. Result after fixes: PASS.

<!-- read-hashes {"unit:media-arts-grades-9-to-12:4": {"docs/courses/media-arts-grades-9-to-12/s04.md": "8bf27aafc0c7ea5d"}} -->
