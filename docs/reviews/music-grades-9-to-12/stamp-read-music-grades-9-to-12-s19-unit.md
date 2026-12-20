STATUS: PASS
Line: unit music-grades-9-to-12 19

Cold contributor read of `docs/courses/music-grades-9-to-12/s19.md` (Unit 19: The program, Level 4, days 593 to 638) against `frame.md`, `scope-and-sequence.md`, `days.csv`, `data/progressions/arts.csv`, `docs/courses/arts/APPROACH.md`, `docs/courses/arts/STANDARD.md`, `docs/agents/lenses/arts.md`, `docs/courses/UNIT-PLAN.md`, `data/standards/ncas-performance-standards-words.txt`, and Level 3 unit plans (`s14.md`, `s15.md`). Verdict: PASS with 0 FIRM and 4 SOFT; the unit matches all layers above, carries no new owned ids (applies `~MU:Pr4.3.C.IIIa`, `~MU:Pr5.1.C.IIIa`, and `~MU:Pr6.1.C.IIIa`, with days 632 to 638 marked year-end practice only), includes the solo-or-doubled home option, early-ending senior fold-in rule, and 18+ consent rules, fits 45-minute arithmetic, and passes `unitplan.py check` with 0 failures.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/music-grades-9-to-12/s19.md:17 | SOFT | accuracy | Check days 624 and 628 (`Check` in `days.csv`) are grouped under `making` in the `~MU:Pr6.1.C.IIIa` parts list. | List days 624 and 628 under `check` instead of `making` when next edited. |
| docs/courses/music-grades-9-to-12/s19.md:22,153 | SOFT | source | Scott Joplin's *Maple Leaf Rag* links to the generic `https://www.loc.gov/` homepage rather than the specific Library of Congress item page. | Replace with the direct Library of Congress item URL for the 1899 copyright deposit when next edited. |
| docs/courses/music-grades-9-to-12/s19.md:33 | SOFT | clarity | "Strong handoff from Level 3 (`mu-g11-express`, day 555 in Unit 17; `mu-g11-perform`, day 474)" mirrors `plan_facts.py`'s last-use trace but can be misread as placing `mu-g11-express` in Unit 17. | Clarify that `mu-g11-express` ended Level 3 on day 480 and was revisited via Unit 17 through day 555. |
| docs/courses/music-grades-9-to-12/s19.md:91,109 | SOFT | timer | Goal map practice shapes for days 601 ("Timed partner loop") and 621 ("Timed transition relay") use "Timed" without naming a grounded pace-cue purpose (UNIT-PLAN rule 14). | State a pace-cue purpose or remove "Timed" in section planning. |

Counts: 0 FIRM, 4 SOFT.

For the layer above: none
For the layers below: When writing section plans `u19-*.md`, verify the specific Library of Congress URL for Joplin's *Maple Leaf Rag*, keep days 601 and 621 untimed or state a grounded pace-cue purpose, and carry health's "If a student tells you something" steps on section teacher pages.

Checked:
- `plan_facts.py` output and verbatim Day list vs `days.csv` (46 days: 3 Understanding, 14 Fluency, 23 Application, 3 Check, 3 Respond; exact match).
- Agreement with `frame.md`, `scope-and-sequence.md`, and `data/progressions/arts.csv` (`mu-g12-perform`, Level 4 owns no new ids, applies Level 3 `.III` ids; year-end practice days 632 to 638 and early-ending senior fold-in days 632, 633, 635, 636, 637 match `scope-and-sequence.md`; Level 3 handoffs checked against `s14.md`, `s15.md`).
- Retrieval tasks on days 594 (`mu-g11-express`, `mu-g11-perform`) and 595 (`mu-g12-connect`) match `days.csv` with ten-minute reteach rules.
- Making arc, step cards withdrawn before check, works studied and rights lines (Bach Cello Suite No. 1 Prelude, Joplin *Maple Leaf Rag*, Gonzaga *Atraente*, all public domain for family showings and no-device score study), solo-or-doubled backup, no forced solo, no face/voice required in takes, 18+ consent rules, and 45-minute dress-take/showing/respond arithmetic.
- Mid-unit (days 608, 624) and end-of-unit (day 628) assessments, 4-look-for guide, two sample levels, Goal map (all 40 teaching days), error register (A to E, all used), safety/sensitivity controls (including voice rest after long runs and taped cables), and English/Spanish family note.
- Style rules (US spelling, no em dashes, "Curio Class" in full, never "grade 12" for the level, LF line endings) and `unitplan.py check`.

Not checked: section plans, days, items.

The read found 0 FIRM. Fixed in the unit plan and re-checked: none
unitplan.py check: 0 failures on s19.md. Result after fixes: PASS.

<!-- read-hashes {"unit:music-grades-9-to-12:19": {"docs/courses/music-grades-9-to-12/s19.md": "4914a6f099088c32"}} -->
