STATUS: PASS
Line: unit dance-grades-9-to-12 18

Cold contributor read of `docs/courses/dance-grades-9-to-12/s18.md` (Unit 18: Leading the showing, Level 4, days 577 to 616) against `frame.md`, `scope-and-sequence.md`, `days.csv`, `data/progressions/arts.csv`, `docs/courses/arts/APPROACH.md`, `docs/courses/arts/STANDARD.md`, `docs/agents/lenses/arts.md`, `docs/courses/UNIT-PLAN.md`, and `data/standards/ncas-performance-standards-words.txt`. One FIRM was found (the Field 8 floor safety rule stated "wood/mats, never concrete/tile", contradicting `frame.md`'s rule that a wooden finish over concrete, tile, or a loose mat on a hard floor is not enough by itself) and fixed in `s18.md`; one minor SOFT was noted. Re-checked with `unitplan.py check`: 0 failures on `s18.md`. Verdict after fix: PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/dance-grades-9-to-12/s18.md:154 | FIRM | safety / layer alignment | Floor rule said `(wood/mats, never concrete/tile)`, contradicting `frame.md` lines 223 to 224 ("a wooden finish over concrete, tile or a loose mat on a hard floor is not enough by itself"). | Replaced with `only on school-confirmed resilient surface (no wood-over-concrete, tile, or loose mat on hard floor); low/no impact otherwise.` |
| docs/courses/dance-grades-9-to-12/s18.md:149 | SOFT | response allocation | Lists five error letters (A, B, C, D, E) in one sentence without explicitly noting that day 597 uses only A and B (2 groups) and day 616 uses only B to E (4 groups), staying within the 4-group cap per respond day. | None required (may split the day 597 and day 616 group lists in section plans). |

Counts: 1 FIRM, 1 SOFT.

For the layer above: none.
For the layers below: none.

Checked:
- Header, day span (577 to 616, 40 days, school days 97 to 136, weeks 20 to 28), day kinds (4 understanding, 2 fluency, 28 application, 4 check, 2 respond), section `18.1`, and verbatim Day list match `days.csv`, `frame.md`, and `scope-and-sequence.md`.
- Reassessed Level 3 standards (`~DA:Pr4.1.IIIa`, `~DA:Pr5.1.IIIa`, `~DA:Pr6.1.IIIa`), `da-g12-perform`, and Level 4 limits match `arts.csv`, `frame.md`, and `ncas-performance-standards-words.txt`.
- Day 578 retrieval block (10 min after warm-up) and kept candidate (cast-care card on giving notes) match `days.csv`, `frame.md`, and `scope-and-sequence.md`.
- Works studied match `frame.md` (Pina Bausch's *Café Müller*, 1978, with rights line and watched/read-only control; student's own unit 16 series with supplied practice series fallback).
- Assessments (day 596 mid-unit checkpoint, days 613 to 614 showings, day 615 kept pieces), look-fors, two-level samples, goal map (34 teaching days), error register (A to E), response allocation (days 597, 616), step card withdrawal (days 586, 605, 611 to 612), and 45-min timing arithmetic for 30 students (15 students per showing day at 90-sec excerpts + transitions = 27 min; 3+7+27+5+3 = 45 min; day 596 rotating 5-min turns in 6 groups of 5 = 25 min; 3+7+25+7+3 = 45 min).
- Safety and sensitivity controls (cast-care notes on work never bodies, teacher keeps stop cue, *Café Müller* chairs/closed eyes watched only, production rules, floor rule fixed, family yes / 18+ self-consent), bilingual family note, sources, US spelling, no em dashes, LF endings.

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. `docs/courses/dance-grades-9-to-12/s18.md:154`: Updated Field 8 floor rule to match `frame.md` (school-confirmed resilient surface; no wood-over-concrete, tile, or loose mat on hard floor; low/no impact otherwise) while staying within the 1,600-word cap.
unitplan.py check: 0 failures on s18.md. Result after fixes: PASS.

<!-- read-hashes {"unit:dance-grades-9-to-12:18": {"docs/courses/dance-grades-9-to-12/s18.md": "f8bf84f3c4e5879c"}} -->
