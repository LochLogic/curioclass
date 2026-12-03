STATUS: PASS
Line: scope music-grades-6-to-8
Read: 2026-12-02 by Antigravity (against docs/courses/music-grades-6-to-8/frame.md, docs/courses/music-grades-6-to-8/scope-and-sequence.md, data/plans/music-grades-6-to-8/days.csv, data/plans/frames.csv, data/progressions/arts.csv, and docs/agents/lenses/arts.md)

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
| --- | --- | --- | --- | --- |
| docs/courses/music-grades-6-to-8/frame.md:3 | SOFT | process | Header line still reads "Draft frame, written 2026-11-25; the scope and sequence sets the days later", while `scope-and-sequence.md` and `days.csv` are already written. | Update the status wording on next edit of `frame.md` (no change needed now). |
| docs/courses/music-grades-6-to-8/frame.md:124-125 | SOFT | parity | As noted in `scope-and-sequence.md:356-360`, `frame.md` describes showing days 34, 98, and 162 as "an application day" whose mark is kept for the mid-year check, whereas `days.csv` marks them `Check` (`assess=end`) to match GLOSSARY and the gate. | Update that phrase in `frame.md` to "a check day, the mark kept for the mid-year check" on next edit (no change needed now). |

Counts: 0 FIRM, 2 SOFT.

Checked:
- Course frame (`docs/courses/music-grades-6-to-8/frame.md`, 398 lines), scope and sequence (`docs/courses/music-grades-6-to-8/scope-and-sequence.md`, 376 lines), and day table (`data/plans/music-grades-6-to-8/days.csv`, 192 rows) against `data/plans/frames.csv`, `data/progressions/arts.csv`, and `docs/agents/lenses/arts.md`.
- Owned skills and standards: all 24 Music grades 6 to 8 progression rows (`mu-g6-*`, `mu-g7-*`, `mu-g8-*`) are placed 2 per unit across 12 units; all 63 NCAS Music 6 to 8 standards (21 per year) are placed strictly in their own grade year with full coverage in `frame.md` and `days.csv`.
- Cross-subject leans and boundaries: `ela:SL.6.1` (unit 1) and `ela:W.8.1` (units 9 and 10) carry explicit bridges; math fraction lean ended in grade 5; PE, health, and dance boundaries are respected (changing voices choose their octave or speak/play the rhythm and are never singled out).
- Calendar, pacing, and shorter paths: 192 course days (64/year, 2 x 40 min/week) match `frames.csv`; all 6 course-level checks (weeks 19 and 32 each year) stay off core check weeks; once-a-week (32 sessions/year with minute budgets), 10-day-short (4 fold-in fluency days/year plus spares), and 30-minute session paths preserve every assessed item and owned standard.
- Readiness/retrieval, seams, and models: every unit retrieves 1-grade-back rows in day 2's opener (keeping day 1 clean), with reteach slots on day 3; all 8 models carry from grade 5 and hand on cleanly to Music grades 9 to 12 (Level 1).
- Safety, sensitivity, equity, and house style: powwow ceremonial elements and pungmul village-rite roots strictly watch/listen-only, secular samba de roda classification recorded, no forced solos, free stand-ins and paper paths for every unit, sound-only optional recordings, zero em/en dashes, zero UK spellings, zero standalone "Curio" references, and zero stale-marker or calendar script errors.

Not checked:
- Unit plans, section plans, and individual day files for `music-grades-6-to-8` (downstream layers, locked until frame and scope and sequence are green).

<!-- read-hashes {"frame:music-grades-6-to-8": {"docs/courses/music-grades-6-to-8/frame.md": "527bd2a6786a55e4"}, "ss:music-grades-6-to-8": {"data/plans/music-grades-6-to-8/days.csv": "572946367f3b17ff", "docs/courses/music-grades-6-to-8/scope-and-sequence.md": "dd129d8c07d430e3"}} -->
