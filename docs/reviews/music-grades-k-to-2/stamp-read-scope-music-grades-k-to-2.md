STATUS: PASS
Line: scope music-grades-k-to-2
Read: 2026-12-02 by Antigravity (against docs/courses/music-grades-k-to-2/frame.md, docs/courses/music-grades-k-to-2/scope-and-sequence.md, data/plans/music-grades-k-to-2/days.csv, data/plans/frames.csv, data/progressions/arts.csv, and docs/agents/lenses/arts.md)

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
| --- | --- | --- | --- | --- |
| docs/courses/music-grades-k-to-2/frame.md:3 | SOFT | process | Header line still reads "Draft frame, written 2026-11-25; the scope and sequence sets the days later", while `scope-and-sequence.md` and `days.csv` are already written. | Update the status phrase on next edit of `frame.md` (no change needed now). |

Counts: 0 FIRM, 1 SOFT.

Checked:
- Course frame (`docs/courses/music-grades-k-to-2/frame.md`, 337 lines), scope and sequence (`docs/courses/music-grades-k-to-2/scope-and-sequence.md`, 267 lines), and day table (`data/plans/music-grades-k-to-2/days.csv`, 192 rows) against `data/plans/frames.csv`, `data/progressions/arts.csv`, and `docs/agents/lenses/arts.md`.
- Owned skills and standards: all 24 Music K to 2 progression rows (`mu-k-*`, `mu-g1-*`, `mu-g2-*`) are placed 2 per unit across 12 units; all 59 NCAS Music K to 2 standards (19 K, 20 grade 1, 20 grade 2) are placed strictly in their own grade year with zero Pre-K claims, explicit id-by-id evidence in the frame, and full coverage in `days.csv`.
- Four artistic processes and progression: every year covers Creating, Performing, Responding, and Connecting; every unit includes a showing, critique protocol, and revision; techniques step cleanly from K through grade 2 without running ahead of grade 3 math fractions.
- Calendar, pacing, and shorter paths: 192 course days (64/year, 2 x 40 min/week) match `frames.csv`; all 6 course-level checks stay off core check weeks; once-a-week (32 sessions/year), 10-day-short (4 fold-in fluency days/year), and 30-minute period paths preserve every assessed item and owned standard.
- Readiness/retrieval, seams, and models: Year K assumes no prior rows; Years 1 and 2 retrieve 1-grade-back rows in day 2's opener (keeping day 1 clean); all 8 models carry cleanly through the band and hand on to Music grades 3 to 5.
- Safety, sensitivity, equity, and house style: no sacred or ceremonial works, no forced solo singing, no headphones for K to 2, free stand-ins and paper paths for every unit, sound-only optional recordings, zero em/en dashes, zero UK spellings, zero standalone "Curio" references, and zero stale-marker or calendar script errors.

Not checked:
- Unit plans, section plans, and individual day files for `music-grades-k-to-2` (downstream layers, locked until frame and scope and sequence are green).

<!-- read-hashes {"frame:music-grades-k-to-2": {"docs/courses/music-grades-k-to-2/frame.md": "7e4c37011a82e15d"}, "ss:music-grades-k-to-2": {"data/plans/music-grades-k-to-2/days.csv": "b9f2c807377395ac", "docs/courses/music-grades-k-to-2/scope-and-sequence.md": "968ce5e878179a4e"}} -->
