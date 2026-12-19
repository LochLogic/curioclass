STATUS: PASS
Line: unit media-arts-grades-9-to-12 03

Read `docs/courses/media-arts-grades-9-to-12/s03.md` cold with `plan_facts.py` against `frame.md`, `scope-and-sequence.md`, `days.csv`, `data/progressions/arts.csv`, `docs/courses/arts/APPROACH.md`, `docs/courses/arts/STANDARD.md`, `docs/agents/lenses/arts.md`, `docs/courses/UNIT-PLAN.md`, and `data/standards/ncas-performance-standards-words.txt`. As found, the unit plan agreed with the layers above on days 43 to 76, kinds, owned standards (`MA:Cr1.1.I`, `MA:Cr2.1.I`, `MA:Pr5.1.Ia`, `MA:Pr5.1.Ib`, `MA:Pr5.1.Ic`), day 44 retrieval, kept Asian hand-made animation candidate (Kōji Yamamura, *Mt. Head*, 2002, day 52), living-maker dates as of December 2026, `MA:Pr5.1.Ic` tool-use observation over the last three production sessions (days 70 to 72, never a check-day task), showing arithmetic, step-card withdrawal, and safety/sensitivity controls (charcoal dust, WCAG 2.3.1 flash check on *Mothlight*, *Bead Game* warfare content note), but failed `unitplan.py check` on the 1,600-word prose cap (1,762 words). After trimming repetition cleanly, `unitplan.py check` passes with 0 failures.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/media-arts-grades-9-to-12/s03.md:- | FIRM | word cap | 1,762 words outside fields 4, 5, 6 and the day list (cap 1,600), failing `unitplan.py check` | Trimmed repetitive phrasing across the header breaks and fields 2, 7, 8, 9 and 10 while keeping plain sentences, all required facts, rights lines, consent/18+ rules and safety controls |
| docs/courses/media-arts-grades-9-to-12/s03.md:71 | SOFT | pacing | Mid-unit checkpoint (day 57) names 24 min table walkthroughs and 5 min self-check (29 of 45 min) without stating set-up and clean-up minutes | Add set-up/clean-up minutes explicitly when writing section 3.2 |
| docs/courses/media-arts-grades-9-to-12/s03.md:135 | SOFT | sources | MoMA and Film-Makers' Coop exact item URLs marked browser check; Yamamura link uses HTTP root URL | Confirm exact HTTPS work URLs when writing section 3.1 |

Counts: 1 FIRM, 2 SOFT.

For the layer above: none.
For the layers below: confirm exact item URLs for Kentridge, Brakhage and Yamamura (browser check), preview *Bead Game* and flash-check *Mothlight* against WCAG 2.3.1 before showing, and build work cards, method/standards/step cards, production log and tool-use observation sheet in sections 3.1 to 3.4.

Checked:
- Agreement with `frame.md`, `scope-and-sequence.md`, and `days.csv` (days 43 to 76, kinds 9/3/18/2/2, owned codes `MA:Cr1.1.I`, `MA:Cr2.1.I`, `MA:Pr5.1.Ia`, `MA:Pr5.1.Ib`, `MA:Pr5.1.Ic`, day 44 retrieval, checks on days 57 and 75, respond days 58 and 76, verbatim Day list).
- Making arc and works: four works across regions/periods (Patel 1977 NFB free stream linked, Kentridge 2003, Brakhage 1963, kept Asian maker candidate Yamamura 2002) with living status as of December 2026 and rights lines; day 75 screening (39 of 45 min, paper strips/flip books equal device films); animation step cards withdrawn day 68 before check.
- Every exit and check item: `MA:Pr5.1.Ic` observed individually on days 70 to 72 (ten students per session, ~90 seconds each, never a check-day task), solo path holds every role in turn, 5 look-fors and 2 samples, error register A to E, goal map covers all 30 teaching days.
- Safety and sensitivity controls (charcoal damp wipes/no blowing dust/handwashing, low-power lamps off paper, taped cords, adult-only cutting, WCAG 2.3.1 flash rule on *Mothlight*, *Bead Game* warfare content note, consent/18+ rule and unclaimed ids in English and Spanish family notes).
- Style and encoding: US spelling, no em dashes, "Curio Class" in full, LF line endings, never "grade 9" for the level.

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. Trimmed repetitive prose across the section-break note and fields 2, 7, 8, 9 and 10 of `docs/courses/media-arts-grades-9-to-12/s03.md` to bring word count under the 1,600-word cap while preserving all required facts, rules and bilingual family note content.
unitplan.py check: 0 failures on s03.md. Result after fixes: PASS.

<!-- read-hashes {"unit:media-arts-grades-9-to-12:3": {"docs/courses/media-arts-grades-9-to-12/s03.md": "a60739822aa19aaf"}} -->
