STATUS: PASS
Line: unit music-grades-9-to-12 17

Cold contributor read of `docs/courses/music-grades-9-to-12/s17.md` (Unit 17: The critic's notebook, Level 4, days 537 to 558) against `frame.md`, `scope-and-sequence.md`, `days.csv`, `data/progressions/arts.csv`, `docs/courses/arts/APPROACH.md`, `docs/courses/arts/STANDARD.md`, `docs/agents/lenses/arts.md`, `docs/courses/UNIT-PLAN.md`, `data/standards/ncas-performance-standards-words.txt`, and Level 3 unit plans (`s13.md`, `s14.md`, `s15.md`). Verdict: PASS with 0 FIRM and 3 SOFT; the unit matches all layers above, carries no new owned ids (applies `~MU:Re7.2.C.IIIa`, `~MU:Re8.1.C.IIIa`, and `~MU:Re9.1.C.IIIa`, with performing on days 547 and 552 and `~MU:Cr3.1.C.IIIa` on day 558 marked practiced, not claimed), verifies Tania León's living/active status as of December 2026, fits 45-minute arithmetic, and passes `unitplan.py check` with 0 failures.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/music-grades-9-to-12/s17.md:22,126 | SOFT | source | Fela Sowande's *African Suite*, "Joyful Day" links to the generic orchestra homepage (`https://www.usuo.org/`) rather than a specific program-note or holding-archive page. | Replace with a direct program-note or holding-archive URL for Sowande's *African Suite* when next edited. |
| docs/courses/music-grades-9-to-12/s17.md:44-47 | SOFT | completeness | Field 4 lists the opening retrieval tasks (days 538 and 539) but does not mention day 558's post-assessment `retrieves=mu-g12-studio` mid-year practice row from `days.csv` (already covered in Field 2 and the Goal map). | Add a one-line note under the Field 4 table noting that day 558 retrieves `mu-g12-studio` for mid-year practice after the day 556 check. |
| docs/courses/music-grades-9-to-12/s17.md:87 | SOFT | timer | Day 549 practice shape ("Timed listening and partner comparison") uses "Timed" without stating a grounded pace-cue purpose (UNIT-PLAN rule 14). | State the pace-cue purpose or remove "Timed" in section planning. |

Counts: 0 FIRM, 3 SOFT.

For the layer above: none
For the layers below: When writing section plans `u17-*.md`, keep day 549 untimed or specify a grounded pace-cue purpose, verify the specific Sowande source page URL, and carry health's "If a student tells you something" steps on section teacher pages.

Checked:
- `plan_facts.py` output and verbatim Day list vs `days.csv` (22 days: 3 Understanding, 4 Fluency, 11 Application, 2 Check, 2 Respond; exact match).
- Agreement with `frame.md`, `scope-and-sequence.md`, and `data/progressions/arts.csv` (`mu-g12-criticism`, Level 4 owns no new ids, applies Level 3 `.III` ids; performing on days 547 and 552 marked practiced, not claimed; Level 3 handoffs checked against `s13.md`, `s14.md`, `s15.md`).
- Retrieval tasks on days 538 (`mu-g11-read`, `mu-g11-express`) and 539 (`mu-g11-respond`, `mu-g12-studio`) match `days.csv` with ten-minute reteach rules.
- Making arc, step cards withdrawn before check, works studied and rights lines (Tania León living and active as of December 2026 confirmed via September 24, 2026 New York Philharmonic premiere of *Imágenes mestizas*; Fela Sowande described and linked; Chopin Op. 28 No. 15 public domain score), no-device printed exemplars, and 45-minute showing/check/respond arithmetic.
- Mid-unit (day 545) and end-of-unit (day 556) assessments, 4-look-for guide, two sample levels (Chopin Op. 28 No. 15 bar 28 enharmonic pivot verified), Goal map (all 18 teaching days), error register (A to F, all used), look-for-only peer critique and listening-only sacred rules, and English/Spanish family note.
- Style rules (US spelling, no em dashes, "Curio Class" in full, never "grade 12" for the level, LF line endings) and `unitplan.py check`.

Not checked: section plans, days, items.

The read found 0 FIRM. Fixed in the unit plan and re-checked: none
unitplan.py check: 0 failures on s17.md. Result after fixes: PASS.

<!-- read-hashes {"unit:music-grades-9-to-12:17": {"docs/courses/music-grades-9-to-12/s17.md": "e94f1f61b90717c3"}} -->
