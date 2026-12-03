STATUS: PASS
Line: scope dance-grades-9-to-12
Read: 2026-12-02 by Antigravity (against docs/courses/dance-grades-9-to-12/frame.md, docs/courses/dance-grades-9-to-12/scope-and-sequence.md, data/plans/dance-grades-9-to-12/days.csv, data/plans/frames.csv, data/progressions/arts.csv, and docs/agents/lenses/arts.md)

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
| --- | --- | --- | --- | --- |
| docs/courses/dance-grades-9-to-12/frame.md:3 | SOFT | process | Header line still reads "Draft frame, written 2026-11-25... the scope and sequence sets the days later", while `scope-and-sequence.md` and `days.csv` are already written. | Update the status wording on next edit of `frame.md` (no change needed now). |
| docs/courses/dance-grades-9-to-12/frame.md:371,373 | SOFT | parity | As noted in `scope-and-sequence.md:467-469,549-551`, `scope-and-sequence.md` added one short item for `DA:Re7.1.Ib` (day 159) and `DA:Re7.1.IIb` (day 319) on the Level 1 and Level 2 year-end checks; `frame.md`'s Course-level checks table is queued to add those two lines in the structure pass. | Sync `DA:Re7.1.Ib` and `DA:Re7.1.IIb` into `frame.md:371,373` during the structure pass (no change needed now). |

Counts: 0 FIRM, 2 SOFT.

Checked:
- Course frame (`docs/courses/dance-grades-9-to-12/frame.md`, 455 lines), scope and sequence (`docs/courses/dance-grades-9-to-12/scope-and-sequence.md`, 561 lines), and day table (`data/plans/dance-grades-9-to-12/days.csv`, 640 rows) against `data/plans/frames.csv`, `data/progressions/arts.csv`, and `docs/agents/lenses/arts.md`.
- Levels, owned skills, and standards: high-school levels (Levels 1 to 4: Proficient, Accomplished, Advanced, and optional self-directed Portfolio) are decoupled from grade numbers; all 28 Dance 9 to 12 progression rows are placed across 19 units (bridge unit 1 at 12 days, inside the 10 percent limit; review/placement units 6 and 11 at 6 days each); all 63 NCAS Dance HS standards (21 per level in Levels 1 to 3) have full coverage in `frame.md` and `days.csv`, and Level 4 reassesses 11 `.IIIa` standards on new self-directed work without claiming new ids.
- Cn10 option rule (arts lens): every task tying dance to a student's own life, heritage, or viewpoint (units 3, 4, 5, 9, 13, 15, 16, 19) explicitly offers an invented or public option marked the same, and no student is asked to represent a group or share personal hardship.
- PE, health, ELA, and social studies boundaries: PE grade 9 unit 5 ("Dance by design") is cleanly separated with zero double-teaching; health-habit and eating-plan standards (`DA:Pr5.1.Ib`, `IIb`, `IIIb`) use an invented dancer or optional safe-practice warm-up/rest/landing (never asking about a student's own diet, weight, or body); beauty ideals (`DA:Re7.1.IIIb`) are studied in works only; ELA argument writing (`W.9-10.1`, `W.11-12.1`) carries explicit frames.
- Calendar, pacing, and shorter paths: 640 course days (160/level, 5 x 45 min/week) match `frames.csv`; all 8 course-level checks sit on CALENDAR.md's target weeks (17 and 32 for Levels 1 to 3; 15 and 28 for Level 4); 80-day short path (Levels 1 to 3), 10-day-short fold-in path, and Grade 12 early-ending senior path preserve every assessed standard and critique/revision/respond cycle.
- Safety, sensitivity, 18+ consent, access, and house style: 18+ self-consent and direct family-note rules are stated across the frame and concert units; resilient-floor rule, no lifts (low balances meet `DA:Pr4.1.Ia`), no inverted moves, no climbing on tables, no moving with eyes closed, no dancing in water, no ladders/hot lamps/haze/strobe, no forced solos, watch-only rules for Kykunkor, The Rite of Spring, Birds with Skymirrors, and Niicugni, zero em/en dashes, zero UK spellings, zero standalone "Curio" references, and zero stale-marker or calendar script errors.

Not checked:
- Unit plans, section plans, and individual day files for `dance-grades-9-to-12` (downstream layers, locked until frame and scope and sequence are green).

<!-- read-hashes {"frame:dance-grades-9-to-12": {"docs/courses/dance-grades-9-to-12/frame.md": "c1cbb1ccfefb5f2d"}, "ss:dance-grades-9-to-12": {"data/plans/dance-grades-9-to-12/days.csv": "c3a26dce2edbf88e", "docs/courses/dance-grades-9-to-12/scope-and-sequence.md": "58bc1d8c98dc2c6e"}} -->
