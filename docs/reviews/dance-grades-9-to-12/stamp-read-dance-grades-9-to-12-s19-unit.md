STATUS: PASS
Line: unit dance-grades-9-to-12 19

Cold contributor read of `docs/courses/dance-grades-9-to-12/s19.md` (Unit 19: The capstone, Level 4, days 619 to 640) against `frame.md`, `scope-and-sequence.md`, `days.csv`, `data/progressions/arts.csv`, `docs/courses/arts/APPROACH.md`, `docs/courses/arts/STANDARD.md`, `docs/agents/lenses/arts.md`, `docs/courses/UNIT-PLAN.md`, and `data/standards/ncas-performance-standards-words.txt`. One FIRM was found (the Field 8 floor safety rule stated "wood/mats, never concrete/tile", contradicting `frame.md`'s rule that a wooden finish over concrete, tile, or a loose mat on a hard floor is not enough by itself) and fixed in `s19.md`; zero SOFTs were noted. Re-checked with `unitplan.py check`: 0 failures on `s19.md`. Verdict after fix: PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/dance-grades-9-to-12/s19.md:129 | FIRM | safety / layer alignment | Floor rule said `(wood/mats, never concrete/tile)`, contradicting `frame.md` lines 223 to 224 ("a wooden finish over concrete, tile or a loose mat on a hard floor is not enough by itself"). | Replaced with `only on school-confirmed resilient surface (no wood-over-concrete, tile, or loose mat on hard floor); low/no impact otherwise.` |

Counts: 1 FIRM, 0 SOFT.

For the layer above: none.
For the layers below: none.

Checked:
- Header, day span (619 to 640, 22 days, school days 139 to 160, weeks 28 to 32), day kinds (3 understanding, 1 fluency, 13 application, 3 check, 2 respond), section `19.1`, and verbatim Day list match `days.csv`, `frame.md`, and `scope-and-sequence.md`.
- Reassessed Level 3 standards (`~DA:Cn10.1.IIIa`, `~DA:Cn11.1.IIIa`), `da-g12-connect`, and Level 4 limits match `arts.csv`, `frame.md`, and `ncas-performance-standards-words.txt`.
- Cn10 own-life option (`DA:Cn10.1.IIIa`: supplied Curio Class invented choreographer's portfolio or public maker's change over time, marked the same) is explicitly included across Fields 2, 4, 5, Goal map, 8, 9, and 10.
- Day 620 retrieval block (10 min after warm-up), kept candidate (recorded-talk version on day 625, marked the same), and senior early-exit accommodation (fold days 634 and 635, talk in week 30) match `days.csv`, `frame.md`, and `scope-and-sequence.md`.
- Works studied verified: Loie Fuller (1862 to 1928, 1890s serpentine dance, Library of Congress public domain), Anna Sokolow's *Rooms* (1955, Sokolow 1910 to 2000), Eiko and Koma's *River* (1995, Lexington, NY; Eiko Otake born 1952 and Takashi Koma Otake born 1948, both living/active as of December 2026), all with rights lines.
- Assessments (day 628 mid-unit written link, days 636 to 637 capstone talks + 16-count answer phrase + revised written links), look-fors, two-level samples, goal map (17 teaching days), error register (A to D), response allocation (days 629, 638; 4 error groups), step card withdrawal (days 634 to 635), and 45-min timing arithmetic for 30 students (15 students per talk day at ~90 sec talk + 16-count phrase + transition = 30 min; 3+5+30+4+3 = 45 min).
- Safety and sensitivity controls (community's published words, chosen heritage only, phrase answers era never imitates people, *Rooms*/*River* watched only, never near water, floor rule fixed, family yes / 18+ self-consent), bilingual family note, sources, US spelling, no em dashes, LF endings.

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. `docs/courses/dance-grades-9-to-12/s19.md:129`: Updated Field 8 floor rule to match `frame.md` (school-confirmed resilient surface; no wood-over-concrete, tile, or loose mat on hard floor; low/no impact otherwise) while staying within the 1,600-word cap.
unitplan.py check: 0 failures on s19.md. Result after fixes: PASS.

<!-- read-hashes {"unit:dance-grades-9-to-12:19": {"docs/courses/dance-grades-9-to-12/s19.md": "bcb3da67bb81dbf0"}} -->
