STATUS: PASS
Line: prog english-language-arts 4
Reader: Claude final read (lead), 2026-12-03, under the "layers align up" rubric (PR 436).

Read: data/progressions/ela.csv, the 30 grade 4 rows in full, with the grade 3 rows they grow from and the grade 5 rows their limits name; the grade 4 Common Core ELA list; `progression.py check ela` (0 failures); the latest Codex read v35 and the row fixes merged since (PR 393).

Verdict: Every grade 4 code and lettered part has one owner. The row-level FIRM items in v35 are fixed on main: e4-visual-info includes oral information (RI.4.7), e4-traditional-tales names shared topics (RL.4.9), the quest is gone from the allusion examples, e4-narration-pov compares different stories, e4-research keeps W.4.8's two routes as "or", e4-formal-informal places explicit teaching in unit 4, e4-writing-tasks varies task, purpose and audience in grade 4, and e4-firsthand-secondhand names Harry T. Burn's House Journal statement. The rows sit at grade 4 depth and hand on cleanly to grade 5.

Earlier findings: v35's 11 FIRM. Seven were row text and are fixed (above). Four, plus the course copies of the fixed rows, are course items listed below.

| file:line | skill_id | FIRM or SOFT | kind | what is wrong | the exact fix | ripple |
| data/progressions/ela.csv | e4-writing-process | SOFT | wording | the row lists "the unit 4 announcement" as the critiqued piece while the course moved critique to the press release plan; either is fine at row level, but the row and unit should name one | name the piece the unit settles on | s04.md:343 |

For the lower layers:
- docs/courses/english-language-arts-grade-4/frame.md:158 | the 1985 ruling covers the 1795 Oneida transaction only (s03.md:483); remove "a quest" from the allusion list, as the row now does.
- docs/courses/english-language-arts-grade-4/scope-and-sequence.md:165, s02.md:183, :186 | RI.4.7 includes oral information heard with a text; the key should accept it.
- docs/courses/english-language-arts-grade-4/scope-and-sequence.md:158, s03.md:137 | D115f: add the shared topic to the RL.4.9 prompt and key.
- docs/courses/english-language-arts-grade-4/s01.md:188, :290-294, scope-and-sequence.md:156 | D34b compares two rewrites of one passage; RL.4.6 credit needs two different stories.
- docs/courses/english-language-arts-grade-4/scope-and-sequence.md:176 | W.4.8: experience or print and digital sources, not both.
- docs/courses/english-language-arts-grade-4/s01.md:598, frame.md:159 | match the row: unit 1 explores, unit 4 teaches and checks L.4.3.
- docs/courses/english-language-arts-grade-4/s04.md:343 | the press release critique date no longer exists after day 155 changed.
- docs/courses/english-language-arts-grade-4/s02.md:64 | day 40 retrieval asks for the title, author and location fields that day 40 itself introduces.
- docs/courses/english-language-arts-grade-4/s04.md:54 | the unit already uses Burn's statement; keep the row's wording in the frame and scope.

Counts: FIRM 0. SOFT 1. Lower-layer items 9.

<!-- read-hashes {"prog:english-language-arts:4": {"data/progressions/ela.csv#4": "a9402f6d92ec97b7"}} -->
