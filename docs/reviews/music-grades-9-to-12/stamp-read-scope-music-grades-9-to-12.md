STATUS: PASS
Line: scope music-grades-9-to-12
Read: 2026-12-02 by Antigravity (against docs/courses/music-grades-9-to-12/frame.md, docs/courses/music-grades-9-to-12/scope-and-sequence.md, data/plans/music-grades-9-to-12/days.csv, data/plans/frames.csv, data/progressions/arts.csv, and docs/agents/lenses/arts.md)

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
| --- | --- | --- | --- | --- |
| docs/courses/music-grades-9-to-12/frame.md:3 | SOFT | process | Header line still reads "Draft frame, written 2026-11-25; the scope and sequence sets the days later", while `scope-and-sequence.md` and `days.csv` are already written. | Update the status wording on next edit of `frame.md` (no change needed now). |
| docs/courses/music-grades-9-to-12/frame.md:288 | SOFT | parity | As noted in `scope-and-sequence.md:350`, unit 18 is 32 days (over 25 days) and `frame.md` does not name its mid-unit checkpoint, which `scope-and-sequence.md` and `days.csv` properly place on day 574 (capstone plan and sketch). | Add the day 574 mid-unit checkpoint to unit 18 in `frame.md` on next edit (no change needed now). |

Counts: 0 FIRM, 2 SOFT.

Checked:
- Course frame (`docs/courses/music-grades-9-to-12/frame.md`, 355 lines), scope and sequence (`docs/courses/music-grades-9-to-12/scope-and-sequence.md`, 354 lines), and day table (`data/plans/music-grades-9-to-12/days.csv`, 640 rows) against `data/plans/frames.csv`, `data/progressions/arts.csv`, and `docs/agents/lenses/arts.md`.
- Levels, owned skills, and standards: high-school levels (Levels 1 to 4: Proficient, Accomplished, Advanced, and self-directed Portfolio) are decoupled from grade numbers; all 28 Music 9 to 12 progression rows are placed across 19 units (with bridge unit 1 at 12 days, inside the 10 percent limit, and review/placement units 6 and 11 at 6 days each); all 63 NCAS Music Composition and Theory standards (21 per level in Levels 1 to 3) have full coverage in `frame.md` and `days.csv`, and Level 4 applies `.III` standards again without claiming new ids.
- Calendar, pacing, and shorter paths: 640 course days (160/level, 5 x 45 min/week) match `frames.csv`; all 8 course-level checks sit on weeks 16 and 32 (finals week); 80-day daily-semester short path, 10-day-short fold-in path, and Grade 12 early-ending senior path preserve every assessed standard and critique/revision/respond cycle.
- Readiness/retrieval, seams, and models: Level 1 units use readiness checks with reteaches for students arriving without K to 8 music (keeping unit day 1 clean); Levels 2 to 4 retrieve 1-level-back rows in day 2/3 openers; all 8 models carry cleanly from Music grades 6 to 8 through Level 4.
- Safety, sensitivity, 18+ consent, equity, and house style: 18+ self-consent and direct family-note rules are stated across the frame and concert/capstone units; listen-only rules for gamelan, katajjaq, raga, Ballard, and Chacon; no forced solos; device-free and plain-paper paths with performable exemplars; zero em/en dashes, zero UK spellings, zero standalone "Curio" references, and zero stale-marker or calendar script errors.

Not checked:
- Unit plans, section plans, and individual day files for `music-grades-9-to-12` (downstream layers, locked until frame and scope and sequence are green).

<!-- read-hashes {"frame:music-grades-9-to-12": {"docs/courses/music-grades-9-to-12/frame.md": "c9188004966c3783"}, "ss:music-grades-9-to-12": {"data/plans/music-grades-9-to-12/days.csv": "ee8f4f42bc6d7717", "docs/courses/music-grades-9-to-12/scope-and-sequence.md": "95e3861b02c46b92"}} -->
