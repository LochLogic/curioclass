STATUS: PASS
Line: unit media-arts-grades-9-to-12 01

Read `docs/courses/media-arts-grades-9-to-12/s01.md` cold with `plan_facts.py` against `frame.md`, `scope-and-sequence.md`, `days.csv`, `data/progressions/arts.csv`, `docs/courses/arts/APPROACH.md`, `docs/courses/arts/STANDARD.md`, `docs/agents/lenses/arts.md`, `docs/courses/UNIT-PLAN.md`, and `data/standards/ncas-performance-standards-words.txt`. As found, the unit plan agreed with the layers above on day span, kinds, readiness check timing, unscored bridge record, showing arithmetic, step-card withdrawal, safety/consent rules, and Méliès's 1902 public domain work, but failed `unitplan.py check` on the 1,600-word prose cap (2,075 words outside fields 4, 5, 6 and the day list). After trimming repetition cleanly while keeping all required facts and rules, `unitplan.py check` passes with 0 failures.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/media-arts-grades-9-to-12/s01.md:- | FIRM | word cap | 2,075 words outside fields 4, 5, 6 and the day list (cap 1,600), failing `unitplan.py check` | Trimmed repetitive phrasing across fields 2, 3, 7, 8, 9 and 10 while keeping plain sentences, all required facts, showing arithmetic, consent/18+ rules and safety controls |
| docs/courses/media-arts-grades-9-to-12/s01.md:98 | SOFT | safe use | Listed charcoal damp-wipe rule with "(not used in Unit 1)" boilerplate | Removed inapplicable charcoal clause while trimming field 8 |
| docs/courses/media-arts-grades-9-to-12/s01.md:107 | SOFT | sources | Cited LOC and MoMA home URLs as browser check for exact archival item URLs | Confirm exact archival item URLs when writing section 1.1 |

Counts: 1 FIRM, 2 SOFT.

For the layer above: none.
For the layers below: confirm exact archival item URLs for Georges Méliès's *A Trip to the Moon* (1902) on LOC/MoMA and build the picture-only readiness check (kept candidate), work card, still pack, eight model cards and bridge record sheet in section 1.1.

Checked:
- Agreement with `frame.md`, `scope-and-sequence.md`, and `days.csv` (days 1 to 12, kinds 6/1/3/1/1, no standard claimed, 7.5% bridge share, day 1 readiness check with kept picture-only candidate, day 11 bridge check, day 12 respond, verbatim Day list).
- Making arc: four-step shot-framing and sequencing progression, Méliès's *A Trip to the Moon* (1902, PD in US and France, 1 work per `frame.md`), day 11 screening (39 of 45 minutes, paper strips equal devices), shot-set step card withdrawn day 8 before check.
- Readiness check (4 items, gap reteaches), day 11 bridge check (2 items, 4 look-fors, 2 samples, baseline day 3, portfolio day 12), error register A to D, and goal map (days 1 to 10).
- Safety and sensitivity controls (adult-only card cutting, cords taped, consent/18+ rule, 1902 comic fantasy violence content note in English and Spanish family notes).
- Style and encoding: US spelling, no em dashes, "Curio Class" in full, LF line endings, never "grade 9" for the level.

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. Trimmed repetitive prose across fields 2, 3, 7, 8, 9 and 10 of `docs/courses/media-arts-grades-9-to-12/s01.md` (and removed the inapplicable charcoal clause in field 8) to bring word count under the 1,600-word cap while preserving all required facts, rules and bilingual family note content.
unitplan.py check: 0 failures on s01.md. Result after fixes: PASS.

<!-- read-hashes {"unit:media-arts-grades-9-to-12:1": {"docs/courses/media-arts-grades-9-to-12/s01.md": "2711f6ab391ea34d"}} -->
