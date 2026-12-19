STATUS: PASS
Line: unit media-arts-grades-9-to-12 05

Read `docs/courses/media-arts-grades-9-to-12/s05.md` cold with `plan_facts.py` against `frame.md`, `scope-and-sequence.md`, `days.csv`, `data/progressions/arts.csv`, `docs/courses/arts/APPROACH.md`, `docs/courses/arts/STANDARD.md`, `docs/agents/lenses/arts.md`, `docs/courses/UNIT-PLAN.md`, and `data/standards/ncas-performance-standards-words.txt`. As found, the unit plan agreed with the layers above on days 117 to 156, kinds, owned standards (`MA:Pr4.1.I`, `MA:Pr6.1.Ia`, `MA:Pr6.1.Ib`, `MA:Cn10.1.Ia`, `MA:Cn10.1.Ib`), day 118 retrieval, dropped off-site venue candidate (family showing stays in the school's own space with school adults per owner decision 2026-11-26), three studied works/sources with December 2026 status and rights lines, Cn10 public/invented options, showing arithmetic across two screenings plus a separate written day, step-card withdrawal on day 139, and safety/sensitivity controls, but failed `unitplan.py check` on the 1,600-word prose cap (1,732 words). After trimming repetition cleanly, `unitplan.py check` passes with 0 failures.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/media-arts-grades-9-to-12/s05.md:- | FIRM | word cap | 1,732 words outside fields 4, 5, 6 and the day list (cap 1,600), failing `unitplan.py check` | Trimmed repetitive phrasing across the section-break note and fields 2, 7, 8, 9 and 10 while keeping plain sentences, all required facts, rights lines, consent/18+ rules and safety controls |
| docs/courses/media-arts-grades-9-to-12/s05.md:143 | SOFT | safe use | Listed charcoal damp-wipe rule with "(not used here)" boilerplate | Removed inapplicable charcoal clause while trimming field 8 |
| docs/courses/media-arts-grades-9-to-12/s05.md:152 | SOFT | sources | Specific Prelinger Archives and LOC remix clip URLs marked browser check | Confirm exact public domain clip URLs when writing section 5.1 |

Counts: 1 FIRM, 2 SOFT.

For the layer above: none.
For the layers below: confirm exact Prelinger Archives and LOC clip URLs (browser check), preview clips first, and build work cards, form-blending step card, program template, showing-plan sheet and consent checklist in sections 5.1 to 5.3.

Checked:
- Agreement with `frame.md`, `scope-and-sequence.md`, and `days.csv` (days 117 to 156, kinds 7/4/23/4/2, owned codes `MA:Pr4.1.I`, `MA:Pr6.1.Ia`, `MA:Pr6.1.Ib`, `MA:Cn10.1.Ia`, `MA:Cn10.1.Ib`, day 118 retrieval, checks on days 129/150/154/155, respond days 130/156, dropped off-site candidate, verbatim Day list).
- Making arc and works: three works/sources across regions (FESPACO ongoing as of December 2026, NMAI *Native Knowledge 360°* living Native educators as of December 2026 read as presented with no imitation, Prelinger Archives and LOC PD remix films); two screenings in school space (days 150 and 154, 39 of 45 min each, paper strips and live scores equal devices) plus separate day 155 written account (35 of 45 min); form-blending step card withdrawn day 139 before checks.
- Every exit and check item: mid-unit source-log check (`MA:Cn10.1.Ia`), screening one blend/audience moment (`MA:Pr4.1.I`) and showing plan (`MA:Pr6.1.Ia`), screening two improvement (`MA:Pr6.1.Ib`), day 155 written account (`MA:Cn10.1.Ib`) and completed review (`MA:Pr6.1.Ib`), Cn10 invented/public option on days 123/142/155, 5 look-fors and 2 samples, error register A to E, goal map covers all 34 teaching days.
- Safety and sensitivity controls (school-space evening supervision with school adults, taped cords, no flashing light, low headphone volume, consent/18+ rule, chosen display name, no imitation of Native practices, and unclaimed ids in English and Spanish family notes).
- Style and encoding: US spelling, no em dashes, "Curio Class" in full, LF line endings, never "grade 9" for the level.

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. Trimmed repetitive prose across the section-break note and fields 2, 7, 8, 9 and 10 of `docs/courses/media-arts-grades-9-to-12/s05.md` (and removed the inapplicable charcoal clause in field 8) to bring word count under the 1,600-word cap while preserving all required facts, rules and bilingual family note content.
unitplan.py check: 0 failures on s05.md. Result after fixes: PASS.

<!-- read-hashes {"unit:media-arts-grades-9-to-12:5": {"docs/courses/media-arts-grades-9-to-12/s05.md": "cbc43f38cafbf6ab"}} -->
