STATUS: PASS
Line: unit dance-grades-9-to-12 01

Read `docs/courses/dance-grades-9-to-12/s01.md` (Unit 1, The dancer's toolkit, bridge, Level 1, days 1 to 12) cold via `scripts/plan_facts.py` against `frame.md`, `scope-and-sequence.md`, `days.csv`, `data/progressions/arts.csv`, `docs/courses/arts/APPROACH.md`, `docs/courses/arts/STANDARD.md`, `docs/agents/lenses/arts.md`, and `data/standards/ncas-performance-standards-words.txt`. The plan matches the layers above on day span, kinds, readiness scope, Ella Lola 1898 film facts and rights, 45-minute showing arithmetic, and Day list verbatim; it had one safety FIRM in field 8 where the resilient-floor parenthetical allowed "(wood/mats, never concrete/tile)", contradicting `frame.md`'s rule that wood over concrete, tile, or loose mats on a hard floor is not enough by itself. After fixing that FIRM and re-checking `unitplan.py check`, the unit passes.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/dance-grades-9-to-12/s01.md:85 | FIRM | safety | Safe-use line says `(wood/mats, never concrete/tile)`, contradicting `frame.md`'s floor rule that a wooden finish over concrete, tile, or a loose mat on a hard floor is not enough by itself. | Replace with `(never wood over concrete, tile, or loose mats)` while keeping the line within the 1,600-word cap. |
| docs/courses/dance-grades-9-to-12/s01.md:18 | SOFT | coverage | Discipline words list five of the frame's six bridge words (`phrase` is used throughout the plan but omitted from the bolded gesture-and-frame list). | Add `phrase` to the discipline-words list in a future polish pass if word budget allows. |
| docs/courses/dance-grades-9-to-12/s01.md:40 | SOFT | check | The second readiness row combines two asks (naming an element from the film and drawing eight counts in motif symbols) in one table row. | Split into two separate rows when section 1.1 is written. |

Counts: 1 FIRM, 2 SOFT.

For the layer above: none
For the layers below: none

Checked:
- Agreement with `frame.md`, `scope-and-sequence.md`, and `days.csv` (days 1 to 12, kinds 8/1/1/1/1, no owned Level 1 or grade 8 ids, readiness record unscored for standards, Day list verbatim).
- Making arc, technique progression, Ella Lola *Ella Lola, a la Trilby* (1898, Edison studio, White/Heise, LOC Paper Print Collection public domain, browser check noted; candidate second film dropped per scope), step card withdrawn before check, day 11 showing 45-min arithmetic (3+7+24+5+6) and seated/one-limb access.
- Readiness items, look-fors, two-level samples, goal map for days 1 to 10, error register, day 12 respond allocation, English/Spanish family notes, house rules (US spelling, no em dashes, "Curio Class" in full, LF), and `unitplan.py check`.

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. `docs/courses/dance-grades-9-to-12/s01.md:85`: updated the resilient floor rule parenthetical from `(wood/mats, never concrete/tile)` to `(never wood over concrete, tile, or loose mats)` to match `frame.md` and stay within the 1,600-word cap.
unitplan.py check: 0 failures on s01.md. Result after fixes: PASS.

<!-- read-hashes {"unit:dance-grades-9-to-12:1": {"docs/courses/dance-grades-9-to-12/s01.md": "79110f47f87051d4"}} -->
