STATUS: PASS
Line: unit music-grades-9-to-12 18

Cold contributor read of `docs/courses/music-grades-9-to-12/s18.md` (Unit 18: Capstone: music and the world, Level 4, days 561 to 592) against `frame.md`, `scope-and-sequence.md`, `days.csv`, `data/progressions/arts.csv`, `docs/courses/arts/APPROACH.md`, `docs/courses/arts/STANDARD.md`, `docs/agents/lenses/arts.md`, `docs/courses/UNIT-PLAN.md`, `data/standards/ncas-performance-standards-words.txt`, and Level 3 unit plans (`s12.md`, `s15.md`). Verdict: PASS with 0 FIRM and 3 SOFT; the unit matches all layers above, carries no new owned ids (applies `~MU:Cn10.0.C.IIIa` and `~MU:Cn11.0.C.IIIa`), consistently includes an invented or public option marked on the same look-fors for every `Cn10` task, verifies Gabriela Lena Frank's living/active status and 2026 Pulitzer Prize as of December 2026, fits 45-minute arithmetic, and passes `unitplan.py check` with 0 failures.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/music-grades-9-to-12/s18.md:15 | SOFT | accuracy | Unscored checkpoint day 581 (`Check` in `days.csv`) is grouped under `making` in the `~MU:Cn11.0.C.IIIa` parts list. | List day 581 under `check` (unscored) instead of `making` when next edited. |
| docs/courses/music-grades-9-to-12/s18.md:32 | SOFT | clarity | "Strong handoff from Level 3 (`mu-g11-choose`, day 400; `mu-g11-respond`, day 555 in Unit 17)" mirrors `plan_facts.py`'s last-use trace but can be misread as placing `mu-g11-respond` in Unit 17. | Clarify that `mu-g11-respond` ended Level 3 on day 474 and was revisited via Unit 17 through day 555. |
| docs/courses/music-grades-9-to-12/s18.md:82 | SOFT | timer | Day 571 practice shape ("Timed partner clapping and feedback") uses "Timed" without naming a grounded pace-cue purpose (UNIT-PLAN rule 14). | State a pace-cue purpose or remove "Timed" in section planning (day 577's timer is grounded by timing the medium cue). |

Counts: 0 FIRM, 3 SOFT.

For the layer above: none
For the layers below: When writing section plans `u18-*.md`, keep day 571's drill untimed or name a grounded pace-cue purpose, and carry health's "If a student tells you something" steps on every section teacher page.

Checked:
- `plan_facts.py` output and verbatim Day list vs `days.csv` (32 days: 4 Understanding, 5 Fluency, 17 Application, 3 Check, 3 Respond; exact match).
- Agreement with `frame.md`, `scope-and-sequence.md`, and `data/progressions/arts.csv` (`mu-g12-connect`, Level 4 owns no new ids, applies Level 3 `.III` ids; Level 3 handoffs checked against `s12.md`, `s15.md`).
- Retrieval task on day 562 (`mu-g11-choose`, `mu-g11-respond`, 10 minutes) matches `days.csv` with ten-minute reteach rule.
- `MU:Cn10.0.C.IIIa` invented or public option marked on the same look-fors present consistently across Field 2, Field 5 (item, scoring guide, Meets sample), Field 9 (English and Spanish), and `days.csv` (days 563, 588, 590).
- Making arc, step cards withdrawn before check, works studied and rights lines (Mussorgsky public domain score, Chou Wen-chung described and linked, Gabriela Lena Frank living and active as of December 2026 confirmed via 2026 Pulitzer Prize in Music for *Picaflor: A Future Myth*), no-device printed exemplar, free community settings needing no outside sign-up, outside-contact school rules, and 45-minute showing/check/respond arithmetic.
- Mid-unit (day 574) and end-of-unit (day 590) assessments, 4-look-for guide, two sample levels, Goal map (all 26 teaching days), error register (A to D, all used), safety/sensitivity controls, and English/Spanish family note.
- Style rules (US spelling, no em dashes, "Curio Class" in full, never "grade 12" for the level, LF line endings) and `unitplan.py check`.

Not checked: section plans, days, items.

The read found 0 FIRM. Fixed in the unit plan and re-checked: none
unitplan.py check: 0 failures on s18.md. Result after fixes: PASS.

<!-- read-hashes {"unit:music-grades-9-to-12:18": {"docs/courses/music-grades-9-to-12/s18.md": "0f2aa3240c7172ac"}} -->
