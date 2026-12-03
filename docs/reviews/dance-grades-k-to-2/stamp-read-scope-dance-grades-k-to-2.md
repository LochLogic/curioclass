STATUS: PASS
Line: scope dance-grades-k-to-2
Read: 2026-12-02 by Antigravity (against docs/courses/dance-grades-k-to-2/frame.md, docs/courses/dance-grades-k-to-2/scope-and-sequence.md, data/plans/dance-grades-k-to-2/days.csv, data/plans/frames.csv, data/progressions/arts.csv, and docs/agents/lenses/arts.md)

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
| --- | --- | --- | --- | --- |
| docs/courses/dance-grades-k-to-2/frame.md:3; docs/courses/dance-grades-k-to-2/scope-and-sequence.md:3 | SOFT | style | Uses UK spelling "catalogue" instead of US "catalog", and `frame.md:3` still carries pre-scope "Draft frame... sets the days later" wording. | Change "catalogue" to "catalog" in both files and update the status line on next edit (no change needed now). |
| docs/courses/dance-grades-k-to-2/frame.md:38-39,44-48 | SOFT | parity | The once-a-week summary lists Year K units as 10, 7, 6, and 5 sessions, whereas the Units table (`frame.md:281,284`) and `scope-and-sequence.md:38,77,229` use 9, 7, 6, and 6 sessions (same 32-session total). | Sync the summary paragraph in `frame.md:38-48` to 9, 7, 6, and 6 sessions on next edit (no change needed now). |

Counts: 0 FIRM, 2 SOFT.

Checked:
- Course frame (`docs/courses/dance-grades-k-to-2/frame.md`, 372 lines), scope and sequence (`docs/courses/dance-grades-k-to-2/scope-and-sequence.md`, 236 lines), and day table (`data/plans/dance-grades-k-to-2/days.csv`, 192 rows) against `data/plans/frames.csv`, `data/progressions/arts.csv`, and `docs/agents/lenses/arts.md`.
- Owned skills and standards: all 24 Dance grades K to 2 progression rows (`da-k-*`, `da-g1-*`, `da-g2-*`) are placed 2 per unit across 12 units; all 63 NCAS Dance K to 2 standards (21 per year) are placed strictly in their own grade year with zero Pre-K claims and full coverage in `frame.md` and `days.csv`.
- Cn10 option rule (arts lens): units 4, 8, and 12 (`DA:Cn10.1.Ka`, `1a`, `2a`) each explicitly provide an invented-child or public option marked the same alongside personal ties.
- PE boundary and cross-subject leans: physical education K to 2 motor-skill units are cleanly separated from dance artistic technique with explicit bridges on days 2, 4, 66, 70, and 130; math and ELA contacts stay within grade boundaries.
- Calendar, pacing, and shorter paths: 192 course days (64/year, 2 x 40 min/week) match `frames.csv`; all 6 course-level checks stay off core check weeks; once-a-week (32 sessions/year) and 10-day-short (4 fold-in fluency days/year) paths preserve every assessed item and owned standard.
- Safety, sensitivity, access, and house style: resilient-floor rule, bare feet or soft-soled shoes, stop cue taught first, no lifts or inverted moves, tape lines instead of moving tinikling poles, no forced solo dancing, seated/one-limb/caller/drummer access options, watch-only cultural rules (hoop dance, non-devotional Bharatanatyam), zero em/en dashes, zero standalone "Curio" references, and zero stale-marker or calendar script errors.

Not checked:
- Unit plans, section plans, and individual day files for `dance-grades-k-to-2` (downstream layers, locked until frame and scope and sequence are green).

<!-- read-hashes {"frame:dance-grades-k-to-2": {"docs/courses/dance-grades-k-to-2/frame.md": "abb81bbde7a72715"}, "ss:dance-grades-k-to-2": {"data/plans/dance-grades-k-to-2/days.csv": "e6671effee078cc7", "docs/courses/dance-grades-k-to-2/scope-and-sequence.md": "5a397a31a28b51bb"}} -->
