STATUS: PASS
Line: unit music-grades-9-to-12 16

Cold contributor read of `docs/courses/music-grades-9-to-12/s16.md` (Unit 16: The portfolio, Level 4, days 481 to 536) against `frame.md`, `scope-and-sequence.md`, `days.csv`, `data/progressions/arts.csv`, `docs/courses/arts/APPROACH.md`, `docs/courses/arts/STANDARD.md`, `docs/agents/lenses/arts.md`, `docs/courses/UNIT-PLAN.md`, `data/standards/ncas-performance-standards-words.txt`, and Level 3 unit plans (`s12.md`, `s13.md`, `s14.md`). Verdict: PASS with 0 FIRM and 3 SOFT; the unit matches all layers above, carries no new owned ids (applies `~MU:Cr1.1.C.IIIa`, `~MU:Cr2.1.C.IIIa`, and `~MU:Cr3.1.C.IIIa` on Level 3's bar with higher independence), verifies living-maker status for Caroline Shaw as of December 2026, fits 45-minute arithmetic, and passes `unitplan.py check` with 0 failures.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/music-grades-9-to-12/s16.md:16 | SOFT | accuracy | Unscored checkpoint days 506 and 526 (`Check` in `days.csv`) are grouped under `making` in the `~MU:Cr2.1.C.IIIa` parts list. | List days 506 and 526 under `check` (unscored) instead of `making` when next edited. |
| docs/courses/music-grades-9-to-12/s16.md:92,99 | SOFT | timer | Goal map practice shapes for days 491 ("Timed pair echo and check") and 500 ("Timed partner layout swap and check") use a timer without naming a grounded pace-cue purpose (UNIT-PLAN rule 14). | State a pace-cue purpose or remove "Timed" on fluency drills in section planning. |
| docs/courses/music-grades-9-to-12/s16.md:114 | SOFT | wording | Day 517 practice shape ("Small-group speed round") implies time pressure in a fluency drill (UNIT-PLAN rule 14). | Replace "speed round" with an untimed accuracy-first partner round in section planning. |

Counts: 0 FIRM, 3 SOFT.

For the layer above: none
For the layers below: When writing section plans `u16-*.md`, ensure fluency drills on days 491, 500, and 517 build fluency without time pressure (UNIT-PLAN rule 14), and carry health's "If a student tells you something" steps on every section teacher page.

Checked:
- `plan_facts.py` output and verbatim Day list vs `days.csv` (56 days: 6 Understanding, 11 Fluency, 29 Application, 5 Check, 5 Respond; exact match).
- Agreement with `frame.md`, `scope-and-sequence.md`, and `data/progressions/arts.csv` (`mu-g12-studio`, Level 4 owns no new ids, applies Level 3 `.III` ids; Level 3 handoffs checked against `s12.md`, `s13.md`, `s14.md`).
- Retrieval tasks on days 482 (`mu-g11-invent`, `mu-g11-document`) and 483 (`mu-g11-revise`) match `days.csv` and include ten-minute reteach rules.
- Making arc, step cards withdrawn before check, works studied and rights lines (Curio Class originals, Caroline Shaw living and active as of December 2026 confirmed at Carnegie Hall 2026 to 2027 Debs Composer's Chair, Chiquinha Gonzaga public domain), no-device printed exemplars, and 45-minute showing/check/respond arithmetic.
- Mid-unit (days 495, 518) and end-of-unit (day 535) assessments, 4-look-for guide, two sample levels, Goal map (all 46 teaching days), error register (A to F, all used), safety/sensitivity controls, and English/Spanish family note.
- Style rules (US spelling, no em dashes, "Curio Class" in full, never "grade 12" for the level, LF line endings) and `unitplan.py check`.

Not checked: section plans, days, items.

The read found 0 FIRM. Fixed in the unit plan and re-checked: none
unitplan.py check: 0 failures on s16.md. Result after fixes: PASS.

<!-- read-hashes {"unit:music-grades-9-to-12:16": {"docs/courses/music-grades-9-to-12/s16.md": "0b6e56bef6f0106c"}} -->
