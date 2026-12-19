STATUS: PASS
Line: unit dance-grades-9-to-12 16

Cold contributor read of `docs/courses/dance-grades-9-to-12/s16.md` (Unit 16: The proposal and the series, Level 4, days 481 to 550) against `frame.md`, `scope-and-sequence.md`, `days.csv`, `data/progressions/arts.csv`, `docs/courses/arts/APPROACH.md`, `docs/courses/arts/STANDARD.md`, `docs/agents/lenses/arts.md`, `docs/courses/UNIT-PLAN.md`, and `data/standards/ncas-performance-standards-words.txt`. One FIRM was found (the Field 8 floor safety rule stated "wood/mats, never concrete/tile", contradicting `frame.md`'s rule that a wooden finish over concrete, tile, or a loose mat on a hard floor is not enough by itself) and fixed in `s16.md`; one minor SOFT was noted. Re-checked with `unitplan.py check`: 0 failures on `s16.md`. Verdict after fix: PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/dance-grades-9-to-12/s16.md:177 | FIRM | safety / layer alignment | Floor rule said `(wood/mats, never concrete/tile)`, contradicting `frame.md` lines 223 to 224 ("a wooden finish over concrete, tile or a loose mat on a hard floor is not enough by itself"). | Replaced with `only on school-confirmed resilient surface (never wood over concrete, tile, or loose mat on hard floor); low/no impact otherwise.` |
| docs/courses/dance-grades-9-to-12/s16.md:24 | SOFT | discipline words | Lists five discipline words (`proposal`, `series`, `self-directed`, `checkpoint`, `revision`) while `frame.md` also names `studio` and `portfolio`; meets APPROACH's 3 to 5 word target, so no edit required. | None required (may add `studio` and `portfolio` in section plans if helpful). |

Counts: 1 FIRM, 1 SOFT.

For the layer above: none.
For the layers below: none.

Checked:
- Header, day span (481 to 550, 70 days, school days 1 to 70, weeks 1 to 14), day kinds (3 understanding, 2 fluency, 60 application, 3 check, 2 respond), section `16.1`, and verbatim Day list match `days.csv`, `frame.md`, and `scope-and-sequence.md`.
- Reassessed Level 3 standards (`~DA:Cr1.1.IIIa`, `~DA:Cr2.1.IIIa`, `~DA:Cr3.1.IIIa`), `da-g12-studio`, and Level 4 limits (no owned ids, no short path, 11-id recovery scope) match `arts.csv`, `frame.md`, and `ncas-performance-standards-words.txt`.
- Day 482 retrieval block (10 min after warm-up; 3+7+10+18+4+3 = 45 min) matches `days.csv` and `frame.md` with no unplaced readiness check.
- Making arc, works (Crystal Pite's *The Statement*, 2016, NDT, with "As of December 2026" living/active status and rights line; two student-chosen works with one living maker), step card withdrawal (days 506, 537, 549), and seated/one-limb showing versions.
- Assessments (days 490, 510, 550 collected and scored once with checkpoint 1 day 551), look-fors, two-level samples, goal map (65 teaching days), error register (A to E), response allocation (days 491, 511; 4 error groups), and 45-min timing arithmetic for 30 students.
- Safety and sensitivity controls (personal subject optional, *The Statement* table watched only, floor rule fixed, family yes / 18+ self-consent), bilingual family note, sources, US spelling, no em dashes, LF endings.

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. `docs/courses/dance-grades-9-to-12/s16.md:177`: Updated Field 8 floor rule to match `frame.md` (school-confirmed resilient surface; never wood over concrete, tile, or a loose mat on a hard floor; low/no impact otherwise) while staying within the 1,600-word cap.
unitplan.py check: 0 failures on s16.md. Result after fixes: PASS.

<!-- read-hashes {"unit:dance-grades-9-to-12:16": {"docs/courses/dance-grades-9-to-12/s16.md": "dc1575f1b807e7da"}} -->
