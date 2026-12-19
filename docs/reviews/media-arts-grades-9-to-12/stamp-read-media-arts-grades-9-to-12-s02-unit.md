STATUS: PASS
Line: unit media-arts-grades-9-to-12 02

Read `docs/courses/media-arts-grades-9-to-12/s02.md` cold with `plan_facts.py` against `frame.md`, `scope-and-sequence.md`, `days.csv`, `data/progressions/arts.csv`, `docs/courses/arts/APPROACH.md`, `docs/courses/arts/STANDARD.md`, `docs/agents/lenses/arts.md`, `docs/courses/UNIT-PLAN.md`, and `data/standards/ncas-performance-standards-words.txt`. As found, the unit plan matched the layers above on days 13 to 42, kinds, owned standards (`MA:Re7.1.Ia`, `MA:Re7.1.Ib`, `MA:Cn11.1.Ia`, `MA:Cn11.1.Ib`), day 14 retrieval, kept Curio Class original unseen clip on day 40, verified works (Curtis non-ceremonial plates *Cañon de Chelly* 1904/Vol. 1 1907 and *At the Old Well of Acoma* 1904/Vol. 16 1926, living maker Cara Romero with December 2026 date, Sebastião Salgado 1944 to May 23, 2025), Cn11 public/invented options, showing arithmetic, and step-card withdrawal, but failed `unitplan.py check` on the 1,600-word prose cap (1,681 words). After trimming repetition cleanly, `unitplan.py check` passes with 0 failures.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/media-arts-grades-9-to-12/s02.md:- | FIRM | word cap | 1,681 words outside fields 4, 5, 6 and the day list (cap 1,600), failing `unitplan.py check` | Trimmed repetitive phrasing across fields 2, 3, 8, 9 and 10 while keeping plain sentences, all required facts, rights lines, consent/18+ rules and safety controls |
| docs/courses/media-arts-grades-9-to-12/s02.md:128 | SOFT | safe use | Listed charcoal damp-wipe rule with "(not used here)" boilerplate | Removed inapplicable charcoal clause while trimming field 8 |
| docs/courses/media-arts-grades-9-to-12/s02.md:137 | SOFT | sources | Exact Curtis plate URLs and Salgado holder URL marked browser check | Resolve exact item URLs when writing section plans |

Counts: 1 FIRM, 2 SOFT.

For the layer above: none.
For the layers below: resolve exact Curtis plate URLs and Salgado holder URL (browser check), and build the unseen Curio Class original clip (kept candidate, day 40), unseen day 23 photo sequence, case cards, invented photographer profile and work cards in sections 2.1 to 2.3.

Checked:
- Agreement with `frame.md`, `scope-and-sequence.md`, and `days.csv` (days 13 to 42, kinds 11/4/9/4/2, owned codes `MA:Re7.1.Ia`, `MA:Re7.1.Ib`, `MA:Cn11.1.Ia`, `MA:Cn11.1.Ib`, day 14 retrieval, checks on days 23/39/40/41, respond days 24/42, verbatim Day list).
- Making arc and works: three works across regions/periods with rights lines, verified Curtis plates (non-ceremonial, looked at only, never imitated), Cara Romero living as of December 2026, Sebastião Salgado accurately dated 1944 to May 23, 2025; day 39 gallery walk (40 of 45 min, paper equals device); sequence step card withdrawn day 35 before day 39 check.
- Every exit and check item: one ask, new unseen cases (day 23 photo sequence, day 40 Curio Class original clip, day 41 case card), look-fors and two samples, error register A to D, Cn11 public/invented option and invented profile only.
- Safety, sensitivity and leave-out controls (Curtis leave-out and unclaimed ids in English and Spanish family notes, consent/18+ rule, scissors, screen breaks, low headphone volume).
- Style and encoding: US spelling, no em dashes, "Curio Class" in full, LF line endings, never "grade 9" for the level.

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. Trimmed repetitive prose across fields 2, 3, 8, 9 and 10 of `docs/courses/media-arts-grades-9-to-12/s02.md` (and removed the inapplicable charcoal clause in field 8) to bring word count under the 1,600-word cap while preserving all required facts, rules and bilingual family note content.
unitplan.py check: 0 failures on s02.md. Result after fixes: PASS.

<!-- read-hashes {"unit:media-arts-grades-9-to-12:2": {"docs/courses/media-arts-grades-9-to-12/s02.md": "72d0c178c7018db7"}} -->
