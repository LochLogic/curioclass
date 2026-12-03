STATUS: PASS
Line: scope music-grades-3-to-5
Read: 2026-12-02 by Antigravity (against docs/courses/music-grades-3-to-5/frame.md, docs/courses/music-grades-3-to-5/scope-and-sequence.md, data/plans/music-grades-3-to-5/days.csv, data/plans/frames.csv, data/progressions/arts.csv, and docs/agents/lenses/arts.md)

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
| --- | --- | --- | --- | --- |
| docs/courses/music-grades-3-to-5/frame.md:3,378 | SOFT | process | Line 3 still reads "Draft frame, written 2026-11-25; the scope and sequence sets the days later" and line 378 refers to "before the year 3 scope", while `scope-and-sequence.md` and `days.csv` are already written. | Update the status wording on next edit of `frame.md` (no change needed now). |
| docs/courses/music-grades-3-to-5/frame.md:304-326 | SOFT | parity | As noted in `scope-and-sequence.md:400-402`, the scope expanded multi-part item wordings (for `MU:Pr4.1`, `MU:Re7.1`, `MU:Re8`, etc.) that are queued to sync back into `frame.md` on the structure pass. | Sync the expanded item wording into `frame.md` when the structure pass runs (no change needed now). |

Counts: 0 FIRM, 2 SOFT.

Checked:
- Course frame (`docs/courses/music-grades-3-to-5/frame.md`, 384 lines), scope and sequence (`docs/courses/music-grades-3-to-5/scope-and-sequence.md`, 408 lines), and day table (`data/plans/music-grades-3-to-5/days.csv`, 192 rows) against `data/plans/frames.csv`, `data/progressions/arts.csv`, and `docs/agents/lenses/arts.md`.
- Owned skills and standards: all 24 Music grades 3 to 5 progression rows (`mu-g3-*`, `mu-g4-*`, `mu-g5-*`) are placed 2 per unit across 12 units; all 63 NCAS Music 3 to 5 standards (21 per year) are placed strictly in their own grade year with full coverage in `frame.md` and `days.csv`.
- Cross-subject leans: math fraction leans (`math:3.NF.A.1`, `4.NF.A.1`, `5.NF.A.1`) and ELA leans (`ela:SL.3.1`, `ela:W.4.1`) are properly sequenced against `calendar.csv` with explicit "if later" bridges, and reading moves cleanly to the concert unit so note values wait for grade 3 fractions.
- Calendar, pacing, and shorter paths: 192 course days (64/year, 2 x 40 min/week) match `frames.csv`; all 6 course-level checks (weeks 15 and 24 each year) stay off core check weeks; once-a-week (32 sessions/year) and 10-day-short (4 fold-in fluency days/year) paths preserve every assessed item and owned standard.
- Readiness/retrieval, seams, and models: every unit retrieves 1-grade-back rows in day 2's opener (keeping day 1 clean), with 5-minute retrievals where an earlier row is needed sooner; all 8 models carry from grade 2 and hand on cleanly to Music grades 6 to 8.
- Safety, sensitivity, equity, and house style: powwow songs strictly listen-only (never sung, drummed, or danced), no forced solos, free stand-ins and paper paths for every unit, sound-only optional recordings, zero em/en dashes, zero UK spellings, zero standalone "Curio" references, and zero stale-marker or calendar script errors.

Not checked:
- Unit plans, section plans, and individual day files for `music-grades-3-to-5` (downstream layers, locked until frame and scope and sequence are green).

<!-- read-hashes {"frame:music-grades-3-to-5": {"docs/courses/music-grades-3-to-5/frame.md": "36c8b483c7558336"}, "ss:music-grades-3-to-5": {"data/plans/music-grades-3-to-5/days.csv": "42df514b4dcb1d7e", "docs/courses/music-grades-3-to-5/scope-and-sequence.md": "6a877a1c414432a8"}} -->
