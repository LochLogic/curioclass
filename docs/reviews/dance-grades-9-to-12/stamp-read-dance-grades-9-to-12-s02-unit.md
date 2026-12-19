STATUS: PASS
Line: unit dance-grades-9-to-12 02

Read `docs/courses/dance-grades-9-to-12/s02.md` (Unit 2, Body, rhythm and rehearsal, Level 1, days 13 to 50) cold via `scripts/plan_facts.py` against `frame.md`, `scope-and-sequence.md`, `days.csv`, `data/progressions/arts.csv`, `docs/courses/arts/APPROACH.md`, `docs/courses/arts/STANDARD.md`, `docs/agents/lenses/arts.md`, and `data/standards/ncas-performance-standards-words.txt`. The plan aligns with the layers above on day span, kinds, all six owned `.I` ids (`DA:Pr4.1.Ia` to `Ic`, `DA:Pr5.1.Ia` to `Ic`), day 14 retrieval, Michelle Dorrance's *SOUNDspace* and Vincent Mantsoe's *Gula* with "As of December 2026" living status and rights lines, invented-dancer healthy-habits guardrails, 45-minute showing arithmetic, and Day list verbatim. Two safety FIRMs were found: the resilient-floor rule in field 8 allowed `(wood/mats, never concrete/tile)` contrary to `frame.md`, and the "Meets look-fors" sample in field 5 modeled entering a low counterbalance from a "knee slide" (floor slides are not taught in Level 1 Unit 2 and are unsafe on an ordinary classroom floor). Both FIRMs were fixed and re-checked.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/dance-grades-9-to-12/s02.md:79 | FIRM | safety | "Meets look-fors" sample describes entering a low counterbalance "from a knee slide"; slides are not taught in Level 1 Unit 2 and sliding on bare knees on a classroom floor is unsafe. | Replace `from a knee slide` with `from a low lunge`. |
| docs/courses/dance-grades-9-to-12/s02.md:141 | FIRM | safety | Safe-use line says `(wood/mats, never concrete/tile)`, contradicting `frame.md`'s floor rule that a wooden finish over concrete, tile, or a loose mat on a hard floor is not enough by itself. | Replace with `a school-confirmed resilient surface (never wood over concrete, tile, or loose mats on a hard floor)`. |
| docs/courses/dance-grades-9-to-12/s02.md:79 | SOFT | check | The combined "Meets" and "Not yet" sample paragraphs illustrate five of the six owned ids but omit a concrete example for `DA:Pr5.1.Ib` (the invented dancer's habits plan). | Add a brief habits-plan example to both samples when section 2.1 is written. |

Counts: 2 FIRM, 1 SOFT.

For the layer above: none
For the layers below: none

Checked:
- Agreement with `frame.md`, `scope-and-sequence.md`, `days.csv`, `arts.csv`, and `ncas-performance-standards-words.txt` (days 13 to 50, kinds 13/5/15/3/2, all 6 owned ids, day 14 retrieval of `da-g8-elements` and `da-g8-technique`, PE grade 9 unit 5 and Health `g9-phw-evaluate-habits` boundaries, Day list verbatim).
- Making arc, *SOUNDspace* (Dorrance, 2013, living Dec 2026, tap watched only) and *Gula* (Mantsoe, 1993, living Dec 2026, artist/theater page browser check noted), invented-dancer habits rule, low balances with solo version and no lifts, step card withdrawn before checks, days 30/47/48 arithmetic, seated/one-limb access.
- Mid-unit (day 30) and end-of-unit (days 47, 48) items, look-fors, samples, goal map for all 33 teaching days, error register A to F, respond days 31 and 49, English/Spanish family notes, house rules, and `unitplan.py check`.

Not checked: section plans, days, items.

The read found 2 FIRM. Fixed in the unit plan and re-checked:
1. `docs/courses/dance-grades-9-to-12/s02.md:79`: changed `from a knee slide` to `from a low lunge` in the "Meets look-fors" sample.
2. `docs/courses/dance-grades-9-to-12/s02.md:141`: replaced `(wood/mats, never concrete/tile)` with `(never wood over concrete, tile, or loose mats on a hard floor)` to match `frame.md`.
unitplan.py check: 0 failures on s02.md. Result after fixes: PASS.

<!-- read-hashes {"unit:dance-grades-9-to-12:2": {"docs/courses/dance-grades-9-to-12/s02.md": "5478c3cdca55e8d2"}} -->
