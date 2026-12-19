STATUS: PASS
Line: unit dance-grades-9-to-12 17

Cold contributor read of `docs/courses/dance-grades-9-to-12/s17.md` (Unit 17: The critic's year, Level 4, days 553 to 576) against `frame.md`, `scope-and-sequence.md`, `days.csv`, `data/progressions/arts.csv`, `docs/courses/arts/APPROACH.md`, `docs/courses/arts/STANDARD.md`, `docs/agents/lenses/arts.md`, `docs/courses/UNIT-PLAN.md`, and `data/standards/ncas-performance-standards-words.txt`. One FIRM was found (the Field 8 floor safety rule stated "wood/mats, never concrete/tile", contradicting `frame.md`'s rule that a wooden finish over concrete, tile, or a loose mat on a hard floor is not enough by itself) and fixed in `s17.md`; one minor SOFT was noted. Re-checked with `unitplan.py check`: 0 failures on `s17.md`. Verdict after fix: PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/dance-grades-9-to-12/s17.md:132 | FIRM | safety / layer alignment | Floor rule said `(wood/mats, never concrete/tile)`, contradicting `frame.md` lines 223 to 224 ("a wooden finish over concrete, tile or a loose mat on a hard floor is not enough by itself"). | Replaced with `only on school-confirmed resilient surface (never wood over concrete, tile, or loose mat on hard floor); low/no impact otherwise.` |
| docs/courses/dance-grades-9-to-12/s17.md:25 | SOFT | discipline words | Lists five discipline words (`critique`, `genre`, `evidence`, `criteria`, `taste`) while `frame.md` also includes `fair`; meets APPROACH's 3 to 5 word target, so no edit required. | None required (may include `fair` in section plans if helpful). |

Counts: 1 FIRM, 1 SOFT.

For the layer above: none.
For the layers below: none.

Checked:
- Header, day span (553 to 576, 24 days, school days 73 to 96, weeks 15 to 20), day kinds (5 understanding, 1 fluency, 13 application, 3 check, 2 respond), section `17.1`, and verbatim Day list match `days.csv`, `frame.md`, and `scope-and-sequence.md`.
- Reassessed Level 3 standards (`~DA:Re7.1.IIIa`, `~DA:Re8.1.IIIa`, `~DA:Re9.1.IIIa`), `da-g12-criticism`, and Level 4 limits match `arts.csv`, `frame.md`, and `ncas-performance-standards-words.txt`.
- Day 554 retrieval block (10 min after warm-up; ELA bridge modeled in 18-min teaching block) matches `days.csv` and `frame.md` with no unplaced readiness check.
- Works studied verified: Mark Morris's *Dido and Aeneas* (premiered March 11, 1989, Brussels; Morris living/active as of December 2026), Sankai Juku's *Hibiki* (premiered December 1998, Paris; Ushio Amagatsu 1949 to 2024; company active touring *TOTEM* and *KŌSA* as of December 2026), Crystal Pite's *The Statement* (2016) or student's third-genre choice, all with rights lines.
- Assessments (days 562, 572 peer panel, 573 four-part critique set), look-fors, two-level samples, goal map (19 teaching days), error register (A to E), response allocation (days 563, 574; 4 error groups), step card withdrawal (days 570 to 573), and 45-min timing arithmetic for 30 students (six panels of five in two 16-min rounds, 3+32+7+3 = 45 min, with optional consented audio recording).
- Safety and sensitivity controls (*Hibiki* white powder named as form's look, no student paint, teacher previews, critique names work never bodies, floor rule fixed, family yes / 18+ self-consent), bilingual family note, sources, US spelling, no em dashes, LF endings.

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. `docs/courses/dance-grades-9-to-12/s17.md:132`: Updated Field 8 floor rule to match `frame.md` (school-confirmed resilient surface; never wood over concrete, tile, or a loose mat on a hard floor; low/no impact otherwise) while staying within the 1,600-word cap.
unitplan.py check: 0 failures on s17.md. Result after fixes: PASS.

<!-- read-hashes {"unit:dance-grades-9-to-12:17": {"docs/courses/dance-grades-9-to-12/s17.md": "d7eee00f56d41147"}} -->
